/*========================================================================
 * 2D TNNP 2D tissue paced from isolated (0D) cells in its centre
 *
 * The 2D version of 1D-TNNP-tissue: an N x N 2D tissue run by the same shaders.
 * The n0d x n0d cells around the centre cell (N/2, N/2) have no diffusion and
 * are the only ones stimulated, so they are exact 0D cells; the wave they start
 * spreads as a circle to the no-flux edges.
 *
 * Protocol as the 1D tissue: prepace for prepace_time at period bcl and store the
 * state; every queued run restores it, applies its multipliers, paces `beats`
 * beats and records the next one from record_pre before to record_post after
 * its stimulus at 8 probe cells (V; in the control run also the 12 currents
 * and the diffusion current at the first n_current_probes probes). The maximum
 * dV/dt at the solver step is kept for every cell.
 * Driven from run_paced2d.py through window.tissue (same interface as the 1D tissue).
 *
 * URL options: n, dx [cm], D [cm^2/ms], zero (0D patch size in cells), bcl [ms],
 * prepace [ms], beats, pre, post [ms], dt [ms], spf, probes (x0,y0,x1,y1,... cells)
 *========================================================================
 */
define([    'require',
            'shader!vertShader.vert',
            'shader!initShader.frag',
            'shader!compShader.frag',
            'shader!getCurrentsShader.frag',
            'shader!dvdtShader.frag',
            'shader!gatherShader.frag',
            'ComputeGL/ComputeGL'
            ],
function(   require,
            vertShader,
            initShader,
            compShader,
            getCurrentsShader,
            dvdtShader,
            gatherShader,
            ComputeGL
            ){
"use strict" ;

var url = new URLSearchParams( window.location.search ) ;
function num( key, def ){ return url.has(key) ? parseFloat( url.get(key) ) : def ; }

var N               = Math.round( num('n', 256) ) ;
var dx              = num('dx', 24./1024.) ;        // cm
var D0              = num('D', 0.001) ;             // cm^2/ms, diffCoef of the 2D apps
var n0d             = Math.round( num('zero', 5) ) ;
var bcl             = num('bcl', 1000) ;            // ms
var prepace_time    = num('prepace', 1000000) ;     // ms
var beats           = Math.round( num('beats', 20) ) ;
var record_pre      = num('pre', 100) ;             // ms
var record_post     = num('post', 500) ;            // ms
var dt              = num('dt', 0.02) ;             // ms
var steps_per_frame = Math.round( num('spf', 1000) ) ;
var corner = ( url.get('patch') === 'corner' ) ;        // 0D patch in the corner (0, 0) instead of the centre
var cx = Math.round( N/2 ), cy = Math.round( N/2 ) ;   // centre cell of the 2D tissue
var r_mid = Math.round( N/4 ) ;                          // measured cell: half way to the edge (1.5 cm)
// probe cells: the 0D centre cell, the measured cell (+x), the same distance on the diagonal,
// then 0.5, 1, 2 cm along +x and the measured distance along -x and +y (symmetry checks)
// corner patch: the 0D corner cell, the centre of the 2D tissue (measured), the same distance on the two edges,
// then the diagonal at N/16, N/8, N/4, 3N/8 (V only; the last two give the CV)
var r_c = Math.round( Math.SQRT2*cx ) ;
var probes = url.has('probes') ? url.get('probes').split(',').map( (v) => parseInt(v) ) : corner ?
    [ 0,0,  cx,cy,  Math.min( N - 1, r_c ),0,  0,Math.min( N - 1, r_c ),
      Math.round(N/16),Math.round(N/16),  Math.round(N/8),Math.round(N/8),  Math.round(N/4),Math.round(N/4),
      Math.round(3*N/8),Math.round(3*N/8) ] :
    [ cx,cy,  cx + r_mid,cy,  cx + Math.round(r_mid/Math.SQRT2),cy + Math.round(r_mid/Math.SQRT2),
      cx + Math.round(0.5/dx),cy,  cx + Math.round(1/dx),cy,  cx + Math.round(2/dx),cy,
      cx - r_mid,cy,  cx,cy + r_mid ] ;
var h0 = Math.floor( (n0d - 1)/2 ) ;                     // 0D patch: cells cx-h0 .. cx-h0+n0d-1
var patch = corner ? [ 0., 0., n0d/N, n0d/N ] : [ (cx - h0)/N, (cy - h0)/N, (cx - h0 + n0d)/N, (cy - h0 + n0d)/N ] ;
probes = Array.from( { length : 8 }, (_, i) => [ probes[2*i], probes[2*i + 1] ] ) ;
var N_CURRENT_PROBES = 3 ;      // currents at the 0D cell, the measured cell and the diagonal cell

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
// ?clean: only the V map and a pause button, for screenshots; paces at BCL until closed (no runs, no recording)
var clean           = url.has('clean') ;
if ( clean ) prepace_steps = Infinity ;
var paused          = false ;
var record_start    = Math.round( (beats*bcl - record_pre ) / time_step ) ;
var record_end      = Math.round( (beats*bcl + record_post) / time_step ) ;
var record_every    = Math.max( 1, Math.round( record_interval / time_step ) ) ;
var n_samples       = Math.floor( (record_end - record_start)/record_every ) + 1 ;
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
function T( w, h ){ return new ComputeGL.FloatRenderTarget( w || N, h || N ) ; }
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
        ds_y        : { type : 'f', value : N*dx } ,
        zeroRect    : { type : 'v4', value : patch } ,
        stimRect    : { type : 'v4', value : patch } ,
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

/* running max of dV/dt at the solver step over the recording window */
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

/* probe gather: 8 x 1 targets with the texels of the probe cells */
var gat = [ T(8, 1), T(8, 1), T(8, 1), T(8, 1), T(8, 1) ] ;
var gatherUniforms = { inV : { type : 't', value : f.vrnk },
    inC0 : { type : 't', value : cur[0] }, inC1 : { type : 't', value : cur[1] },
    inC2 : { type : 't', value : cur[2] }, inC3 : { type : 't', value : cur[3] } } ;
probes.forEach( (c, i) => {
    gatherUniforms['p' + i] = { type : 'v2', value : [ (c[0] + 0.5)/N, (c[1] + 0.5)/N ] } ;
} ) ;
var gather = new ComputeGL.Solver( { fragmentShader : gatherShader.value, vertexShader : vertShader.value,
    uniforms : gatherUniforms,
    renderTargets : { outV  : { location : 0, target : gat[0] }, outC0 : { location : 1, target : gat[1] },
                      outC1 : { location : 2, target : gat[2] }, outC2 : { location : 3, target : gat[3] },
                      outC3 : { location : 4, target : gat[4] } } } ) ;

var store   = NAMES.map( (k) => new ComputeGL.Copy( f[k], p[k] ) ) ;
var restore = NAMES.map( (k) => new ComputeGL.Copy( p[k], f[k] ) )
      .concat( NAMES.map( (k) => new ComputeGL.Copy( p[k], s[k] ) ) ) ;

/*------------------------------------------------------------------------
 * reading textures
 *------------------------------------------------------------------------
 */
var gl = ComputeGL.gl ;
function Reader( target, w, h ){
    this.fb  = gl.createFramebuffer() ;
    this.buf = new Float32Array( 4*w*h ) ;
    this.read = function(){
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, this.fb ) ;
        gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, target.texture, 0 ) ;
        gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
        gl.readPixels( 0, 0, w, h, gl.RGBA, gl.FLOAT, this.buf ) ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
        return this.buf ;
    } ;
}
var gatReader = gat.map( (g) => new Reader( g, 8, 1 ) ) ;
var dvReader  = [ new Reader( dvMax[0], N, N ), new Reader( dvMax[1], N, N ) ] ;

