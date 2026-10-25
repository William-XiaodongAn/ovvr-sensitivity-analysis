#version 300 es
/*@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 * tipFindShader : spiral-tip positions for the runner
 *
 * The tip test of ComputeGL's tiptShader (Fenton & Karma 1998): a grid
 * cell (i,j)-(i+1,j+1) holds the tip if the V = Uth isoline and the
 * dV/dt = 0 line both cross it and their (linearised) intersection lies
 * inside it. vPrv and vCur are V one time step apart. Every output pixel
 * covers BLOCK x BLOCK cells of the grid and returns
 *      (number of tip cells, sum of x, sum of y, 0)
 * with x, y in grid cells (cell (i,j) spans [i, i+1] x [j, j+1] between
 * the centres of texels i and i+1), once for Uth1 and once for Uth2.
 *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 */
#include precision.glsl

in vec2 pixPos ;

uniform sampler2D   vPrv ;      /* V at t - dt  */
uniform sampler2D   vCur ;      /* V at t       */
uniform float       Uth1, Uth2 ;

layout (location = 0) out vec4 tip1 ;
layout (location = 1) out vec4 tip2 ;

const int BLOCK = 16 ;

/* (1, x, y) if the tip is inside the cell, else 0; as in tiptShader */
vec3 tipInCell( float v0, float vx, float vy, float vxy,
                float d0, float dx, float dy, float dxy, float Uth ){
    float f0 = v0 - Uth ;
    float fx = vx - Uth ;
    float fy = vy - Uth ;
    float fxy= vxy - Uth ;

    float s = step(0., f0) + step(0., fx) + step(0., fy) + step(0., fxy) ;
    bool bv = (s>.5) && ( s<3.5 ) ;

    s = step(0., d0) + step(0., dx) + step(0., dy) + step(0.,dxy) ;
    bool bdv = (s>.25) && ( s<3.5 ) ;

    if ( !(bv && bdv) ) return vec3(0.) ;

    fx -= f0;  fy -= f0;  dx -= d0;  dy -= d0;
    float det1 = 1./(fx*dy - fy*dx);
    float x = -(f0*dy - d0*fy)*det1; // intersection coordinates
    float y = -(fx*d0 - dx*f0)*det1;
    if  ( (x > 0.) && (x < 1.) && (y > 0.) && (y < 1.) ){
        return vec3(1., x, y) ;
    }
    return vec3(0.) ;
}

void main(){
    ivec2 size = textureSize( vCur, 0 ) ;
    ivec2 base = ivec2( gl_FragCoord.xy )*BLOCK ;
    vec4 acc1 = vec4(0.) ;
    vec4 acc2 = vec4(0.) ;

    for (int b = 0 ; b < BLOCK ; b++){
        for (int a = 0 ; a < BLOCK ; a++){
            ivec2 p = base + ivec2(a, b) ;
            if ( p.x >= size.x - 1 || p.y >= size.y - 1 ) continue ;

            float v0  = texelFetch( vCur, p,              0 ).r ;
            float vx  = texelFetch( vCur, p + ivec2(1,0), 0 ).r ;
            float vy  = texelFetch( vCur, p + ivec2(0,1), 0 ).r ;
            float vxy = texelFetch( vCur, p + ivec2(1,1), 0 ).r ;

            float d0  = v0  - texelFetch( vPrv, p,              0 ).r ;
            float dx  = vx  - texelFetch( vPrv, p + ivec2(1,0), 0 ).r ;
            float dy  = vy  - texelFetch( vPrv, p + ivec2(0,1), 0 ).r ;
            float dxy = vxy - texelFetch( vPrv, p + ivec2(1,1), 0 ).r ;

            vec2 q = vec2(p) ;
            vec3 t = tipInCell( v0, vx, vy, vxy, d0, dx, dy, dxy, Uth1 ) ;
            acc1 += vec4( t.x, t.x*(q.x + t.y), t.x*(q.y + t.z), 0. ) ;
            t = tipInCell( v0, vx, vy, vxy, d0, dx, dy, dxy, Uth2 ) ;
            acc2 += vec4( t.x, t.x*(q.x + t.y), t.x*(q.y + t.z), 0. ) ;
        }
    }
    tip1 = acc1 ;
    tip2 = acc2 ;
}
