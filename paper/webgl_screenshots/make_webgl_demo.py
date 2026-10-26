"""Demo copies of the WebGL apps that draw V on screen, for screenshots of the paper's geometry figure.

    python make_webgl_demo.py <TNNP/WebGL> <demo dir>

For the apps before their built-in ?view (commit 618e541 and earlier). The 1D tissue and the paced 2D tissue get the
ComputeGL display of the spiral app (Plot2D of V, colormap
rainbowHotSpring) and an optional SignalPlot at a probe; ?view turns it on, ?stop=<ms> stops the simulation.
The spiral app is copied unchanged and gets a view file with the paper's protocol (WebGL 1000 s steady state,
1 ms S1/S2, S2 = 408.84 ms). The originals are not touched.
"""
import json
import os
import shutil
import sys

SRC, DST = sys.argv[1], sys.argv[2]
sys.path.insert(0, SRC)
import webgl_common as r  # noqa: E402

os.makedirs(DST, exist_ok=True)
for app in ('1D-TNNP-tissue', '2D-TNNP-tissue', '2D-TNNP-spiral'):
    if os.path.exists(os.path.join(DST, app)):
        shutil.rmtree(os.path.join(DST, app))
    shutil.copytree(os.path.join(SRC, app), os.path.join(DST, app))
    # no drug in every demo
    import pickle
    dd = pickle.load(open(os.path.join(SRC, 'drug_dict.pkl'), 'rb'))
    open(os.path.join(DST, app, 'drug_data.js'), 'w').write('const drugData = ' + json.dumps(r.drug_data(dd, 'none'), indent=4) + ';')

DISPLAY = r'''
/* demo display (screenshots for the paper): ?view draws V with the ComputeGL display of the spiral app */
var view = url.has('view') ;
var stop_ms = num('stop', -1) ;
var disp = null, plot = null ;
if ( view ){
    document.body.style.margin = '0' ;
    var c1 = document.createElement('canvas') ;
    c1.id = 'canvas_1' ; c1.width = Math.round( num('cw', 1024) ) ; c1.height = Math.round( num('ch', 1024) ) ;
    c1.style.display = 'block' ;
    document.body.appendChild( c1 ) ;
    disp = new ComputeGL.Plot2D( { target : f.vrnk, prevTarget : s.vrnk, colormap : url.get('cmap') || 'rainbowHotSpring',
                                   canvas : c1, minValue : -90, maxValue : 10, tipt : false, probeVisible : false,
                                   colorbar : url.has('colorbar'), unit : 'mv' } ) ;
    disp.initialize() ;
    if ( url.has('probe') ){
        var c2 = document.createElement('canvas') ;
        c2.id = 'canvas_2' ; c2.width = 640 ; c2.height = 320 ; c2.style.display = 'block' ;
        document.body.appendChild( c2 ) ;
        plot = new ComputeGL.SignalPlot( { noPltPoints : 2048, grid : 'on', nx : 5, ny : 6,
                    xticks : { mode : 'auto', unit : 'ms', font : '11pt Times' }, yticks : { mode : 'auto', unit : 'mv' },
                    canvas : c2 } ) ;
        plot.addSignal( f.vrnk, { channel : 'r', minValue : -100, maxValue : 50, restValue : -83, color : [0.5, 0, 0],
                                  visible : true, linewidth : 2, timeWindow : num('tw', 600),
                                  probePosition : [ num('px', 0.5), num('py', 0.5) ] } ) ;
        plot.init( 0 ) ;
    }
}
'''


def patch(app):
    p = os.path.join(DST, app, 'app', 'main.js')
    s = open(p, encoding='utf-8').read()
    # the display is created once the textures exist, just before the first frame
    a = "init.forEach( (sv) => sv.render() ) ;"
    assert s.count(a) == 1, app
    s = s.replace(a, DISPLAY + a, 1)
    # stop at stop_ms, feed the signal plot, draw every frame
    a = "            for ( var i = 0 ; i < steps_per_frame ; i++ ){\n"
    assert s.count(a) == 1, app
    s = s.replace(a, a + "                if ( stop_ms > 0 && step*time_step >= stop_ms ){ phase = 'stopped' ; tissue.status = 'stopped' ; break ; }\n"
                         "                if ( plot && step % 5 === 0 ) plot.update( step*time_step ) ;\n", 1)
    a = "    requestAnimationFrame( frame ) ;\n}\n"
    assert s.count(a) == 1, app
    s = s.replace(a, "    if ( disp ) disp.render() ;\n    if ( plot ) plot.render() ;\n" + a, 1)
    open(p, 'w', encoding='utf-8').write(s)


for app in ('1D-TNNP-tissue', '2D-TNNP-tissue'):
    patch(app)

# spiral view file: the paper's protocol without drug
old = json.load(open(os.path.join(SRC, '2D-TNNP-spiral', 'view', 'none.json')))
state = json.load(open(os.path.join(SRC, 'steady_states', 'spiral_none.json')))
view = {'name': 'none', 'drug_factors': {k: 1.0 for k in old['drug_factors']}, 'textures': state['textures'],
        'runs': {'baseline': {'multipliers': [1.0] * 13, 's2': {'24': 408.84}}}}
json.dump(view, open(os.path.join(DST, '2D-TNNP-spiral', 'view', 'none_v2d.json'), 'w'))
print('demo apps in', DST)
