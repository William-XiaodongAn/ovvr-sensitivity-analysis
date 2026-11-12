/*@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 * 2D TNNP MODEL
 *
 * PROGRAMMER   :   ABOUZAR KABOUDIAN
 * DATE         :   Wed 30 Aug 2017 05:44:10 PM EDT 
 * PLACE        :   Chaos Lab @ GaTech, Atlanta, GA
 *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 */
define([    'require',
            'shader!vertShader.vert',
            'shader!initShader.frag',
            'shader!compShader.frag',
            'shader!getCurrentsShader.frag',
            'shader!clickShader.frag',
            'shader!bvltShader.frag',
            'shader!tipFindShader.frag',
            'ComputeGL/ComputeGL'
            ],
function(   require,
            vertShader,
            initShader,
            compShader,
            getCurrentsShader,
            clickShader,
            bvltShader,
            tipFindShader,
            ComputeGL
            ){
"use strict" ;

/*========================================================================
 * Global Parameters
 *========================================================================
 */
var log = console.log ;
var params ;
var env ;
var gui ;

// URL options, merged with window.simParams when a page that loads the app sets them (the viewer page)
function simParams(){
    var q = new URLSearchParams( window.location.search ) ;
    if ( window.simParams ){
        Object.keys( window.simParams ).forEach( ( k ) => q.set( k, String( window.simParams[k] ) ) ) ;
    }
    return q ;
}

/*========================================================================
 * createGui
 *========================================================================
 */
function createGui(){
    gui = new dat.GUI({width:300}) ;

/*-------------------------------------------------------------------------
 * Model Parameters
 *-------------------------------------------------------------------------
 */
//    gui.mdlPrmFldr  =   gui.addFolder( 'Model Parameters'   ) ;
//    addCoeficients(     gui.mdlPrmFldr, ['C_m', 'diffCoef'] ,
//                        [env.comp1,env.comp2], {min:0}) ;
//
/*------------------------------------------------------------------------
 * Time Coeficients
 *------------------------------------------------------------------------
 */
//    gui.tcfPrmFldr = gui.addFolder( 'Time Coeficients' ) ;
//    addCoeficients( gui.tcfPrmFldr, [
//                                    'C_tau_x1',
//                                    'C_tau_m',
//                                    'C_tau_h',
//                                    'C_tau_j',
//                                    'C_tau_d',
//                                    'C_tau_f',
//                                ] ,
//                    [env.comp1,env.comp2 ] ) ;
//    gui.tcfPrmFldr.open() ;
//
/*------------------------------------------------------------------------
 * Solver Parameters
 *------------------------------------------------------------------------
 */
//    gui.slvPrmFldr  = gui.addFolder( 'Solver Parameters' ) ;
//    gui.slvPrmFldr.add( env, 'dt').name('Delta t').onChange(
//         function(){
//            ComputeGL.setUniformInSolvers('dt', env.dt,
//                    [env.comp1,env.comp2 ]) ;
//         }
//    );
//
//    gui.slvPrmFldr.add( env, 'ds_x' ).name( 'Domain size-x').onChange(
//        function(){
//            ComputeGL.setUniformInSolvers('ds_x', env.ds_x,
//                    [env.comp1,env.comp2 ]) ;
//        }
//    ) ;
//    gui.slvPrmFldr.add( env, 'ds_y' ).name( 'Domain size-y').onChange(
//        function(){
//            ComputeGL.setUniformInSolvers('ds_y', env.ds_y,
//                    [env.comp1,env.comp2 ]) ;
//        }
//    ) ;
//
//    gui.slvPrmFldr.add( env, 'width').name( 'x-resolution' )
//    .onChange( function(){
//        ComputeGL.resizeRenderTargets(
//                [fmhjd,fvcxf,smhjd,svcxf], env.width, env.height);
//    } ) ;
//
//    gui.slvPrmFldr.add( env, 'height').name( 'y-resolution' )
//    .onChange( function(){
//        ComputeGL.resizeRenderTargets(
//            [
//                env.fmhjd,
//                env.fvcxf,
//                env.smhjd,
//                env.svcxf
//            ],
//            env.width,
//            env.height);
//    } ) ;
//
/*------------------------------------------------------------------------
 * Display Parameters
 *------------------------------------------------------------------------
 */
    gui.dspPrmFldr  = gui.addFolder( 'Display Parameters' ) ;
    gui.dspPrmFldr.add( env, 'colormap',
            ComputeGL.getColormapList())
                .onChange(  function(){
                                env.disp.setColormap(env.colormap);
                                refreshDisplay() ;
                            }   ).name('Colormap') ;

    gui.dspPrmFldr.add( env, 'probeVisiblity').name('Probe Visiblity')
        .onChange(function(){
            env.disp.setProbeVisiblity(env.probeVisiblity);
            refreshDisplay() ;
        } ) ;
    gui.dspPrmFldr.add( env, 'frameRate').name('Frame Rate Limit')
        .min(60).max(10000).step(60)

    gui.dspPrmFldr.add( env, 'timeWindow').name('Signal Window [ms]')
    .onChange( function(){
        env.plot.updateTimeWindow(env.timeWindow) ;
        refreshDisplay() ;
    } ) ;

/*------------------------------------------------------------------------
 * tipt
 *------------------------------------------------------------------------
 */
    gui.tptPrmFldr = gui.dspPrmFldr.addFolder( 'Tip Trajectory') ;
    gui.tptPrmFldr.add( env, 'tiptVisiblity' )
        .name('Plot Tip Trajectory?')
        .onChange(function(){
            env.disp.setTiptVisiblity(env.tiptVisiblity) ;
            refreshDisplay() ;
        } ) ;
    gui.tptPrmFldr.add( env, 'tiptThreshold').name( 'Threshold [mv]')
        .onChange( function(){
                env.disp.setTiptThreshold( env.tiptThreshold ) ;
                } ) ;
    gui.tptPrmFldr.open() ;

    gui.dspPrmFldr.open() ;

/*------------------------------------------------------------------------
 * save
 *------------------------------------------------------------------------
 */
    var svePrmFldr = gui.addFolder('Save Canvases') ;
    svePrmFldr.add( env, 'savePlot2DPrefix').name('File Name Prefix') ;
    svePrmFldr.add( env, 'savePlot2D' ).name('Save Plot2D') ;

/*------------------------------------------------------------------------
 * vltBreak
 *------------------------------------------------------------------------
 */
    gui.vltBreak = gui.addFolder( 'Break Voltage' );
    gui.vltBreak.add( env, 'vltBreak' ).name( 'Autobreak?') ;
    gui.vltBreak.add( env, 'ry'         ).onChange(function(){
        env.breakVlt.setUniform('ry', env.ry) ;
    } ) ;
    gui.vltBreak.add( env, 'breakTime').name('Break Time [ms]') ;

/*------------------------------------------------------------------------
 * Simulation
 *------------------------------------------------------------------------
 */
    gui.smlPrmFldr  = gui.addFolder(    'Simulation'    ) ;
    gui.smlPrmFldr.add( env,  'clickRadius' )
        .min(0.01).max(1.0).step(0.01)
        .name('Click Radius')
        .onChange(function(){
                env.click.setUniform('clickRadius',env.clickRadius) ;
                } ) ;
    gui.smlPrmFldr.add( env,
        'clicker',
        [   'Conduction Block',
            'Pace Region',
            'Signal Loc. Picker',
            'Autopace Loc. Picker'  ] ).name('Clicker Type') ;

    gui.smlPrmFldr.add( env, 'time').name('Solution Time [ms]').listen() ;

    gui.smlPrmFldr.add( env, 'initialize').name('Initialize') ;
    gui.smlPrmFldr.add( env, 'solve').name('Solve/Pause') ;
    gui.smlPrmFldr.open() ;

/*------------------------------------------------------------------------
 * addCoeficients
 *------------------------------------------------------------------------
 */
    function addCoeficients( fldr,
            coefs,
            solvers ,
            options ){
        var coefGui = {} ;
        var min = undefined ;
        var max = undefined ;
        if (options != undefined ){
            if (options.min != undefined ){
                min = options.min ;
            }
            if (options.max != undefined ){
                max = options.max ;
            }
        }
        for(var i=0; i<coefs.length; i++){
            var coef = addCoef(fldr,coefs[i],solvers) ;
            if (min != undefined ){
                coef.min(min) ;
            }
            if (max != undefined ){
                coef.max(max) ;
            }
            coefGui[coefs[i]] = coef ;
        }
        return coefGui ;

        /* addCoef */
        function addCoef( fldr,
                coef,
                solvers     ){
            var coefGui =   fldr.add( env, coef )
                .onChange(
                        function(){
                        ComputeGL.setUniformInSolvers(  coef,
                                env[coef],
                                solvers  ) ;
                        } ) ;

            return coefGui ;

        }
    }

    return ;
} /* End of createGui */

/*========================================================================
 * Environment
 *========================================================================
 */
function Environment(){
    this.running = false ;

    /* Model Parameters         */
    this.capacitance= 0.185,

    this.C_m        = 1.0 ;
    this.diffCoef   = 0.001 ;

    this.minVlt     = -100 ;
    this.maxVlt     = 50. ;
    this.I_init     = 0.0 ;
    this.stimRect   = [0., 0., 1., 1.] ;   // stimulated region (whole 2D tissue by default)
    this.cellType   = 0 ;

    /* Display Parameters       */
    this.colormap    =   'rainbowHotSpring';
    this.dispWidth   =   512 ;
    this.dispHeight  =   512 ;
    this.frameRate   =   8000 ;
    this.timeWindow  =   1000 ;
    this.probeVisiblity = false ;

    this.tiptVisiblity= false ;
    this.tiptThreshold=  -80.;
    this.tiptColor    = "#FFFFFF";

    /* Solver Parameters        */
    // ?size=<pixels> and ?ds=<cm> set the grid and the domain (default 512 px, 12 cm)
    var q = simParams() ;
    this.width       =   q.has('size') ? parseInt( q.get('size') ) : 512 ;
    this.height      =   this.width ;
    // ?dt=<ms> overrides the solver step (0.1 ms; the paper's ode15s results need ~0.02 ms)
    this.dt          =   simParams().has('dt') ? parseFloat( simParams().get('dt') ) : 1.e-1 ;
    this.cfl         =   1.0 ;
    this.ds_x        =   q.has('ds') ? parseFloat( q.get('ds') ) : 12 ;
    this.ds_y        =   this.ds_x ;
    this.C_Na        =   1.0 ;
    this.C_NaCa      =   1.0 ;
    this.C_to        =   1.0 ;
    this.C_CaL       =   1.0 ;
    this.C_Kr        =   1.0 ;
    this.C_Ks        =   1.0 ;
    this.C_K1        =   1.0 ;
    this.C_NaK       =   1.0 ;
    this.C_bNa       =   1.0 ;
    this.C_pK        =   1.0 ;
    this.C_bCa       =   1.0 ;
    this.C_pCa       =   1.0 ;
    this.C_leak      =   1.0 ;
    this.C_up        =   1.0 ;
    this.C_rel       =   1.0 ;
    this.C_xfer      =   1.0 ;

    this.EFTPC=1.0;
    this.EFTPC_multiplier=1.0 ;

    this.IC50_Na = 1.0;
    this.IC50_Kr = 1.0;
    this.IC50_CaL = 1.0;
    this.IC50_Ks = 1.0;
    this.IC50_to = 1.0;
    this.IC50_K1 = 1.0;

    this.h_Na = 1.0;
    this.h_Kr = 1.0;
    this.h_CaL = 1.0;
    this.h_Ks = 1.0;
    this.h_to = 1.0;
    this.h_K1 = 1.0;    

    /* Autopace                 */
    this.pacing      = false ;
    this.pacePeriod  = 1000 ;
    this.autoPaceRadius= 0.01 ;

    /* Solve                    */
    this.solve       = function(){
        this.running = !this.running ;
        return ;
    } ;
    this.time        = 0.0 ;
    this.clicker     = 'Pace Region';

    this.autoBreakThreshold = -40 ;
    //this.bvltNow     = breakVlt ;
    this.ry          = 0.5 ;
    this.vltBreak    = true ;
    this.breakTime   = 390 ;
    this.notBreaked  = true ;

    this.autostop    = false;
    this.autostopInterval = 300 ;

    this.savePlot2DPrefix = '' ;
    this.savePlot2D    = function(){
        this.running = false ;
        var prefix ;
        try{
            prefix = eval(env.savePlot2DPrefix) ;
        }catch(e){
            prefix = this.savePlot2DPrefix ;
        }
        ComputeGL.saveCanvas( 'canvas_1',
        {
            number  : this.time ,
            postfix : '_'+this.colormap ,
            prefix  : prefix,
            format  : 'png'
        } ) ;
    }

    /* Clicker                  */
    this.clickRadius     = 0.1 ;
    this.clickPosition   = [0.5,0.5] ;
    this.conductionValue = [-83.0,0,0] ;
    this.paceValue       = [0,0,0,0] ;
}

/*========================================================================
 * Initialization of the GPU and Container
 *========================================================================
 */
function loadWebGL()
{
    var canvas_1 = document.getElementById("canvas_1") ;
    var canvas_2 = document.getElementById("canvas_2") ;

    env = new Environment() ;
    params = env ;
/*-------------------------------------------------------------------------
 * stats
 *-------------------------------------------------------------------------
 */
    var stats       = new Stats() ;
    document.body.appendChild( stats.domElement ) ;

/*------------------------------------------------------------------------
 * defining all render targets
 *------------------------------------------------------------------------
 */
    env.fvrnk = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.svrnk = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.fcssr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.scssr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.fmhjx = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.smhjx = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.fdfff = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.sdfff = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.frsxr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.srsxr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.scurr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;

    env.current0 = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.current1 = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.current2 = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;  
    env.current3 = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.current4 = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.fvrnk.pairable = true; 
    env.current0.pairable = true;
    env.current1.pairable = true;
    env.current2.pairable = true;
    env.current3.pairable = true;
    env.current4.pairable = true;
/*------------------------------------------------------------------------
 * init solver to initialize all textures
 *------------------------------------------------------------------------
 */
    env.pTargets = function(_vrnk, _cssr, _mhjx, _dfff, _rsxr){
        this.vrit = { location : 0 , target: _vrnk } ;
        this.cssr = { location : 1 , target: _cssr } ;
        this.mhjx = { location : 2 , target: _mhjx } ;
        this.dfff = { location : 3 , target: _dfff } ;
        this.rsxr = { location : 4 , target: _rsxr } ;
    } ;

    env.pTargets2 = function(_vrnk, _cssr, _mhjx,_dfff, _rsxr){
        this.vrit = { location : 0 , target: _vrnk } ;
        this.cssr = { location : 1 , target: _cssr } ;
        this.mhjx = { location : 2 , target: _mhjx } ;
        this.dfff = { location : 3 , target: _dfff } ;
        this.rsxr = { location : 4 , target: _rsxr } ;
    } ;    

    env.finit  = new ComputeGL.Solver( {
        fragmentShader  : initShader.value ,
        vertexShader    : vertShader.value ,
        uniforms        : {
            cellType    : { type : 'i', value : env.cellType    } ,
            useUniformState : { type : 'i', value : 0 } ,
            u_vrnk : { type : 'v4', value : [0,0,0,0] } , u_cssr : { type : 'v4', value : [0,0,0,0] } ,
            u_mhjx : { type : 'v4', value : [0,0,0,0] } , u_dfff : { type : 'v4', value : [0,0,0,0] } ,
            u_rsxr : { type : 'v4', value : [0,0,0,0] } ,
        } ,
        renderTargets   : 
            new env.pTargets(   env.fvrnk, env.fcssr, 
                                env.fmhjx, env.fdfff, env.frsxr     ) ,
       
    } ) ;
    env.sinit = new ComputeGL.Solver( {
        fragmentShader  : initShader.value ,
        vertexShader    : vertShader.value ,
        uniforms        : {
            cellType    : { type : 'i', value : env.cellType    } ,
            useUniformState : { type : 'i', value : 0 } ,
            u_vrnk : { type : 'v4', value : [0,0,0,0] } , u_cssr : { type : 'v4', value : [0,0,0,0] } ,
            u_mhjx : { type : 'v4', value : [0,0,0,0] } , u_dfff : { type : 'v4', value : [0,0,0,0] } ,
            u_rsxr : { type : 'v4', value : [0,0,0,0] } ,
        } ,
        renderTargets   : 
            new env.pTargets(   env.svrnk, env.scssr, 
                                env.smhjx, env.sdfff, env.srsxr     ) ,
       
    } ) ;

/*------------------------------------------------------------------------
 * comp1 and comp2 solvers for time stepping
 *------------------------------------------------------------------------
 */
    env.compUniforms = function(_vrnk, _cssr, _mhjx, _dfff, _rsxr ){
        /* input textures */
        this.inVrnk     = { type : 't', value : _vrnk           } ;
        this.inCssr     = { type : 't', value : _cssr           } ;
        this.inMhjx     = { type : 't', value : _mhjx           } ;
        this.inDfff     = { type : 't', value : _dfff           } ;
        this.inRsxr     = { type : 't', value : _rsxr           } ;

        /* -------------- */
        this.I_init     = { type : 'f', value : env.I_init      } ;
        this.stimRect   = { type : 'v4', value : env.stimRect   } ;
        this.cellType   = { type : 'i', value : env.cellType    } ;
        this.C_m        = { type : 'f', value : env.C_m         } ;
        this.capacitance= { type : 'f', value : env.capacitance } ;
        this.diffCoef   = { type : 'f', value : env.diffCoef    } ;
        this.dt         = { type : 'f', value : env.dt          } ;
        this.ds_x       = { type : 'f', value : env.ds_x        } ;
        this.ds_y       = { type : 'f', value : env.ds_y        } ;
        this.C_Na       = { type : 'f', value : env.C_Na        } ;
        this.C_NaCa     = { type : 'f', value : env.C_NaCa      } ;
        this.C_to       = { type : 'f', value : env.C_to        } ;
        this.C_CaL      = { type : 'f', value : env.C_CaL       } ;
        this.C_Kr       = { type : 'f', value : env.C_Kr        } ;
        this.C_Ks       = { type : 'f', value : env.C_Ks        } ;
        this.C_K1       = { type : 'f', value : env.C_K1        } ;
        this.C_NaK      = { type : 'f', value : env.C_NaK       } ;
        this.C_bNa      = { type : 'f', value : env.C_bNa       } ;
        this.C_pK       = { type : 'f', value : env.C_pK        } ;
        this.C_bCa      = { type : 'f', value : env.C_bCa       } ;
        this.C_pCa      = { type : 'f', value : env.C_pCa       } ;
        this.C_leak     = { type : 'f', value : env.C_leak      } ;
        this.C_up       = { type : 'f', value : env.C_up        } ;
        this.C_rel      = { type : 'f', value : env.C_rel       } ;
        this.C_xfer     = { type : 'f', value : env.C_xfer      } ;

    } ;

    env.comp1 = new ComputeGL.Solver( {
        fragmentShader  : compShader.value,
        vertexShader    : vertShader.value,
        uniforms        : new env.compUniforms(
            env.fvrnk, env.fcssr, 
            env.fmhjx, env.fdfff, env.frsxr  ) ,
        renderTargets   : new env.pTargets( 
            env.svrnk, env.scssr, 
            env.smhjx, env.sdfff, env.srsxr 
        ) ,
    } ) ;

    
    
    env.comp2 = new ComputeGL.Solver( {
        fragmentShader  : compShader.value,
        vertexShader    : vertShader.value,
        uniforms        : new env.compUniforms(
            env.svrnk, env.scssr, 
            env.smhjx, env.sdfff, env.srsxr  
        ) ,
        renderTargets   : new env.pTargets( 
            env.fvrnk, env.fcssr, 
            env.fmhjx, env.fdfff, env.frsxr 
        ) ,
    } ) ;
    env.getCurrents = new ComputeGL.Solver( {
        fragmentShader  : getCurrentsShader.value,
        vertexShader    : vertShader.value,
        uniforms        : new env.compUniforms(
            env.svrnk, env.scssr, 
            env.smhjx, env.sdfff, env.srsxr  
        ) ,
        renderTargets   : new env.pTargets2( 
            env.current0, env.current1, 
            env.current2,env.current3, env.current4
        ) ,
    } ) ;
/*------------------------------------------------------------------------
 * click solver
 *------------------------------------------------------------------------
 */
    env.click = new ComputeGL.Solver( {
        vertexShader    : vertShader.value ,
        fragmentShader  : clickShader.value ,
        uniforms        : {
            map         : { type: 't',  value : env.fvrnk           } ,
            clickValue   : { type: 'v4', value : [0,0,0,0 ]         } ,
            clickPosition: { type: 'v2', value : env.clickPosition  } ,
            clickRadius  : { type: 'f',  value : env.clickRadius    } ,
        } ,
        renderTargets   : {
            FragColor   : { location : 0,   target : env.svrnk      } ,
        } ,
        clear           : true ,
    } ) ;
    env.clickCopy = new ComputeGL.Copy(env.svrnk, env.fvrnk ) ;

/*------------------------------------------------------------------------
 * break
 *------------------------------------------------------------------------
 */
    env.breakVlt = new ComputeGL.Solver({
        vertexShader    : vertShader.value ,
        fragmentShader  : bvltShader.value ,
        uniforms: {
            map     : { type : 't', value : env.fvrnk   } ,
            ry      : { type : 'f', value : env.ry      } ,
        } ,
        targets : {
            FragColor : { location : 0 , target : env.svrnk } ,
        } ,
    } ) ;
    env.breakCopy = new ComputeGL.Copy( env.svrnk, env.fvrnk  ) ;

    env.breakVltNow = function(){
        env.breakVlt.render() ;
        env.breakCopy.render() ;
        env.notBreaked = false ;
        refreshDisplay() ;
    }

/*------------------------------------------------------------------------
 * Signal Plot
 *------------------------------------------------------------------------
 */
    env.plot = new ComputeGL.SignalPlot( {
            noPltPoints : 1024,
            grid        : 'on' ,
            nx          : 5 ,
            ny          : 6 ,
            xticks : { mode : 'auto', unit : 'ms', font:'11pt Times'} ,
            yticks : { mode : 'auto', unit : 'mv' } ,
            canvas      : canvas_2,
    });

    env.plot.addMessage(    'Membrane Potential at the Probe',
                        0.5,0.05,
                    {   font : "11pt Arial" ,
                        align: "center"                          } ) ;

    env.vsgn = env.plot.addSignal( env.fvrnk, {
            channel : 'r',
            minValue : -100 ,
            maxValue : 50 ,
            restValue: -83,
            color : [0.5,0,0],
            visible: true,
            linewidth : 2,
            timeWindow: env.timeWindow,
            probePosition : [0.5,0.5] , } ) ;

/*------------------------------------------------------------------------
 * disp
 *------------------------------------------------------------------------
 */
    env.disp= new ComputeGL.Plot2D({
        target : env.svrnk ,
        prevTarget : env.fvrnk ,
        colormap : env.colormap,
        canvas : canvas_1 ,
        minValue: -90 ,
        maxValue: 10 ,
        tipt : false ,
        tiptThreshold : env.tiptThreshold ,
        probeVisible : false ,
        colorbar : true ,
        unit : 'mv',
    } );
//    env.disp.showColorbar() ;
//    env.disp.addMessage(  'TNNP Model',
//                        0.05,   0.05, /* Coordinate of the
//                                         message ( x,y in [0-1] )   */
//                        {   font: "Bold 14pt Arial",
//                            style:"#000000",
//                            align : "start"             }   ) ;
//    env.disp.addMessage(  'Simulation by Abouzar Kaboudian @ CHAOS Lab',
//                        0.05,   0.1,
//                        {   font: "italic 10pt Arial",
//                            style: "#000000",
//                            align : "start"             }  ) ;
//
/*------------------------------------------------------------------------
 * initialize
 *------------------------------------------------------------------------
 */
    env.initialize = function(){
        env.time = 0 ;
        env.paceTime = 0 ;
        env.breaked = false ;
        env.finit.render() ;
        env.sinit.render() ;
        env.plot.init(0) ;
        env.disp.initialize() ;
        env.notBreaked = true ;
        refreshDisplay() ;
    }

/*-------------------------------------------------------------------------
 * Render the programs
 *-------------------------------------------------------------------------
 */
   env.initialize() ;

/*------------------------------------------------------------------------
 * createGui
 *------------------------------------------------------------------------
 */
   createGui() ;

/*------------------------------------------------------------------------
 * clicker
 *------------------------------------------------------------------------
 */
    canvas_1.addEventListener("click",      onClick,        false   ) ;
    canvas_1.addEventListener('mousemove',
            function(e){
                if ( e.buttons >=1 ){
                    onClick(e) ;
                }
            } , false ) ;

/*------------------------------------------------------------------------
 * rendering the program ;
 *------------------------------------------------------------------------
 */
    // Create probes for reading texture values (all 4 channels)
    env.voltageProbe = new ComputeGL.Probe(env.fvrnk, {
        channel: 'r',
        probePosition: [0.5, 0.5]
    });
    env.current0Probe = new ComputeGL.Probe(env.current0, {
        channel: 'r',
        probePosition: [0.5, 0.5]
    });
    
    env.current1Probe = new ComputeGL.Probe(env.current1, {
        channel: 'r', 
        probePosition: [0.5, 0.5]
    });
    
    env.current2Probe = new ComputeGL.Probe(env.current2, {
        channel: 'r', 
        probePosition: [0.5, 0.5]
    });
    env.I_init = 0. ;
/*------------------------------------------------------------------------
 * Spiral protocol, driven by spiral_common.py / spiral_features.py
 *  load_state: { action : 'load_state', textures : {u_vrnk, u_cssr, u_mhjx,
 *             u_dfff, u_rsxr} } sets the whole 2D tissue to one single-cell state
 *             (e.g. the 1000 s steady state of the authors' MATLAB code) and
 *             stores it as P0 instead of prepacing (use ?prepace=0) ('ready')
 *  prepace  : whole 2D tissue paced at 1 Hz for prepace_time with the (drug-
 *             adjusted) unperturbed model, as in the 0D identifiability
 *             runs; the state is stored as P0                    ('ready')
 *  get_state: { action : 'get_state' } restore P0 and read the state of the
 *             centre cell into window.simState, in the layout of load_state
 *             (used after prepacing a small uniform 2D tissue)          ('state')
 * Commands (window.simCommand):
 *  { action : 'prepare', label, multipliers : [12], beats : 20 }
 *             restore P0, scale the currents (perturbed_currents_name order)
 *             by drug factor * multiplier, pace `beats` beats at 1 Hz (as the
 *             0D perturbation runs) and store the state as P1  ('prepared')
 *  { action : 'attempt', s2_time : <ms after S1 or null> }
 *             restore P1; S1 = plane wave from the strip x < s1_width at
 *             t = 0; S2 = lower-left quadrant at s2_time or, if null, when
 *             s2_probe has been excited by S1 and recovered below
 *             s2_threshold; at S2 + check_time post two snapshots 10 ms apart
 *             (check_<n>.u8) and whether the S2 wave reached up_probe
 *             (check_<n>.json)                                ('check <n>')
 *  { action : 'continue' }
 *             keep the current attempt, run until spiral_time after S1 and
 *             post V along one row and one column every record_interval and
 *             256x256 snapshots every snapshot_interval
 *             (uint8, V = -90 + 140*q/255 mV), the spiral tips every
 *             tip_interval (tips.f32, rows of t, threshold index, number of
 *             tip cells, x, y in grid cells; tipFindShader, the test of the
 *             WebGL tip trajectory on the full grid with V one time step
 *             apart, summed over 16x16 blocks) and meta.json ('done <label>')
 * Time is counted in integer steps of 2*dt (comp1 + comp2).
 * URL options: ?prepace=<ms> ?spiral=<ms> ?dt=<ms> ?save=post
 *------------------------------------------------------------------------
 */
    var url_params      = simParams() ;
    // ?view=<name>[&label=<run>][&tip=<mV>][&spf=<steps>]: interactive viewer, no recording and no uploads;
    // view/<name>.json holds the steady state, the drug factors and, per run, the multipliers and S2 times;
    // the WebGL tip trajectory is shown and cleared 2 s after S1
    var view_mode       = url_params.has('view') ;
    var prepace_time    = url_params.has('prepace') ?
                            parseFloat( url_params.get('prepace') ) : ( view_mode ? 0 : 1000000 ) ; // ms
    var spiral_time     = url_params.has('spiral') ?
                            parseFloat( url_params.get('spiral') ) : ( view_mode ? 1.e7 : 8000 ) ; // ms after S1
    var pacePeriod      = url_params.has('bcl') ? parseFloat( url_params.get('bcl') ) : 1000 ;    // ms (?bcl=)
    var stim_duration   = 1 ;       // ms
    var pace_intensity  = 40 ;
    var s1_width        = 0.03 ;    // fraction of the domain
    // S1/S2 pulse widths: ?s1dur= / ?s2dur= (ms); the runs with the 2D vectors use 1 ms like every other stimulus,
    // the default 2 ms keeps the earlier runs (0D vectors) reproducible
    var s1_duration     = url_params.has('s1dur') ? parseFloat( url_params.get('s1dur') ) : 2 ;   // ms
    var s2_rect         = [0., 0., 0.5, 0.5] ;
    var s2_duration     = url_params.has('s2dur') ? parseFloat( url_params.get('s2dur') ) : 2 ;   // ms
    var s2_probe_pos    = [0.45, 0.25] ;   // first guess: S2 when this point has recovered
    var s2_threshold    = -70 ;     // mV
    var s2_max_wait     = 1500 ;    // ms, the first guess gives up after this
    var up_probe_pos    = [0.25, 0.75] ;   // gets a new upstroke only if the S2 wave propagates
    var up_window       = 300 ;     // ms after S2
    var check_time      = 1000 ;    // ms after S2
    var record_interval = 0.2 ;     // ms
    var snapshot_interval = 10 ;    // ms
    var snapshot_size   = url_params.has('snap') ? parseInt( url_params.get('snap') ) : 256 ;
    var snapshots_per_post = 100 ;
    var row_pos         = 0.85 ;    // recorded row  (y) and column (x)
    var col_pos         = 0.85 ;
    var tip_interval    = 0.4 ;     // ms
    var tip_thresholds  = [ env.tiptThreshold, -40. ] ;    // mV, Uth1 = the WebGL default
    var tip_block       = 16 ;      // = BLOCK of tipFindShader

    var time_step       = 2.0*env.dt ;
    var ms              = function( t ){ return Math.round( t / time_step ) ; } ;
    var period_steps    = ms( pacePeriod ) ;
    var stim_steps      = ms( stim_duration ) ;
    var prepace_steps   = ms( prepace_time ) ;
    var s1_steps        = ms( s1_duration ) ;
    var s2_steps        = ms( s2_duration ) ;
    var spiral_steps    = ms( spiral_time ) ;
    var check_steps     = ms( check_time ) ;
    var record_every    = Math.max( 1, ms( record_interval ) ) ;
    var snapshot_every  = Math.max( 1, ms( snapshot_interval ) ) ;
    var tip_every       = Math.max( 1, ms( tip_interval ) ) ;
    var probe_every     = Math.max( 1, ms( 1.0 ) ) ;
    // keep the GPU work per frame at the 512x512 level (long frames can trigger a GPU reset)
    // (and at most 20000 steps per frame on tiny grids, e.g. 16x16 for prepacing a uniform 2D tissue)
    var fast_steps_per_frame = Math.max( 50, Math.min( 20000, Math.round( 1000*(512*512)/(env.width*env.height) ) ) ) ;
    var view_steps_per_frame = url_params.has('spf') ? parseInt( url_params.get('spf') ) : 100 ;   // viewer, spiral phase

    var phase           = 'prepace' ;
    var step            = 0 ;
    var pacing_steps    = 0 ;       // length of the 'pacing' phase of 'prepare'
    var label           = '' ;
    var attempt         = 0 ;
    var s2_fixed        = null ;
    var s2_start        = -1 ;
    var probe_state, t_exc, t_rec, propagated, t_up, v_up_prev, check_prev ;
    window.simStatus    = 'prepace' ;
    window.simCommand   = null ;
    window.simError     = null ;
    ComputeGL.gl.canvas.addEventListener( 'webglcontextlost', function(){
        window.simError = 'webgl context lost' ;
    }, false ) ;
    window.simAttempts  = [] ;
    window.simConfig    = { prepace_time : prepace_time, spiral_time : spiral_time, pace_period : pacePeriod,
                            s1_width : s1_width, s1_duration : s1_duration,
                            s2_rect : s2_rect, s2_duration : s2_duration,
                            s2_probe : s2_probe_pos, s2_threshold : s2_threshold,
                            up_probe : up_probe_pos, check_time : check_time,
                            record_interval : record_interval, snapshot_interval : snapshot_interval,
                            snapshot_size : snapshot_size, row : row_pos, col : col_pos,
                            tip_interval : tip_every*time_step, tip_thresholds : tip_thresholds,
                            tip_block : tip_block,
                            dt : env.dt, time_step : time_step, ds_x : env.ds_x, ds_y : env.ds_y,
                            width : env.width, height : env.height } ;
    console.log('spiral protocol: prepace = ' + prepace_time + ' ms, spiral = ' + spiral_time + ' ms') ;

    var s2_probe = new ComputeGL.Probe( env.fvrnk, { channel : 'r', probePosition : s2_probe_pos } ) ;
    var up_probe = new ComputeGL.Probe( env.fvrnk, { channel : 'r', probePosition : up_probe_pos } ) ;

    // stored states: P0 = prepaced, P1 = after the perturbed 1 Hz beats
    function makeStore(){
        var t = [ new ComputeGL.FloatRenderTarget( env.width, env.height ),
                  new ComputeGL.FloatRenderTarget( env.width, env.height ),
                  new ComputeGL.FloatRenderTarget( env.width, env.height ),
                  new ComputeGL.FloatRenderTarget( env.width, env.height ),
                  new ComputeGL.FloatRenderTarget( env.width, env.height ) ] ;
        var f = [ env.fvrnk, env.fcssr, env.fmhjx, env.fdfff, env.frsxr ] ;
        var s = [ env.svrnk, env.scssr, env.smhjx, env.sdfff, env.srsxr ] ;
        return {
            save : f.map( (x, i) => new ComputeGL.Copy( x, t[i] ) ),
            load : f.map( (x, i) => new ComputeGL.Copy( t[i], x ) )
                    .concat( s.map( (x, i) => new ComputeGL.Copy( t[i], x ) ) ) } ;
    }
    var P0 = makeStore(), P1 = makeStore() ;
    function save( P ){ P.save.forEach( (c) => c.render() ) ; }
    function load( P ){ P.load.forEach( (c) => c.render() ) ; }

    function setStimulus( on, rect ){
        var I = on ? -pace_intensity : 0. ;
        if ( I !== env.I_init ){
            env.I_init = I ;
            Abubu.setUniformInSolvers('I_init', env.I_init,[env.comp1,env.comp2]) ;
        }
        if ( rect !== env.stimRect ){
            env.stimRect = rect ;
            Abubu.setUniformInSolvers('stimRect', env.stimRect,[env.comp1,env.comp2]) ;
        }
    }

    // full-field readback of the voltage (channel r of fvrnk)
    var gl          = ComputeGL.gl ;
    var field       = new Float32Array( env.width*env.height*4 ) ;
    var row_buf     = new Float32Array( env.width*4 ) ;
    var col_buf     = new Float32Array( env.height*4 ) ;
    function readRect( x, y, w, h, buf ){
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, s2_probe.framebuffer ) ;
        gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0,
                                 gl.TEXTURE_2D, env.fvrnk.texture, 0 ) ;
        gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
        gl.readPixels( x, y, w, h, gl.RGBA, gl.FLOAT, buf ) ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
    }
    function quantize( v ){
        return Math.max( 0, Math.min( 255, Math.round( (v + 90.)/140.*255. ) ) ) ;
    }
    function grabSnapshot(){
        readRect( 0, 0, env.width, env.height, field ) ;
        var snap = new Uint8Array( snapshot_size*snapshot_size ) ;
        var sx = env.width/snapshot_size, sy = env.height/snapshot_size ;
        for (var j=0 ; j<snapshot_size ; j++){
            for (var i=0 ; i<snapshot_size ; i++){
                snap[j*snapshot_size + i] = quantize( field[(Math.floor(j*sy)*env.width + Math.floor(i*sx))*4] ) ;
            }
        }
        return snap ;
    }

    // spiral tips: after comp1 + comp2, svrnk holds V(t - dt) and fvrnk V(t)
    var tip_w = Math.ceil( env.width/tip_block ), tip_h = Math.ceil( env.height/tip_block ) ;
    var tip_targets = [ new ComputeGL.FloatRenderTarget( tip_w, tip_h ),
                        new ComputeGL.FloatRenderTarget( tip_w, tip_h ) ] ;
    var tip_find = new ComputeGL.Solver( {
        fragmentShader  : tipFindShader.value ,
        vertexShader    : vertShader.value ,
        uniforms        : {
            vPrv    : { type : 't', value : env.svrnk           } ,
            vCur    : { type : 't', value : env.fvrnk           } ,
            Uth1    : { type : 'f', value : tip_thresholds[0]   } ,
            Uth2    : { type : 'f', value : tip_thresholds[1]   } ,
        } ,
        renderTargets   : {
            tip1    : { location : 0, target : tip_targets[0]   } ,
            tip2    : { location : 1, target : tip_targets[1]   } ,
        } ,
    } ) ;
    var tip_fbo     = gl.createFramebuffer() ;
    var tip_buf     = new Float32Array( tip_w*tip_h*4 ) ;
    var tips        = [] ;
    var n_tip       = 0 ;
    var tip_t0      = null ;
    function recordTips(){
        if ( tip_t0 === null ) tip_t0 = step*time_step ;
        tip_find.render() ;
        var t = step*time_step ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, tip_fbo ) ;
        for (var k=0 ; k<2 ; k++){
            gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0,
                                     gl.TEXTURE_2D, tip_targets[k].texture, 0 ) ;
            gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
            gl.readPixels( 0, 0, tip_w, tip_h, gl.RGBA, gl.FLOAT, tip_buf ) ;
            for (var b=0 ; b<tip_w*tip_h ; b++){
                var n = tip_buf[4*b] ;
                if ( n > 0. ) tips.push( t, k, n, tip_buf[4*b+1]/n, tip_buf[4*b+2]/n ) ;
            }
        }
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
        n_tip += 1 ;
    }

    // the state of the centre cell in the texture layout of load_state (the 2D tissue is uniform after prepacing)
    function readState(){
        var names = [ 'u_vrnk', 'u_cssr', 'u_mhjx', 'u_dfff', 'u_rsxr' ] ;
        var targets = [ env.fvrnk, env.fcssr, env.fmhjx, env.fdfff, env.frsxr ] ;
        var px = new Float32Array( 4 ), state = {} ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, tip_fbo ) ;
        targets.forEach( (t, k) => {
            gl.framebufferTexture2D( gl.READ_FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t.texture, 0 ) ;
            gl.readBuffer( gl.COLOR_ATTACHMENT0 ) ;
            gl.readPixels( Math.floor( env.width/2 ), Math.floor( env.height/2 ), 1, 1, gl.RGBA, gl.FLOAT, px ) ;
            state[ names[k] ] = Array.from( px ) ;
        } ) ;
        gl.bindFramebuffer( gl.READ_FRAMEBUFFER, null ) ;
        return state ;
    }

    var n_rec       = view_mode ? 1 : Math.floor( spiral_steps / record_every ) + 1 ;
    var row_trace   = new Uint8Array( n_rec*env.width ) ;
    var col_trace   = new Uint8Array( n_rec*env.height ) ;
    var i_rec       = 0 ;
    var record_t0   = null ;
    var snapshots   = [] ;
    var snapshot_t0 = null ;
    var pending     = 0 ;

    function postBinary( name, data ){
        pending += 1 ;
        sendWithRetry( name, data, 0 ) ;
    }
    function sendWithRetry( name, data, tries ){
        fetch( '/save/' + encodeURIComponent(name), { method : 'POST', body : data } )
            .then( (resp) => {
                if ( !resp.ok ) throw new Error( 'HTTP ' + resp.status ) ;
                pending -= 1 ;
            } )
            .catch( (e) => {
                if ( tries < 5 ){
                    setTimeout( () => sendWithRetry( name, data, tries + 1 ), 500 ) ;
                }else{
                    pending -= 1 ;
                    window.simError = 'upload failed: ' + name ;
                }
            } ) ;
    }
    function whenPosted( status ){
        var wait = function(){
            if ( pending > 0 ){ setTimeout( wait, 50 ) ; return ; }
            window.simStatus = status ;
        } ;
        wait() ;
    }
    function recordLines(){
        if ( record_t0 === null ) record_t0 = step*time_step ;
        var yr = Math.floor( row_pos*env.height ), xc = Math.floor( col_pos*env.width ) ;
        readRect( 0, yr, env.width, 1, row_buf ) ;
        readRect( xc, 0, 1, env.height, col_buf ) ;
        for (var i=0 ; i<env.width ; i++)  row_trace[i_rec*env.width  + i] = quantize( row_buf[4*i] ) ;
        for (var j=0 ; j<env.height ; j++) col_trace[i_rec*env.height + j] = quantize( col_buf[4*j] ) ;
        i_rec += 1 ;
    }

    // drug factors of the conductances, perturbation multipliers on top of them
    var drug_factor = {} ;
    var current_names = ['C_Na','C_to','C_CaL','C_Ks','C_pK','C_NaK','C_Kr','C_NaCa','C_K1','C_bCa','C_pCa','C_bNa'] ;
    var D_base = env.diffCoef ;
    // 12 multipliers: the conductances; a 13th scales the diffusion coefficient (vectors of the tissue SVD)
    function setPerturbation( multipliers ){
        current_names.forEach( (name, k) => {
            env[name] = drug_factor[name]*multipliers[k] ;
            Abubu.setUniformInSolvers( name, env[name], [env.comp1,env.comp2,env.getCurrents] ) ;
        } ) ;
        env.diffCoef = D_base*( multipliers.length > 12 ? multipliers[12] : 1.0 ) ;
        Abubu.setUniformInSolvers( 'diffCoef', env.diffCoef, [env.comp1,env.comp2,env.getCurrents] ) ;
    }

    function startPrepare( cmd ){
        label = cmd.label ;
        setPerturbation( cmd.multipliers ) ;
        load( P0 ) ;
        step = 0 ;
        pacing_steps = cmd.beats*period_steps ;
        window.simAttempts = [] ;
        window.simLabel = label ;
        phase = 'pacing' ;
        window.simStatus = 'pacing ' + label ;
    }
    function startAttempt( s2_time ){
        attempt    += 1 ;
        load( P1 ) ;
        step        = 0 ;
        s2_fixed    = ( s2_time === null || s2_time === undefined ) ? null : s2_time ;
        s2_start    = -1 ;
        probe_state = 'wait_excitation' ;
        t_exc = t_rec = t_up = null ;
        propagated  = false ;
        v_up_prev   = null ;
        check_prev  = null ;
        i_rec       = 0 ;
        record_t0   = null ;
        snapshots   = [] ;
        snapshot_t0 = null ;
        tips        = [] ;
        n_tip       = 0 ;
        tip_t0      = null ;
        phase       = 'attempt' ;
        window.simStatus = 'attempt ' + attempt ;
    }
    function postCheck( check_cur ){
        var size = snapshot_size*snapshot_size ;
        var both = new Uint8Array( 2*size ) ;
        if ( check_prev ) both.set( check_prev, 0 ) ;
        both.set( check_cur, size ) ;
        var info = { attempt : attempt, label : label,
                     s2_time : s2_start >= 0 ? s2_start*time_step : null,
                     s2_rule : s2_fixed === null ? 'first guess' : 'fixed',
                     t_probe_excited : t_exc, t_probe_recovered : t_rec,
                     propagated : propagated, t_up : t_up, t_check : step*time_step } ;
        window.simAttempts.push( info ) ;
        if ( !view_mode ){
            postBinary( 'check_' + attempt + '.u8', both ) ;
            postBinary( 'check_' + attempt + '.json', JSON.stringify( info ) ) ;
        }
        whenPosted( 'check ' + attempt ) ;
    }
    function finish(){
        for (var k=0 ; k*snapshots_per_post < snapshots.length ; k++){
            var part = snapshots.slice( k*snapshots_per_post, (k+1)*snapshots_per_post ) ;
            var buf = new Uint8Array( part.length*snapshot_size*snapshot_size ) ;
            part.forEach( (s, i) => buf.set( s, i*snapshot_size*snapshot_size ) ) ;
            postBinary( 'snapshots_' + String(k).padStart(4, '0') + '.u8', buf ) ;
        }
        postBinary( 'row_trace.u8', row_trace.slice( 0, i_rec*env.width ) ) ;
        postBinary( 'col_trace.u8', col_trace.slice( 0, i_rec*env.height ) ) ;
        postBinary( 'tips.f32', new Float32Array( tips ) ) ;
        var last = window.simAttempts[ window.simAttempts.length - 1 ] ;
        postBinary( 'meta.json', JSON.stringify( {
            config : window.simConfig, label : label, drug : drugData['drug_name'],
            multipliers : current_names.map( (name) => env[name]/drug_factor[name] ).concat( [ env.diffCoef/D_base ] ),
            events : [ { event : 'S2 start', t : last.s2_time } ],
            attempts : window.simAttempts,
            n_records : i_rec, record_t0 : record_t0,
            n_snapshots : snapshots.length, snapshot_t0 : snapshot_t0,
            n_snapshot_files : Math.ceil( snapshots.length/snapshots_per_post ),
            n_tip_samples : n_tip, tip_t0 : tip_t0, tip_dt : tip_every*time_step } ) ) ;
        snapshots = [] ;
        tips = [] ;
        phase = 'await' ;
        whenPosted( 'done ' + label ) ;
    }

    // update condunctivities for drugs
    env.IC50_Na = drugData['INa']['IC50'];
    env.IC50_Kr = drugData['IKr']['IC50'];
    env.IC50_CaL = drugData['ICaL']['IC50'];
    env.IC50_Ks = drugData['IKs']['IC50'];
    env.IC50_to = drugData['Ito']['IC50'];
    env.IC50_K1 = drugData['IK1']['IC50'];

    env.h_Na = drugData['INa']['h'];
    env.h_Kr = drugData['IKr']['h'];
    env.h_CaL = drugData['ICaL']['h'];
    env.h_Ks = drugData['IKs']['h'];
    env.h_to = drugData['Ito']['h'];
    env.h_K1 = drugData['IK1']['h'];

    env.EFTPC = drugData['EFTPCmax'] ;
    env.EFTPC_multiplier = 1.0;

    env.C_Na = updateConductivity( env.C_Na, env.EFTPC, env.EFTPC_multiplier, env.IC50_Na, env.h_Na ) ;
    env.C_Kr = updateConductivity( env.C_Kr, env.EFTPC, env.EFTPC_multiplier, env.IC50_Kr, env.h_Kr ) ;
    env.C_CaL = updateConductivity( env.C_CaL, env.EFTPC, env.EFTPC_multiplier, env.IC50_CaL, env.h_CaL ) ;
    env.C_Ks = updateConductivity( env.C_Ks, env.EFTPC, env.EFTPC_multiplier, env.IC50_Ks, env.h_Ks ) ;
    env.C_to = updateConductivity( env.C_to, env.EFTPC, env.EFTPC_multiplier, env.IC50_to, env.h_to ) ;
    env.C_K1 = updateConductivity( env.C_K1, env.EFTPC, env.EFTPC_multiplier, env.IC50_K1, env.h_K1 ) ;
    current_names.forEach( (name) => { drug_factor[name] = env[name] ; } ) ;
    setPerturbation( current_names.map( () => 1.0 ) ) ;     // prepacing is unperturbed

    var whole_tissue = [0., 0., 1., 1.] ;
    var s1_rect     = [0., 0., s1_width, 1.] ;

    env.render = function(){
        if (env.running){
            if ( phase === 'await' && window.simCommand ){
                var cmd = window.simCommand ;
                window.simCommand = null ;
                if ( cmd.action === 'load_state' ){
                    var S = [env.finit, env.sinit] ;
                    Abubu.setUniformInSolvers( 'useUniformState', 1, S ) ;
                    for (var key in cmd.textures) Abubu.setUniformInSolvers( key, cmd.textures[key], S ) ;
                    env.finit.render() ;
                    env.sinit.render() ;
                    Abubu.setUniformInSolvers( 'useUniformState', 0, S ) ;
                    save( P0 ) ;
                    window.simStatus = 'ready loaded' ;
                }else if ( cmd.action === 'get_state' ){
                    load( P0 ) ;
                    window.simState = readState() ;
                    window.simStatus = 'state' ;
                }else if ( cmd.action === 'prepare' ){
                    startPrepare( cmd ) ;
                }else if ( cmd.action === 'attempt' ){
                    startAttempt( cmd.s2_time ) ;
                }else if ( cmd.action === 'continue' ){
                    phase = 'spiral' ;
                    window.simStatus = 'spiral ' + label ;
                }
            }
            // the step count per frame does not change the result; 1000 avoids being
            // limited by requestAnimationFrame (60 frames/s)
            var n_steps = ( phase === 'await' ) ? 0 :
                          ( ( view_mode && phase === 'spiral' ) ? view_steps_per_frame : fast_steps_per_frame ) ;
            for(var i=0 ; i< n_steps ; i++){
                if ( phase === 'prepace' || phase === 'pacing' ){
                    setStimulus( (step % period_steps) < stim_steps, whole_tissue ) ;
                    env.comp1.render() ;
                    env.comp2.render() ;
                    step += 1 ;
                    env.time = step*time_step ;
                    if ( phase === 'prepace' ){
                        if ( step % (50*period_steps) === 0 ){
                            window.simStatus = 'prepace ' + (step*time_step/1000) + ' s' ;
                            console.log(window.simStatus) ;
                        }
                        if ( step >= prepace_steps ){   // end of a cycle
                            save( P0 ) ;
                            phase = 'await' ;
                            window.simStatus = 'ready' ;
                            console.log('prepacing finished') ;
                            break ;
                        }
                    }else if ( step >= pacing_steps ){  // end of the perturbed beats
                        save( P1 ) ;
                        phase = 'await' ;
                        window.simStatus = 'prepared ' + label ;
                        break ;
                    }
                    continue ;
                }

                // attempt / spiral: step 0 is the S1 onset
                if ( step < s1_steps ){
                    setStimulus( true, s1_rect ) ;
                }else if ( s2_start >= 0 && step - s2_start < s2_steps ){
                    setStimulus( true, s2_rect ) ;
                }else{
                    setStimulus( false, whole_tissue ) ;
                }
                env.comp1.render() ;
                env.comp2.render() ;
                step += 1 ;
                env.time = step*time_step ;

                // S2 timing: fixed time, or first guess from the recovery of s2_probe
                if ( s2_start < 0 ){
                    if ( s2_fixed !== null && step >= ms( s2_fixed ) ) s2_start = step ;
                    if ( step % probe_every === 0 ){
                        var v = s2_probe.getPixel()[0] ;
                        if ( probe_state === 'wait_excitation' && v > 0. ){
                            probe_state = 'wait_recovery' ;
                            t_exc = step*time_step ;
                        }else if ( probe_state === 'wait_recovery' && v < s2_threshold ){
                            probe_state = 'recovered' ;
                            t_rec = step*time_step ;
                            if ( s2_fixed === null ) s2_start = step ;
                        }
                    }
                }
                // did the S2 wave propagate out of the S2 region? (a new upstroke at up_probe)
                if ( s2_start >= 0 && !propagated && step - s2_start <= ms( up_window )
                     && step % probe_every === 0 ){
                    var vu = up_probe.getPixel()[0] ;
                    if ( v_up_prev !== null && v_up_prev < -40. && vu >= -40. ){
                        propagated = true ;
                        t_up = step*time_step ;
                    }
                    v_up_prev = vu ;
                }

                if ( phase === 'attempt' ){
                    var check_end = ( s2_start >= 0 ? s2_start : ms( s2_max_wait ) ) + check_steps ;
                    if ( step === check_end - snapshot_every ) check_prev = grabSnapshot() ;
                    if ( step >= check_end ){
                        phase = 'await' ;
                        window.simStatus = 'checking ' + attempt ;
                        postCheck( grabSnapshot() ) ;
                        break ;
                    }
                }else if ( phase === 'spiral' && view_mode ){
                    if ( step === ms( 2000 ) ) env.disp.setTiptVisiblity( true ) ;     // clear the S1S2 transient
                    if ( step % ms( 100 ) === 0 ){
                        window.simStatus = 'spiral ' + label + ' ' + (step*time_step/1000).toFixed(1) + ' s' ;
                    }
                }else if ( phase === 'spiral' ){
                    if ( (step - 1) % record_every === 0 && i_rec < n_rec ) recordLines() ;
                    if ( step % snapshot_every === 0 ){
                        if ( snapshot_t0 === null ) snapshot_t0 = step*time_step ;
                        snapshots.push( grabSnapshot() ) ;
                    }
                    if ( step % tip_every === 0 ) recordTips() ;
                    if ( step % ms( 500 ) === 0 ){
                        window.simStatus = 'spiral ' + label + ' ' + (step*time_step/1000).toFixed(1) + ' s' ;
                    }
                    if ( step >= spiral_steps ){
                        window.simStatus = 'saving ' + label ;
                        finish() ;
                        break ;
                    }
                }
            }

            refreshDisplay();
        }
        requestAnimationFrame(env.render) ;
    }
