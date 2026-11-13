/*========================================================================
 * 1D TNNP tissue with isolated (0D) cells at its left end
 *
 * The 1D tissue is an N x 1 texture run by the shaders of the 2D apps (same
 * model, same 9-point Laplacian; with one row and clamped edges the stencil
 * reduces to that of a plane wave in the 2D tissue). The first n0d cells have
 * no diffusion (they do not feel their neighbours) and are the only ones
 * stimulated, so they are exact 0D cells and the wave they start runs along
 * the rest of the 1D tissue (no-flux ends).
 *
 * Protocol (as 2D-TNNP-pacing / 2D-TNNP-sensitivity-test, Jaeger et al. 2019):
 *  1. prepace the unperturbed tissue for prepace_time at period bcl and store
 *     the state;
 *  2. every queued run restores that state, applies its conductance and
 *     diffusion multipliers, paces `beats` beats and records the next one
 *     from record_pre before to record_post after its stimulus: V of every
 *     cell and, if asked, the 12 currents + the diffusion current at a few
 *     cells.
 * Driven from tissue_common.py: window.tissue.run([...]) queues runs; the files
 * are POSTed to /save/.
 *
 * URL options: n, dx [cm], D [cm^2/ms], zero (number of 0D cells), bcl [ms],
 * prepace [ms], beats, pre, post [ms], dt [ms], spf (steps per frame)
 *========================================================================
 */