/*------------------------------------------------------------------------
 * steady state: ?state=<file> loads a saved state instead of prepacing;
 * tissue.saveState(name) posts the stored state as <name>. File layout:
 * the textures vrnk, cssr, mhjx, dfff, rsxr in this order, each
 * N x N x RGBA float32 (exact, so a loaded state is bit-identical)
 *------------------------------------------------------------------------
 */
var state_file = url.get('state') ;
async function saveState( name ){
    var all = new Float32Array( NAMES.length*4*N*N ) ;
    NAMES.forEach( (k, i) => {
        var rd = new Reader( p[k], N, N ) ;
        all.set( rd.read(), i*4*N*N ) ;
        gl.deleteFramebuffer( rd.fb ) ;
    } ) ;
    await post( name, all.buffer ) ;
}
async function loadState( file ){
    var res = await fetch( file ) ;
    if ( !res.ok ) throw new Error( 'state file ' + file + ': HTTP ' + res.status ) ;
    var all = new Float32Array( await res.arrayBuffer() ) ;
    var n = 4*N*N ;
    if ( all.length !== NAMES.length*n ) throw new Error( 'state file ' + file + ': ' + all.length + ' values, expected ' + NAMES.length*n ) ;
    NAMES.forEach( (k, i) => p[k].updateData( all.slice( i*n, (i + 1)*n ) ) ) ;
}