/*------------------------------------------------------------------------
 * add environment to document
 *------------------------------------------------------------------------
 */
    document.env = env ;
    window.ComputeGL = ComputeGL ;     // for inspection from the runner

/*------------------------------------------------------------------------
 * viewer: drive the protocol from the page (load state, 20 beats, S1S2,
 * spiral) and show the tip trajectory
 *------------------------------------------------------------------------
 */
    if ( view_mode ){
        var label_box = document.getElementById( 'sim-status' ) ;      // the viewer page has a slot for it
        if ( !label_box ){
            label_box = document.createElement( 'div' ) ;
            label_box.style.cssText = 'position:fixed;top:8px;right:12px;font:14px monospace;color:#222;' +
                                      'background:rgba(255,255,255,.85);padding:4px 8px;border-radius:4px;z-index:10' ;
            document.body.appendChild( label_box ) ;
        }
        var gui_slot = document.getElementById( 'gui-slot' ) ;
        if ( gui_slot && gui ){
            gui_slot.appendChild( gui.domElement ) ;
        }
        setInterval( () => { label_box.textContent = window.simStatus ; }, 200 ) ;
        var tip_mV = url_params.has('tip') ? parseFloat( url_params.get('tip') ) : -40. ;
        env.tiptThreshold = tip_mV ;
        env.disp.setTiptThreshold( tip_mV ) ;
        env.tiptVisiblity = true ;
        env.disp.setTiptVisiblity( true ) ;
        var refresh_gui = ( g ) => { g.__controllers.forEach( ( c ) => c.updateDisplay() ) ;
                                     Object.values( g.__folders ).forEach( refresh_gui ) ; } ;
        try { refresh_gui( gui ) ; } catch ( e ) { }
        // the viewer runs the protocol by itself: no re-initialising, no stimulus by clicks
        [ 'Save Canvases', 'Break Voltage', 'Simulation' ].forEach( ( name ) => {
            try { gui.removeFolder( gui.__folders[ name ] ) ; } catch ( e ) { }
        } ) ;
        env.clicker = 'Signal Loc. Picker' ;
        var issue = ( cmd ) => { window.simCommand = cmd ; window.simStatus = 'queued' ; } ;
        var until = ( prefix ) => new Promise( ( done ) => {
            var poll = () => { if ( window.simStatus.startsWith( prefix ) ) done() ; else setTimeout( poll, 100 ) ; } ;
            poll() ;
        } ) ;
        fetch( 'view/' + url_params.get('view') + '.json' ).then( ( r ) => r.json() ).then( async ( v ) => {
            var run_label = url_params.get('label') || 'baseline' ;
            var run = v.runs[ run_label ] ;
            var s2 = run.s2[ String( env.ds_x ) ] ;
            env.running = true ;
            await until( 'ready' ) ;
            current_names.forEach( ( name ) => { drug_factor[ name ] = v.drug_factors[ name ] ; } ) ;
            issue( { action : 'load_state', textures : v.textures } ) ;
            await until( 'ready loaded' ) ;
            var beats = url_params.has('beats') ? parseInt( url_params.get('beats') ) : 20 ;
            issue( { action : 'prepare', label : v.name + ' ' + run_label, multipliers : run.multipliers, beats : beats } ) ;
            await until( 'prepared' ) ;
            issue( { action : 'attempt', s2_time : s2 } ) ;
            await until( 'check' ) ;
            issue( { action : 'continue' } ) ;
        } ).catch( ( e ) => { window.simStatus = 'viewer error: ' + e ; } ) ;
    }

