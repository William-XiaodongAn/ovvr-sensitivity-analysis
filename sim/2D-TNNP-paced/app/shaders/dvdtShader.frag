#version 300 es
/*------------------------------------------------------------------------
 * dvdtShader : running maximum of dV/dt of every cell at the solver step.
 * inNew / inOld are the voltage textures after and before the comp2 half
 * step, so (new - old)/dt is the derivative the solver used. reset > 0.5
 * starts a new maximum.
 *------------------------------------------------------------------------
 */
#include precision.glsl

in vec2 pixPos ;

uniform sampler2D   inNew ;
uniform sampler2D   inOld ;
uniform sampler2D   inMax ;
uniform float       dt ;
uniform float       reset ;

layout (location = 0 )  out vec4  outMax ;

void main() {
    float d = ( texture( inNew, pixPos ).r - texture( inOld, pixPos ).r )/dt ;
    float m = texture( inMax, pixPos ).r ;
    outMax = vec4( ( reset > 0.5 ) ? d : max( m, d ), 0., 0., 0. ) ;
}