/*------------------------------------------------------------------------
 * protocol
 *------------------------------------------------------------------------
 */
var tissue = {
    status : 'loading', queue : [], n_done : 0, error : null,
    config : { geometry : corner ? '2d corner' : '2d centre', centre : [ cx, cy ],
               patch_cells : corner ? [ 0, 0, n0d ] : [ cx - h0, cy - h0, n0d ], n : N, dx_cm : dx, D : D0, zero_d_cells : n0d, bcl : bcl, prepace_time : prepace_time,
               beats : beats, record_pre : record_pre, record_post : record_post, dt : dt,
               time_step : time_step, record_every : record_every, record_interval : record_every*time_step,
               dvdt_interval : dv_every*dt,
               n_samples : n_samples, probes : probes, n_current_probes : N_CURRENT_PROBES,
               drug_block : drug_block, drug_name : drugData['drug_name'], state_file : state_file || null },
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
    Vrec = new Float32Array( n_samples*8 ) ;
    Irec = r.currents ? new Float32Array( n_samples_I*N_CURRENT_PROBES*N_CURRENTS ) : null ;
    i_sample_I = 0 ;
    phase = 'run' ;
    tissue.status = 'run ' + r.name ;
}

function recordSample(){
    gather.render() ;
    var v = gatReader[0].read() ;
    for ( var i = 0 ; i < 8 ; i++ ) Vrec[ i_sample*8 + i ] = v[ 4*i ] ;
    i_sample += 1 ;
}

