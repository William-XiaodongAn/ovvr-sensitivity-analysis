#version 300 es
/*------------------------------------------------------------------------
 * gatherShader : copy the texels of up to 8 probe cells into an 8 x 1
 * target, so a sample of the 2D tissue needs one small readPixels.
 * p0..p7 are texel centres in [0,1]^2; outputs: voltage state and the four
 * current textures of getCurrentsShader.
 *------------------------------------------------------------------------
 */
#include precision.glsl

in vec2 pixPos ;

uniform sampler2D   inV, inC0, inC1, inC2, inC3 ;
uniform vec2        p0, p1, p2, p3, p4, p5, p6, p7 ;

layout (location = 0 )  out vec4  outV ;
layout (location = 1 )  out vec4  outC0 ;
layout (location = 2 )  out vec4  outC1 ;
layout (location = 3 )  out vec4  outC2 ;
layout (location = 4 )  out vec4  outC3 ;

void main() {
    int i = int( floor( pixPos.x*8.0 ) ) ;
    vec2 p = p0 ;
    if ( i == 1 ) p = p1 ;
    if ( i == 2 ) p = p2 ;
    if ( i == 3 ) p = p3 ;
    if ( i == 4 ) p = p4 ;
    if ( i == 5 ) p = p5 ;
    if ( i == 6 ) p = p6 ;
    if ( i == 7 ) p = p7 ;
    outV  = texture( inV,  p ) ;
    outC0 = texture( inC0, p ) ;
    outC1 = texture( inC1, p ) ;
    outC2 = texture( inC2, p ) ;
    outC3 = texture( inC3, p ) ;
}