define([    'require',
            'shader!vertShader.vert',
            'shader!initShader.frag',
            'shader!compShader.frag',
            'shader!getCurrentsShader.frag',
            'shader!dvdtShader.frag',
            'ComputeGL/ComputeGL'
            ],
function(   require,
            vertShader,
            initShader,
            compShader,
            getCurrentsShader,
            dvdtShader,
            ComputeGL
            ){
"use strict" ;

var url = new URLSearchParams( window.location.search ) ;
function num( key, def ){ return url.has(key) ? parseFloat( url.get(key) ) : def ; }

var N               = Math.round( num('n', 256) ) ;
var dx              = num('dx', 24./1024.) ;        // cm, as the 24 cm / 1024 px spirals
var D0              = num('D', 0.001) ;             // cm^2/ms, diffCoef of the 2D apps
var n0d             = Math.round( num('zero', 5) ) ;
var bcl             = num('bcl', 1000) ;            // ms
var prepace_time    = num('prepace', 1000000) ;     // ms
var beats           = Math.round( num('beats', 20) ) ;
var record_pre      = num('pre', 100) ;             // ms
var record_post     = num('post', 500) ;            // ms
var dt              = num('dt', 0.02) ;             // ms
var steps_per_frame = Math.round( num('spf', 2000) ) ;

var stim_duration   = 1 ;       // ms
var pace_intensity  = 40 ;
var record_interval = 0.2 ;     // ms
var time_step       = 2.0*dt ;  // comp1 + comp2
// dV/dt_max: sampled after every half step (dvsub = 1: every dt = 0.02 ms) or after comp2 only (dvsub = 2:
// every 0.04 ms, the runs before 2026-11-12); in tissue the coarser sampling jitters with the arrival time
var dv_every        = Math.round( num('dvsub', 1) ) ;
var period_steps    = Math.round( bcl           / time_step ) ;
var stim_steps      = Math.round( stim_duration / time_step ) ;
var prepace_steps   = Math.round( prepace_time  / time_step ) ;
var record_start    = Math.round( (beats*bcl - record_pre ) / time_step ) ;
var record_end      = Math.round( (beats*bcl + record_post) / time_step ) ;
var record_every    = Math.max( 1, Math.round( record_interval / time_step ) ) ;
var n_samples       = Math.floor( (record_end - record_start)/record_every ) + 1 ;
var current_cells   = [ 0, Math.round(N/4), Math.round(N/2), Math.round(3*N/4) ] ;
var N_CURRENTS      = 13 ;      // INa..IbNa in the order of the C_* factors, then Idiff

if ( record_pre >= bcl ){
    throw new Error('record_pre must be shorter than the pacing period') ;
}
// the running dV/dt maximum stops before the next stimulus, so the recorded beat's upstroke is the only one in it
var dv_end          = Math.min( record_end, (beats + 1)*period_steps - 1 ) ;
var n_samples_I     = record_end - record_start + 1 ;   // currents: every solver step (control run)

var SCALE_FACTORS = [ 'C_Na', 'C_to', 'C_CaL', 'C_Ks', 'C_pK', 'C_NaK',
                      'C_Kr', 'C_NaCa', 'C_K1', 'C_bCa', 'C_pCa', 'C_bNa' ] ;

/*------------------------------------------------------------------------
 * drug block (as 2D-TNNP-sensitivity-test: C = block * multiplier)
 *------------------------------------------------------------------------
 */
function block( channel ){
    var d = drugData[channel] ;
    if ( d === undefined || d['IC50'] == 0 ) return 1.0 ;
    return 1.0/( 1.0 + Math.pow( drugData['EFTPCmax']/d['IC50'], d['h'] ) ) ;
}
var drug_block = { C_Na : block('INa'), C_Kr : block('IKr'), C_CaL : block('ICaL'),
                   C_Ks : block('IKs'), C_to : block('Ito'), C_K1  : block('IK1') } ;

/*------------------------------------------------------------------------
 * render targets and solvers
 *------------------------------------------------------------------------
 */
function T(){ return new ComputeGL.FloatRenderTarget( N, 1 ) ; }
var f = { vrnk : T(), cssr : T(), mhjx : T(), dfff : T(), rsxr : T() } ;
var s = { vrnk : T(), cssr : T(), mhjx : T(), dfff : T(), rsxr : T() } ;
var p = { vrnk : T(), cssr : T(), mhjx : T(), dfff : T(), rsxr : T() } ;
var cur = [ T(), T(), T(), T(), T() ] ;
var NAMES = [ 'vrnk', 'cssr', 'mhjx', 'dfff', 'rsxr' ] ;

function targets( t ){
    return { vrit : { location : 0, target : t[0] }, cssr : { location : 1, target : t[1] },
             mhjx : { location : 2, target : t[2] }, dfff : { location : 3, target : t[3] },
             rsxr : { location : 4, target : t[4] } } ;
}
function stateTargets( st ){ return targets( NAMES.map( (k) => st[k] ) ) ; }

function compUniforms( st ){
    var u = {
        inVrnk : { type : 't', value : st.vrnk }, inCssr : { type : 't', value : st.cssr },
        inMhjx : { type : 't', value : st.mhjx }, inDfff : { type : 't', value : st.dfff },
        inRsxr : { type : 't', value : st.rsxr },
        I_init      : { type : 'f', value : 0.0 } ,
        cellType    : { type : 'i', value : 0 } ,
        C_m         : { type : 'f', value : 1.0 } ,
        capacitance : { type : 'f', value : 0.185 } ,
        diffCoef    : { type : 'f', value : D0 } ,
        dt          : { type : 'f', value : dt } ,
        ds_x        : { type : 'f', value : N*dx } ,
        ds_y        : { type : 'f', value : dx } ,      // square pixels: cddy = cddx
        zeroDx      : { type : 'f', value : n0d/N } ,
        stimRect    : { type : 'v4', value : [ 0., 0., n0d/N, 1. ] } ,
    } ;
    SCALE_FACTORS.concat( [ 'C_leak', 'C_up', 'C_rel', 'C_xfer' ] ).forEach( (c) => {
        u[c] = { type : 'f', value : ( drug_block[c] !== undefined ) ? drug_block[c] : 1.0 } ;
    } ) ;
    return u ;
}

var init = [ f, s ].map( (st) => new ComputeGL.Solver( {
    fragmentShader : initShader.value, vertexShader : vertShader.value,
    uniforms : { cellType : { type : 'i', value : 0 } },
    renderTargets : stateTargets( st ) } ) ) ;
var comp1 = new ComputeGL.Solver( { fragmentShader : compShader.value, vertexShader : vertShader.value,
    uniforms : compUniforms( f ), renderTargets : stateTargets( s ) } ) ;
var comp2 = new ComputeGL.Solver( { fragmentShader : compShader.value, vertexShader : vertShader.value,
    uniforms : compUniforms( s ), renderTargets : stateTargets( f ) } ) ;
var getCurrents = new ComputeGL.Solver( { fragmentShader : getCurrentsShader.value, vertexShader : vertShader.value,
    uniforms : compUniforms( s ), renderTargets : targets( cur ) } ) ;
var solvers = [ comp1, comp2, getCurrents ] ;
function setUniform( name, value ){ solvers.forEach( (sv) => sv.setUniform( name, value ) ) ; }

/* running max of dV/dt at the solver step over the recording window (the 0.2 ms samples miss the
 * peak by a phase that changes with the conduction time in the 1D tissue) */
var dvMax = [ T(), T() ] ;
var dvSolver = [ 0, 1 ].map( (k) => new ComputeGL.Solver( { fragmentShader : dvdtShader.value,
    vertexShader : vertShader.value,
    uniforms : { inNew : { type : 't', value : f.vrnk }, inOld : { type : 't', value : s.vrnk },
                 inMax : { type : 't', value : dvMax[1 - k] }, dt : { type : 'f', value : dt },
                 reset : { type : 'f', value : 0.0 } },
    renderTargets : { outMax : { location : 0, target : dvMax[k] } } } ) ) ;
var dvSolverHalf = [ 0, 1 ].map( (k) => new ComputeGL.Solver( { fragmentShader : dvdtShader.value,   // comp1: f -> s
    vertexShader : vertShader.value,
    uniforms : { inNew : { type : 't', value : s.vrnk }, inOld : { type : 't', value : f.vrnk },
                 inMax : { type : 't', value : dvMax[1 - k] }, dt : { type : 'f', value : dt },
                 reset : { type : 'f', value : 0.0 } },
    renderTargets : { outMax : { location : 0, target : dvMax[k] } } } ) ) ;
var dv_last = 1 ;
function updateDvMax( reset, sv ){
    sv = sv || dvSolver ;                       // dvSolver: after comp2; dvSolverHalf: after comp1
    var k = 1 - dv_last ;
    if ( reset ) sv[k].setUniform( 'reset', 1.0 ) ;
    sv[k].render() ;
    if ( reset ) sv[k].setUniform( 'reset', 0.0 ) ;
    dv_last = k ;
}

var store   = NAMES.map( (k) => new ComputeGL.Copy( f[k], p[k] ) ) ;
var restore = NAMES.map( (k) => new ComputeGL.Copy( p[k], f[k] ) )
      .concat( NAMES.map( (k) => new ComputeGL.Copy( p[k], s[k] ) ) ) ;

/*------------------------------------------------------------------------
 * reading whole rows
 *------------------------------------------------------------------------
 */
var gl = ComputeGL.gl ;
function RowReader( target ){
    this.fb  = gl.createFramebuffer() ;
    this.buf = new Float32Array( 4*N ) ;
    this.read = function(){
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, this.fb ) ;
        gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, target.texture, 0 ) ;
        gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
        gl.readPixels( 0, 0, N, 1, gl.RGBA, gl.FLOAT, this.buf ) ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
        return this.buf ;
    } ;
}
var vReader   = new RowReader( f.vrnk ) ;          // voltage after comp2, as the 0D apps
var dvReader  = [ new RowReader( dvMax[0] ), new RowReader( dvMax[1] ) ] ;
var curReader = [ 0, 1, 2, 3 ].map( (i) => new RowReader( cur[i] ) ) ;

