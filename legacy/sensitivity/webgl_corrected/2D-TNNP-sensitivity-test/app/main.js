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
            'ComputeGL/ComputeGL'
            ],
function(   require,
            vertShader,
            initShader,
            compShader,
            getCurrentsShader,
            clickShader,
            bvltShader,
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
    this.cellType   = 0 ;

    /* Display Parameters       */
    this.colormap    =   'rainbowHotSpring';
    this.dispWidth   =   512 ;
    this.dispHeight  =   512 ;
    this.frameRate   =   8000;//2400 ;
    this.timeWindow  =   1000 ;
    this.probeVisiblity = false ;

    this.tiptVisiblity= false ;
    this.tiptThreshold=  -80.;
    this.tiptColor    = "#FFFFFF";

    /* Solver Parameters        */
    this.width       =   512 ;
    this.height      =   512 ;
    // ?dt=<ms> overrides the solver step (0.1 ms; the paper's ode15s results need ~0.02 ms)
    this.dt          =   (new URLSearchParams(window.location.search)).has('dt') ?
                         parseFloat((new URLSearchParams(window.location.search)).get('dt')) : 1.e-1 ;
    this.cfl         =   1.0 ;
    this.ds_x        =   12 ;
    this.ds_y        =   12 ;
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
    env.fvrnk.pairable = true; 
    env.current0.pairable = true;
    env.current1.pairable = true;
    env.current2.pairable = true;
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

    env.pTargets2 = function(_vrnk, _cssr, _mhjx){
        this.vrit = { location : 0 , target: _vrnk } ;
        this.cssr = { location : 1 , target: _cssr } ;
        this.mhjx = { location : 2 , target: _mhjx } ;
    } ;    

    env.finit  = new ComputeGL.Solver( {
        fragmentShader  : initShader.value ,
        vertexShader    : vertShader.value ,
        uniforms        : {
            cellType    : { type : 'i', value : env.cellType    } ,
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
            env.current2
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
 * Pacing protocol (Jaeger et al., Chaos 29, 073102 (2019), Sec. II G, and
 * the authors' MATLAB code SVD_tT, compute_solution.m):
 *  1. prepace : the unperturbed drug-adjusted model is paced at 1 Hz for
 *               1000 s; the resulting state is stored as the new initial
 *               conditions (MATLAB: tentusscher_init_states_<drug>)
 *  2. for every run (an unperturbed control, then each singular vector and
 *     epsilon): restore the stored state, apply the perturbation, pace with
 *     1 ms stimuli at t = 0, pacePeriod, ..., initial_wait and record from
 *     record_pre before to record_post after the stimulus at initial_wait
 *     (MATLAB: Tstop = 500, t_stim = 100, i.e. 100 ms + 400 ms)
 * Time is counted in integer steps of 2*dt (comp1 + comp2) to avoid drift.
 * URL option ?prepace=<ms> overrides prepace_time (e.g. for quick tests).
 *------------------------------------------------------------------------
 */
    var url_params      = new URLSearchParams( window.location.search ) ;
    var prepace_time    = url_params.has('prepace') ?
                            parseFloat( url_params.get('prepace') ) : 1000000 ; // ms
    var initial_wait    = 20000 ;   // ms
    var record_pre      = 100 ;     // ms
    var record_post     = 400 ;     // ms
    var record_interval = 0.2 ;     // ms between recorded samples
    var stim_duration   = 1 ;       // ms
    var pace_intensity  = 40 ;
    var time_step       = 2.0*env.dt ;
    var period_steps    = Math.round( pacePeriod    / time_step ) ;
    var stim_steps      = Math.round( stim_duration / time_step ) ;
    var prepace_steps   = Math.round( prepace_time  / time_step ) ;
    var record_start    = Math.round( (initial_wait - record_pre ) / time_step ) ;
    var record_end      = Math.round( (initial_wait + record_post) / time_step ) ;
    var record_every    = Math.max( 1, Math.round( record_interval / time_step ) ) ;
    var fast_steps_per_frame = 1000 ;   // no probing outside the recording window
    var phase           = 'prepace' ;
    var step            = 0 ;
    var current_recorder = '' ;
    window.simStatus    = phase ;
    window.simConfig    = { prepace_time : prepace_time, initial_wait : initial_wait,
                            record_pre : record_pre, record_post : record_post,
                            stim_duration : stim_duration, time_step : time_step,
                            dt : env.dt, record_every : record_every } ;

    // storage for the prepaced state (the new initial conditions)
    env.pvrnk = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.pcssr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.pmhjx = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.pdfff = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.prsxr = new ComputeGL.FloatRenderTarget( env.width, env.height ) ;
    env.storeState = [
        new ComputeGL.Copy( env.fvrnk, env.pvrnk ),
        new ComputeGL.Copy( env.fcssr, env.pcssr ),
        new ComputeGL.Copy( env.fmhjx, env.pmhjx ),
        new ComputeGL.Copy( env.fdfff, env.pdfff ),
        new ComputeGL.Copy( env.frsxr, env.prsxr ) ] ;
    env.restoreState = [
        new ComputeGL.Copy( env.pvrnk, env.fvrnk ),
        new ComputeGL.Copy( env.pcssr, env.fcssr ),
        new ComputeGL.Copy( env.pmhjx, env.fmhjx ),
        new ComputeGL.Copy( env.pdfff, env.fdfff ),
        new ComputeGL.Copy( env.prsxr, env.frsxr ),
        new ComputeGL.Copy( env.pvrnk, env.svrnk ),
        new ComputeGL.Copy( env.pcssr, env.scssr ),
        new ComputeGL.Copy( env.pmhjx, env.smhjx ),
        new ComputeGL.Copy( env.pdfff, env.sdfff ),
        new ComputeGL.Copy( env.prsxr, env.srsxr ) ] ;

    function setStimulus( on ){
        var I = on ? -pace_intensity : 0. ;
        if ( I !== env.I_init ){
            env.I_init = I ;
            Abubu.setUniformInSolvers('I_init', env.I_init,[env.comp1,env.comp2,env.getCurrents]) ;
        }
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
    env.EFTPC_multiplier = 1.0; // modified
    function initialize_scale_factors(){

    env.C_Na = updateConductivity( env.C_Na, env.EFTPC, env.EFTPC_multiplier, env.IC50_Na, env.h_Na ) ;

    env.C_Kr = updateConductivity( env.C_Kr, env.EFTPC, env.EFTPC_multiplier, env.IC50_Kr, env.h_Kr ) ;

    env.C_CaL = updateConductivity( env.C_CaL, env.EFTPC, env.EFTPC_multiplier, env.IC50_CaL, env.h_CaL ) ;

    env.C_Ks = updateConductivity( env.C_Ks, env.EFTPC, env.EFTPC_multiplier, env.IC50_Ks, env.h_Ks ) ;

    env.C_to = updateConductivity( env.C_to, env.EFTPC, env.EFTPC_multiplier, env.IC50_to, env.h_to ) ;

    env.C_K1 = updateConductivity( env.C_K1, env.EFTPC, env.EFTPC_multiplier, env.IC50_K1, env.h_K1 ) ;

    }

    // run list: unperturbed control (checks H = 0), then every vector / epsilon
    var first_key_lst = ["0","1","2","3","4","5","6","7","8","9","10","11"]; // singular vector idx
    var second_key_lst = ["-0.5","0.5"]; // epsilon values
    var runs = [ { name : 'control', vector : perturbed_currents_name.map( () => 1.0 ) } ] ;
    second_key_lst.forEach( (eps) => {
        first_key_lst.forEach( (vec) => {
            runs.push( {
                name    : 'vector' + vec + '_epsilon_' + eps,
                vector  : perturbed_currents[vec][eps] } ) ;
        } ) ;
    } ) ;
    var run = 0 ;

    function assign_perturbed_currents(perturbed_vector){

        perturbed_vector.forEach( (val,idx) => {
        var cur_name =  perturbed_currents_name[idx];

        env[cur_name] = 1.;
        initialize_scale_factors() ;
        env[cur_name] *= val;
        Abubu.setUniformInSolvers(cur_name, env[cur_name],[env.comp1,env.comp2,env.getCurrents]);
        console.log(env[cur_name].toFixed(2), cur_name);
    });
    }

    function startRun( r ){
        assign_perturbed_currents( runs[r].vector ) ;
        env.restoreState.forEach( (c) => c.render() ) ;
        phase = 'protocol' ;
        step  = 0 ;
        current_recorder = '' ;
        window.simStatus = 'run ' + (r+1) + '/' + runs.length + ' ' + runs[r].name ;
        console.log('Next simulation: ' + runs[r].name) ;
    }

    // the prepacing itself is unperturbed
    assign_perturbed_currents( runs[0].vector ) ;
    console.log('pacing period = ' + pacePeriod + ', prepace = ' + prepace_time + ' ms') ;

    env.render = function(){
        if (env.running){
            var recording = ( phase === 'protocol' && step >= record_start - 1 ) ;
            var n_steps = recording ? env.frameRate/120 : fast_steps_per_frame ;
            for(var i=0 ; i< n_steps ; i++){
                if ( phase === 'prepace' && step >= prepace_steps ){
                    env.storeState.forEach( (c) => c.render() ) ;
                    console.log('prepacing finished') ;
                    startRun( run ) ;
                    break ;
                }
                // stimulus during the first stim_duration of every period
                setStimulus( (step % period_steps) < stim_steps ) ;
                env.comp1.render() ;
                env.comp2.render() ;
                step += 1 ;
                env.time = step*time_step ;

                if ( phase === 'prepace' ){
                    if ( step % (50*period_steps) === 0 ){
                        window.simStatus = 'prepace ' + (step*time_step/1000) + ' s' ;
                        console.log(window.simStatus) ;
                    }
                    continue ;
                }

                if ( step >= record_start && (step - record_start) % record_every === 0 ){
                    env.plot.update(env.time) ;
                    var voltage = env.voltageProbe.getPixel()[0]; // Membrane voltage at probe
                    current_recorder += ';' + voltage + '\n';
                }
                if ( step >= record_end ){
                    var name_download = 'voltage_' + runs[run].name + '_pacingPeriod_' + pacePeriod + '_drug_name_' + drug_name + '.csv';
                    saveCsvFile(current_recorder,name_download) ;
                    run += 1 ;
                    if ( run >= runs.length ){
                        env.running = false ;
                        window.simStatus = 'done' ;
                        console.log('All simulations are done!') ;
                        break ;
                    }
                    startRun( run ) ;
                    break ;
                }
            }

            refreshDisplay();
        }
        requestAnimationFrame(env.render) ;
    }
    function saveCsvFile(data_to_download,name_download = '') {
        if (name_download === '') {
            name_download = 'currents_TNNP' + '_APD_step_' + (2 * env.frameRate/120 * env.dt) + '.csv';
        }
        // ?save=post : hand the file to the local runner instead of downloading it
        if ( url_params.get('save') === 'post' ){
            fetch( '/save/' + encodeURIComponent(name_download),
                   { method : 'POST', body : data_to_download } ) ;
            return ;
        }
        const blob = new Blob([data_to_download], { type: 'text/csv;charset=utf-8' });

        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');

        link.href = url;
        link.download = name_download;

        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);

        URL.revokeObjectURL(url); // Cleanup
    }
/*------------------------------------------------------------------------
 * add environment to document
 *------------------------------------------------------------------------
 */
    document.env = env ;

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
        var new_C = 1;
    }
    else{
        var new_C = (1 / (1 + (EFTPC * EFTPC_multiplier / IC50)**h) )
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