/* the currents at every solver step: the I_Na and diffusion spikes last ~0.2 ms */
function recordCurrents(){
    getCurrents.render() ;
    gather.render() ;
    var rows = [ 1, 2, 3, 4 ].map( (k) => gatReader[k].read() ) ;
    for ( var c = 0 ; c < N_CURRENT_PROBES ; c++ ){
        var o = ( i_sample_I*N_CURRENT_PROBES + c )*N_CURRENTS ;
        for ( var k = 0 ; k < 12 ; k++ ) Irec[ o + k ] = rows[ Math.floor(k/4) ][ 4*c + (k % 4) ] ;
        Irec[ o + 12 ] = rows[3][ 4*c ] ;
    }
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
    var all = dvReader[dv_last].read() ;
    var dvdt_max = probes.map( (c) => all[ 4*( c[1]*N + c[0] ) ] ) ;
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
        if ( ( phase === 'prepace' || phase === 'run' ) && !paused ){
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
 * ?view: draw V of the 2D tissue (-90 to 10 mV), the AP of the measured cell
 * (red, centre) and of the 0D cell (blue, stimulated patch), and the status.
 * The display only reads the state, so the results are the same with and
 * without it.
 *------------------------------------------------------------------------
 */
var view = url.has('view') ;
var disp = null, plot = null, viewSteps = null, viewNow = null, viewResult = null, view_t = 0 ;
var finished = [], result_text = null ;             // names of the finished runs; the results (set by Python)
tissue.showResult = function( text ){ result_text = text ; } ;
function el( tag, css, parent ){
    var e = document.createElement( tag ) ;
    Object.assign( e.style, css || {} ) ;
    ( parent || document.body ).appendChild( e ) ;
    return e ;
}
var cleanTime = null ;
if ( clean ){                                       // the V map alone; the controls sit below it
    var size = Math.round( num('cw', 768) ) ;
    document.body.style.margin = '10px' ;
    document.body.style.fontFamily = 'sans-serif' ;
    var c1 = document.createElement('canvas') ;
    c1.width = size ; c1.height = size ; c1.style.display = 'block' ;
    document.body.appendChild( c1 ) ;
    var bar = el( 'div', { display : 'flex', alignItems : 'center', gap : '14px', marginTop : '8px', fontSize : '14px' } ) ;
    var btn = el( 'button', { fontSize : '14px', padding : '4px 14px', minWidth : '90px' }, bar ) ;
    cleanTime = el( 'span', { fontVariantNumeric : 'tabular-nums' }, bar ) ;
    var toggle = function(){ paused = !paused ; btn.textContent = paused ? '▶ Run' : '⏸ Pause' ; } ;
    btn.textContent = '⏸ Pause' ;
    btn.onclick = toggle ;
    document.addEventListener( 'keydown', (e) => { if ( e.code === 'Space' ){ e.preventDefault() ; toggle() ; } } ) ;
    disp = new ComputeGL.Plot2D( { target : f.vrnk, prevTarget : s.vrnk, colormap : 'rainbowHotSpring', canvas : c1,
                                   minValue : -90, maxValue : 10, tipt : false, probeVisible : false, unit : 'mv' } ) ;
    disp.initialize() ;
}
if ( view && !clean ){
    document.body.style.margin = '10px' ;
    document.body.style.fontFamily = 'sans-serif' ;
    el( 'div', { fontSize : '17px', fontWeight : 'bold', marginBottom : '6px' } ).textContent =
        drugData['drug_name'] + '   BCL ' + bcl + ' ms   paced 2D tissue' ;
    var row = el( 'div', { display : 'flex', gap : '20px' } ) ;
    var box = el( 'div', { position : 'relative', width : '512px', height : '512px', flex : 'none' }, row ) ;
    var c1 = document.createElement('canvas') ;
    c1.width = 512 ; c1.height = 512 ; c1.style.display = 'block' ;
    box.appendChild( c1 ) ;
    var ov = document.createElement('canvas') ;      // marks: stimulated 0D patch (blue), measured cell (red)
    ov.width = 512 ; ov.height = 512 ;
    Object.assign( ov.style, { position : 'absolute', left : '0', top : '0', pointerEvents : 'none' } ) ;
    box.appendChild( ov ) ;
    var g = ov.getContext('2d') ;
    var px = (x, y) => [ x/N*512, 512 - y/N*512 ] ;  // texture cell -> canvas pixel (texture row 0 at the bottom)
    var q0 = corner ? px( 0, n0d ) : px( cx - n0d/2, cy + n0d/2 ) ;
    g.strokeStyle = '#1f4fd0' ; g.lineWidth = 3 ; g.strokeRect( q0[0], q0[1], Math.max( 6, n0d/N*512 ), Math.max( 6, n0d/N*512 ) ) ;
    var qm = px( cx + 0.5, cy + 0.5 ) ;
    g.strokeStyle = '#d0281a' ; g.lineWidth = 2 ; g.beginPath() ; g.arc( qm[0], qm[1], 7, 0, 2*Math.PI ) ; g.stroke() ;
    g.font = '13px sans-serif' ; g.fillStyle = '#fff' ;
    g.fillText( 'measured cell (centre)', qm[0] + 10, qm[1] - 8 ) ;
    g.fillText( n0d + ' x ' + n0d + ' isolated 0D cells (stimulated)', 12, corner ? 498 : q0[1] - 8 ) ;
    var right = el( 'div', {}, row ) ;
    var c2 = document.createElement('canvas') ;
    c2.width = 560 ; c2.height = 240 ; c2.style.display = 'block' ;
    right.appendChild( c2 ) ;
    el( 'div', { fontSize : '13px', marginTop : '4px' }, right ).textContent =
        'red: measured cell (centre)     blue: 0D cell (stimulated corner)' ;
    viewSteps = el( 'div', { fontSize : '14px', whiteSpace : 'pre', lineHeight : '1.55', marginTop : '10px' }, right ) ;
    viewNow = el( 'div', { fontSize : '14px', whiteSpace : 'pre', marginTop : '8px' } ) ;
    viewResult = el( 'div', { fontSize : '13px', whiteSpace : 'pre', fontFamily : 'Consolas, monospace', marginTop : '8px' } ) ;
    el( 'div', { fontSize : '12px', color : '#555', marginTop : '8px' } ).textContent =
        'map: the 2D tissue, ' + N + ' x ' + N + ' cells (' + (N*dx).toFixed(0) + ' x ' + (N*dx).toFixed(0)
        + ' cm); V from -90 mV (blue) to 10 mV (red)' ;
    disp = new ComputeGL.Plot2D( { target : f.vrnk, prevTarget : s.vrnk, colormap : 'rainbowHotSpring', canvas : c1,
                                   minValue : -90, maxValue : 10, tipt : false, probeVisible : false, unit : 'mv' } ) ;
    disp.initialize() ;
    plot = new ComputeGL.SignalPlot( { noPltPoints : 2048, grid : 'on', nx : 5, ny : 6, canvas : c2,
                xticks : { mode : 'auto', unit : 'ms', font : '11pt Times' }, yticks : { mode : 'auto', unit : 'mv' } } ) ;
    var p0d = corner ? [ 0.5/N, 0.5/N ] : [ (cx + 0.5)/N, (cy + 0.5)/N ] ;
    [ [ [ (cx + 0.5)/N, (cy + 0.5)/N ], [0.8, 0.1, 0.0] ], [ p0d, [0.1, 0.3, 0.9] ] ].forEach( (pc) => plot.addSignal( f.vrnk, {
        channel : 'r', minValue : -100, maxValue : 50, restValue : -83, color : pc[1], visible : true,
        linewidth : 2, timeWindow : 2*bcl, probePosition : pc[0] } ) ) ;
    plot.init( 0 ) ;
}
function viewStep(){                                // after every solver step
    view_t += time_step ;
    if ( step % 25 === 0 ) plot.update( view_t ) ;
}
var STEPS = [                                       // [kind of run, title, what it does]
    [ 'state',   'Steady state',   '' ],
    [ 'control', 'Control',        'no perturbation; the currents of beat ' + ( beats + 1 ) + ' give the 13 singular directions' ],
    [ 'own',     '2D directions',  'own_v0 ... own_v12, eps = -0.5 and +0.5 (26 runs); H at the measured cell' ],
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
        + ( m[1] === 'own' ? '2D-tissue' : '0D' ) + ' direction ' + m[2] ;
}
function viewRender(){                              // once per frame
    disp.render() ;
    if ( clean ){
        var t = step*time_step ;
        cleanTime.textContent = 't = ' + t.toFixed(0) + ' ms   (beat ' + ( Math.floor( t/bcl ) + 1 ) + ', '
            + ( t % bcl ).toFixed(0) + ' ms after the stimulus)   BCL ' + bcl + ' ms   space: pause' ;
        return ;
    }
    plot.render() ;
    var now = stepNow() ;
    viewSteps.textContent = STEPS.map( (s, i) => {
        var mark = i < now ? '✓' : ( i === now ? '▶' : ' ' ) ;
        var info = s[2] ;
        if ( s[0] === 'state' ) info = state_file ? 'loaded from steady_states/' + state_file.split('/').pop().replace( '.f32', '.npz' )
                                                   + ' (no prepacing)'
                                                 : phase === 'prepace' ? 'prepacing ' + prepace_time/1000 + ' s at BCL ' + bcl + ' ms:  '
                                                                         + Math.floor( step*time_step/1000 ) + ' s done'
                                                                       : 'prepaced ' + prepace_time/1000 + ' s at BCL ' + bcl + ' ms' ;
        if ( s[0] === 'own' ) info = finished.filter( (n) => kindOf(n) === s[0] ).length + ' of 26 done.   ' + info ;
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
console.log( 'paced 2D tissue: ' + JSON.stringify( tissue.config ) ) ;
requestAnimationFrame( frame ) ;
} ) ;