/*------------------------------------------------------------------------
 * steady state: ?state=<file> loads a saved state instead of prepacing;
 * tissue.saveState(name) posts the stored state as <name>. File layout:
 * the textures vrnk, cssr, mhjx, dfff, rsxr in this order, each
 * width x height x RGBA float32 (exact, so a loaded state is bit-identical)
 *------------------------------------------------------------------------
 */
var state_file = url.get('state') ;
function readTarget( target ){
    var fb  = gl.createFramebuffer() ;
    var buf = new Float32Array( 4*target.width*target.height ) ;
    gl.bindFramebuffer( gl.READ_FRAMEBUFFER, fb ) ;
    gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, target.texture, 0 ) ;
    gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
    gl.readPixels( 0, 0, target.width, target.height, gl.RGBA, gl.FLOAT, buf ) ;
    gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
    gl.deleteFramebuffer( fb ) ;
    return buf ;
}
async function saveState( name ){
    var parts = NAMES.map( (k) => readTarget( p[k] ) ) ;
    var all = new Float32Array( NAMES.length*parts[0].length ) ;
    parts.forEach( (b, i) => all.set( b, i*b.length ) ) ;
    await post( name, all.buffer ) ;
}
async function loadState( file ){
    var res = await fetch( file ) ;
    if ( !res.ok ) throw new Error( 'state file ' + file + ': HTTP ' + res.status ) ;
    var all = new Float32Array( await res.arrayBuffer() ) ;
    var n = 4*p[NAMES[0]].width*p[NAMES[0]].height ;
    if ( all.length !== NAMES.length*n ) throw new Error( 'state file ' + file + ': ' + all.length + ' values, expected ' + NAMES.length*n ) ;
    NAMES.forEach( (k, i) => p[k].updateData( all.slice( i*n, (i + 1)*n ) ) ) ;
}