/*------------------------------------------------------------------------
 * render the webgl program
 *------------------------------------------------------------------------
 */
    env.render();

}/*  End of loadWebGL  */

/*========================================================================
 * refreshDisplay
 *========================================================================
 */
function refreshDisplay(){
    env.disp.render() ;
    env.plot.render() ;
}

function updateConductivity(C,EFTPC,EFTPC_multiplier,IC50,h){
    if (IC50 == 0){
        var new_C = C;
    }
    else{
        var new_C = C * (1 / (1 + (EFTPC * EFTPC_multiplier / IC50)**h) )
    }
    return new_C ;
}
/*========================================================================
 * onClick
 *========================================================================
 */
function onClick(e){
    env.clickPosition[0] =
        (e.clientX-canvas_1.offsetLeft) / env.dispWidth ;
    env.clickPosition[1] =  1.0-
        (e.clientY-canvas_1.offsetTop) / env.dispWidth ;

    env.click.setUniform('clickPosition',env.clickPosition) ;

    if (    env.clickPosition[0]   >   1.0 ||
            env.clickPosition[0]   <   0.0 ||
            env.clickPosition[1]   >   1.0 ||
            env.clickPosition[1]   <   0.0 ){
        return ;
    }
    clickRender() ;
    return ;
}

/*========================================================================
 * Render and display click event
 *========================================================================
 */
function clickRender(){
    switch( env['clicker']){
    case 'Conduction Block':
        env.click.setUniform('clickValue', env.conductionValue) ;
        clickSolve() ;
        requestAnimationFrame(clickSolve) ;
        break ;
    case 'Pace Region':
        env.click.setUniform('clickValue',env.paceValue) ;
        clickSolve() ;
        requestAnimationFrame(clickSolve) ;
        break ;
   case 'Signal Loc. Picker':
        env.plot.setProbePosition( env.clickPosition ) ;
        env.disp.setProbePosition( env.clickPosition ) ;
        env.plot.init() ;
        refreshDisplay() ;
        break ;
    case 'Autopace Loc. Picker':
        ///pacePos = new THREE.Vector2(clickPos.x, env.clickPosition[1]) ;
        paceTime = 0 ;
    }
    return ;
}
/*========================================================================
 * solve click event
 *========================================================================
 */
function clickSolve(){
    env.click.render() ;
    env.clickCopy.render() ;
    refreshDisplay() ;
}

/*@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 * End of require()
 *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 */
loadWebGL() ;
} ) ;