/*------------------------------------------------------------------------
 * protocol
 *------------------------------------------------------------------------
 */
var tissue = {
    status : 'loading', queue : [], n_done : 0, error : null,
    config : { n : N, dx_cm : dx, D : D0, zero_d_cells : n0d, bcl : bcl, prepace_time : prepace_time,
               beats : beats, record_pre : record_pre, record_post : record_post, dt : dt,
               time_step : time_step, record_every : record_every, record_interval : record_every*time_step,
               dvdt_interval : dv_every*dt,
               n_samples : n_samples, current_cells : current_cells, drug_block : drug_block,
               drug_name : drugData['drug_name'], state_file : state_file || null },
    run : function( list ){ list.forEach( (r) => this.queue.push( r ) ) ; return this.queue.length ; },
    saveState : function( name ){                   // call when idle (after the prepace or the state load)
        phase = 'saving' ;
        tissue.status = 'saving state' ;
        saveState( name ).then( () => { phase = 'idle' ; tissue.status = 'idle' ; },
                                (e) => { tissue.error = String( e ) ; } ) ;
    },
} ;
window.tissue = tissue ;

var phase = 'prepace', step = 0, job = null, i_sample = 0, i_sample_I = 0, Vrec = null, Irec = null, stim_on = null ;

function setStimulus( on ){
    if ( on !== stim_on ){
        stim_on = on ;
        setUniform( 'I_init', on ? -pace_intensity : 0.0 ) ;
    }
}

function applyMultipliers( mult ){
    SCALE_FACTORS.forEach( (c, k) => {
        var b = ( drug_block[c] !== undefined ) ? drug_block[c] : 1.0 ;
        setUniform( c, b*mult[k] ) ;
    } ) ;
    setUniform( 'diffCoef', D0*( mult.length > 12 ? mult[12] : 1.0 ) ) ;
}

function startJob( r ){
    job = r ;
    applyMultipliers( r.mult ) ;
    restore.forEach( (c) => c.render() ) ;
    step = 0 ;
    i_sample = 0 ;
    Vrec = new Float32Array( n_samples*N ) ;
    Irec = r.currents ? new Float32Array( n_samples_I*current_cells.length*N_CURRENTS ) : null ;
    i_sample_I = 0 ;
    phase = 'run' ;
    tissue.status = 'run ' + r.name ;
}

function recordSample(){
    var v = vReader.read() ;
    for ( var x = 0 ; x < N ; x++ ) Vrec[ i_sample*N + x ] = v[ 4*x ] ;
    i_sample += 1 ;
}

/* the currents at every solver step: the I_Na and diffusion spikes last ~0.2 ms */
function recordCurrents(){
    getCurrents.render() ;
    var rows = curReader.map( (rd) => rd.read() ) ;
    current_cells.forEach( (x, c) => {
        var o = ( i_sample_I*current_cells.length + c )*N_CURRENTS ;
        for ( var k = 0 ; k < 12 ; k++ ) Irec[ o + k ] = rows[ Math.floor(k/4) ][ 4*x + (k % 4) ] ;
        Irec[ o + 12 ] = rows[3][ 4*x ] ;
    } ) ;
    i_sample_I += 1 ;
}

async function post( name, body ){
    for ( var attempt = 0 ; attempt < 5 ; attempt++ ){
        try {
            var res = await fetch( '/save/' + encodeURIComponent( name ), { method : 'POST', body : body } ) ;
            if ( res.ok ) return ;
        } catch ( e ) {}
        await new Promise( (ok) => setTimeout( ok, 1000 ) ) ;
    }
    throw new Error( 'could not save ' + name ) ;
}

async function finishJob(){
    phase = 'saving' ;
    var r = job ;
    var row = dvReader[dv_last].read() ;
    var dvdt_max = [] ;
    for ( var x = 0 ; x < N ; x++ ) dvdt_max.push( row[4*x] ) ;
    try {
        await post( r.name + '_V.f32', Vrec.buffer ) ;
        if ( Irec ) await post( r.name + '_I.f32', Irec.buffer ) ;
        var meta = Object.assign( { name : r.name, mult : r.mult, n_samples : i_sample, t0 : -record_pre,
                                    currents : !!Irec, current_every : 1, n_samples_I : Irec ? i_sample_I : 0,
                                    dvdt_max : dvdt_max }, tissue.config ) ;
        await post( r.name + '.json', JSON.stringify( meta ) ) ;
    } catch ( e ) {
        tissue.error = String( e ) ;
    }
    tissue.n_done += 1 ;
    finished.push( r.name ) ;
    job = null ;
    phase = 'idle' ;
    tissue.status = 'idle' ;
}

function frame(){
    try {
        if ( phase === 'idle' && tissue.queue.length > 0 ) startJob( tissue.queue.shift() ) ;
        if ( phase === 'prepace' || phase === 'run' ){
            for ( var i = 0 ; i < steps_per_frame ; i++ ){
                if ( phase === 'prepace' && step >= prepace_steps ){
                    store.forEach( (c) => c.render() ) ;
                    phase = 'idle' ;
                    tissue.status = 'idle' ;
                    break ;
                }
                setStimulus( (step % period_steps) < stim_steps ) ;
                comp1.render() ;
                if ( dv_every === 1 && phase === 'run' && step + 1 > record_start && step + 1 <= dv_end )
                    updateDvMax( step + 1 === record_start + 1, dvSolverHalf ) ;
                comp2.render() ;
                step += 1 ;
                if ( plot ) viewStep() ;
                if ( phase === 'prepace' ){
                    if ( step % (50*period_steps) === 0 ) tissue.status = 'prepace ' + (step*time_step/1000) + ' s' ;
                    continue ;
                }
                if ( step > record_start && step <= dv_end ) updateDvMax( dv_every !== 1 && step === record_start + 1 ) ;
                if ( step >= record_start ){
                    if ( Irec ) recordCurrents() ;
                    if ( (step - record_start) % record_every === 0 ) recordSample() ;
                }
                if ( step >= record_end ){
                    finishJob() ;
                    break ;
                }
            }
        }
    } catch ( e ) {
        tissue.error = String( e ) + ( e.stack ? '\n' + e.stack : '' ) ;
        phase = 'error' ;
        tissue.status = 'error' ;
    }
    if ( disp ) viewRender() ;
    requestAnimationFrame( frame ) ;
}

/*------------------------------------------------------------------------
 * ?view: draw V of the 1D tissue (-90 to 10 mV), the AP of the measured cell
 * (red) and of the 0D cell (blue), and the status. The display only reads
 * the state, so the results are the same with and without it.
 *------------------------------------------------------------------------
 */
var view = url.has('view') ;
var disp = null, plot = null, viewText = null, viewSteps = null, viewNow = null, viewResult = null, view_t = 0 ;
var finished = [], result_text = null ;             // names of the finished runs; the results (set by Python)
tissue.showResult = function( text ){ result_text = text ; } ;
function el( tag, css, parent ){
    var e = document.createElement( tag ) ;
    Object.assign( e.style, css || {} ) ;
    ( parent || document.body ).appendChild( e ) ;
    return e ;
}
if ( view ){
    document.body.style.margin = '10px' ;
    document.body.style.fontFamily = 'sans-serif' ;
    el( 'div', { fontSize : '17px', fontWeight : 'bold', marginBottom : '6px' } ).textContent =
        drugData['drug_name'] + '   BCL ' + bcl + ' ms   single cell (0D) and 1D tissue' ;
    var c1 = document.createElement('canvas') ;      // the single row of N cells, drawn 48 px tall
    c1.width = 1024 ; c1.height = 48 ; c1.style.display = 'block' ;
    var cs = document.createElement('canvas') ;      // scale: 0D cells, measured cell, cm
    cs.width = 1024 ; cs.height = 34 ; cs.style.display = 'block' ;
    var g = cs.getContext('2d') ;
    g.fillStyle = '#1f4fd0' ; g.fillRect( 0, 0, Math.max( 2, n0d*1024/N ), 8 ) ;
    g.fillStyle = '#d0281a' ; g.fillRect( 512 - 1, 0, 3, 8 ) ;
    g.font = '12px sans-serif' ; g.textBaseline = 'top' ; g.fillStyle = '#222' ;
    g.textAlign = 'left' ; g.fillText( '0  (' + n0d + ' isolated 0D cells, stimulated)', 0, 11 ) ;
    g.textAlign = 'center' ; g.fillText( (N*dx/2).toFixed(0) + ' cm (measured cell)', 512, 11 ) ;
    g.textAlign = 'right' ; g.fillText( (N*dx).toFixed(0) + ' cm', 1024, 11 ) ;
    var cx1 = document.createElement('canvas') ;     // V along the 1D tissue, aligned with the strip
    cx1.width = 1024 ; cx1.height = 170 ; cx1.style.display = 'block' ;
    [ c1, cs, cx1 ].forEach( (e) => document.body.appendChild( e ) ) ;
    var row = el( 'div', { display : 'flex', gap : '24px', marginTop : '6px' } ) ;
    var left = el( 'div', {}, row ) ;
    var c2 = document.createElement('canvas') ;
    c2.width = 640 ; c2.height = 230 ; c2.style.display = 'block' ;
    left.appendChild( c2 ) ;
    el( 'div', { fontSize : '13px', marginTop : '4px' }, left ).textContent =
        'red: measured cell (middle)     blue: 0D cell (cell 0)' ;
    viewSteps = el( 'div', { fontSize : '14px', whiteSpace : 'pre', lineHeight : '1.55' }, row ) ;
    viewNow = el( 'div', { fontSize : '14px', whiteSpace : 'pre', marginTop : '8px' } ) ;
    viewResult = el( 'div', { fontSize : '13px', whiteSpace : 'pre', fontFamily : 'Consolas, monospace', marginTop : '8px' } ) ;
    el( 'div', { fontSize : '12px', color : '#555', marginTop : '8px' } ).textContent =
        'strip: the 1D tissue is one row of ' + N + ' cells (' + (N*dx).toFixed(0) + ' cm), drawn ' + c1.height
        + ' px tall; V from -90 mV (blue) to 10 mV (red)' ;
    disp = new ComputeGL.Plot2D( { target : f.vrnk, prevTarget : s.vrnk, colormap : 'rainbowHotSpring', canvas : c1,
                                   minValue : -90, maxValue : 10, tipt : false, probeVisible : false, unit : 'mv' } ) ;
    disp.initialize() ;
    plot = new ComputeGL.SignalPlot( { noPltPoints : 2048, grid : 'on', nx : 5, ny : 6, canvas : c2,
                xticks : { mode : 'auto', unit : 'ms', font : '11pt Times' }, yticks : { mode : 'auto', unit : 'mv' } } ) ;
    [ [ 0.5, [0.8, 0.1, 0.0] ], [ 0.5/N, [0.1, 0.3, 0.9] ] ].forEach( (pc) => plot.addSignal( f.vrnk, {
        channel : 'r', minValue : -100, maxValue : 50, restValue : -83, color : pc[1], visible : true,
        linewidth : 2, timeWindow : 2*bcl, probePosition : [ pc[0], 0.5 ] } ) ) ;
    plot.init( 0 ) ;
}
function viewStep(){                                // after every solver step
    view_t += time_step ;
    if ( step % 25 === 0 ) plot.update( view_t ) ;
}
var STEPS = [                                       // [kind of run, title, what it does]
    [ 'state',   'Steady state',   '' ],
    [ 'control', 'Control',        'no perturbation; the currents of beat ' + ( beats + 1 ) + ' give the 13 singular directions' ],
    [ 'own',     '1D directions',  'own_v0 ... own_v12, eps = -0.5 and +0.5 (26 runs); H at the measured cell' ],
    [ '0d',      '0D directions',  '0d_v0 ... 0d_v12, eps = -0.5 and +0.5 (26 runs); H at the 0D cell' ],
    [ 'result',  'Analysis',       'Python: H of every run, insensitive space S, index; results/tissue/*.md' ] ] ;
function kindOf( name ){ return name === 'control' ? 'control' : ( /^(own|0d)_/.exec( name || '' ) || [ '', '' ] )[1] ; }
function stepNow(){                                 // index in STEPS of what the page is doing now
    if ( result_text ) return STEPS.length ;
    if ( phase === 'loading' || phase === 'prepace' ) return 0 ;
    var k = job ? kindOf( job.name ) : ( finished.length ? kindOf( finished[finished.length - 1] ) : 'control' ) ;
    var i = STEPS.findIndex( (s) => s[0] === k ) ;
    if ( !job && i === STEPS.length - 2 && finished.filter( (n) => kindOf(n) === k ).length >= 26 ) i += 1 ;
    return i ;
}
function runMeaning( name ){                        // what a run name means
    var m = /^(own|0d)_v(\d+)_eps([+-][\d.]+)$/.exec( name || '' ) ;
    if ( name === 'control' ) return 'control: the unperturbed model' ;
    if ( !m ) return name || '' ;
    return name + ':  conductances c_k x (1 ' + m[3][0] + ' ' + m[3].slice(1) + ' v' + m[2] + '_k), v' + m[2] + ' = '
        + ( m[1] === 'own' ? '1D-tissue' : '0D' ) + ' direction ' + m[2] ;
}
function drawProfile(){                             // V(x) of the whole 1D tissue now
    var v = vReader.read() ;
    var g2 = cx1.getContext('2d'), W = cx1.width, H = cx1.height, T = 14, B = 20 ;
    var vy = (u) => T + ( H - T - B )*( 40 - Math.max( -90, Math.min( 40, u ) ) )/130 ;
    var xp = (i) => W*( i + 0.5 )/N ;
    g2.clearRect( 0, 0, W, H ) ;
    g2.font = '11px sans-serif' ; g2.lineWidth = 1 ;
    [ 40, 0, -40, -80 ].forEach( (u) => {
        g2.strokeStyle = '#e2e2e2' ; g2.beginPath() ; g2.moveTo( 0, vy(u) ) ; g2.lineTo( W, vy(u) ) ; g2.stroke() ;
        g2.fillStyle = '#666' ; g2.textAlign = 'left' ; g2.fillText( u + ' mV', 3, vy(u) - 2 ) ;
    } ) ;
    [ [ xp( n0d - 0.5 ), '#1f4fd0' ], [ xp( N/2 ), '#d0281a' ] ].forEach( (m) => {
        g2.strokeStyle = m[1] ; g2.setLineDash( [ 4, 3 ] ) ; g2.beginPath() ; g2.moveTo( m[0], T ) ; g2.lineTo( m[0], H - B ) ; g2.stroke() ;
    } ) ;
    g2.setLineDash( [] ) ;
    g2.strokeStyle = '#111' ; g2.lineWidth = 1.6 ; g2.beginPath() ;
    for ( var i = 0 ; i < N ; i++ ){
        if ( i ) g2.lineTo( xp(i), vy( v[4*i] ) ) ; else g2.moveTo( xp(i), vy( v[4*i] ) ) ;
    }
    g2.stroke() ;
    g2.fillStyle = '#222' ; g2.textAlign = 'left' ; g2.fillText( 'V(x) along the 1D tissue', 60, 11 ) ;
    var L = N*dx ;
    [ 0, 0.25, 0.5, 0.75, 1 ].forEach( (q) => {
        g2.textAlign = q === 0 ? 'left' : ( q === 1 ? 'right' : 'center' ) ;
        g2.fillText( ( q*L ).toFixed(0) + ' cm', q*W, H - 5 ) ;
    } ) ;
}
function viewRender(){                              // once per frame
    disp.render() ;
    plot.render() ;
    drawProfile() ;
    var now = stepNow() ;
    viewSteps.textContent = STEPS.map( (s, i) => {
        var mark = i < now ? '✓' : ( i === now ? '▶' : ' ' ) ;
        var info = s[2] ;
        if ( s[0] === 'state' ) info = state_file ? 'loaded from steady_states/' + state_file.split('/').pop().replace( '.f32', '.npz' )
                                                   + ' (no prepacing)'
                                                 : phase === 'prepace' ? 'prepacing ' + prepace_time/1000 + ' s at BCL ' + bcl + ' ms:  '
                                                                         + Math.floor( step*time_step/1000 ) + ' s done'
                                                                       : 'prepaced ' + prepace_time/1000 + ' s at BCL ' + bcl + ' ms' ;
        if ( s[0] === 'own' || s[0] === '0d' ) info = finished.filter( (n) => kindOf(n) === s[0] ).length + ' of 26 done.   ' + info ;
        return mark + '  ' + ( i + 1 ) + '. ' + s[1] + '\n       ' + info ;
    } ).join( '\n' ) ;
    viewNow.textContent = ( phase === 'run' && !result_text )
        ? 'Now: ' + runMeaning( job && job.name ) + '\n       beat ' + Math.min( beats + 1, Math.floor( step/period_steps ) + 1 )
          + ' of ' + ( beats + 1 ) + '  (every run starts from the steady state, paces ' + beats + ' beats, records beat ' + ( beats + 1 ) + ')'
        : 'Now: ' + ( result_text ? 'finished; close this window to end'
                    : phase === 'idle' ? ( now === STEPS.length - 1 ? 'Python is computing H and the index'
                                                                     : 'waiting for the next runs from Python' )
                    : tissue.status ) ;
    viewResult.textContent = result_text || '' ;
}

init.forEach( (sv) => sv.render() ) ;
applyMultipliers( [ 1,1,1,1,1,1,1,1,1,1,1,1,1 ] ) ;
if ( state_file ){
    phase = 'loading' ;
    tissue.status = 'loading state' ;
    loadState( state_file ).then( () => { phase = 'idle' ; tissue.status = 'idle' ; },
                                  (e) => { tissue.error = String( e ) ; phase = 'error' ; tissue.status = 'error' ; } ) ;
}else{
    tissue.status = 'prepace' ;
}
console.log( 'tissue: ' + JSON.stringify( tissue.config ) ) ;
requestAnimationFrame( frame ) ;
} ) ;
