#!/usr/bin/env node
// V12 Physics-Accurate 3D White-Box Previs: Soviet Protocol "Orbital Drop" (15.0s, 24fps, 1280x720, ZERO CUTS)
// Solves atmosphere-to-ocean distance with true 4-layer vertical atmospheric depth:
//   Phase 1 (0.0-3.2s): LEO Vacuum (~150km) - Soviet orbital platform, curved Earth + thin blue Rayleigh limb + distant cyclone; pod unlatches & fires retro-burn
//   Phase 2 (3.2-7.4s): Hypersonic Re-entry (120km->25km) - Black->indigo sky, flattening horizon, orange-white bow-shock plasma & sparks; ONLY high cloud tops far below (NO ocean!)
//   Phase 3 (7.4-11.2s): Deep Multi-Layer Storm Cloud Penetration (25km->1.8km) - 3.8s rushing through dense volumetric cloud layers! Plasma cools to red-hot nose + black smoke + vapor cone
//   Phase 4 (11.2-15.0s): Cloud Ceiling Breakout (1.8km->0m) - Dark storm sea revealed far below + colossal fog wall ahead; pod plummets at relentless terminal velocity (NO hovering!) -> 13.4s violent ocean impact plume!
import fs from 'fs';
import path from 'path';
import { spawn, execSync } from 'child_process';

const ROOT = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const OUT_DIR = path.join(ROOT, 'v12_orbital_drop');
fs.mkdirSync(OUT_DIR, { recursive: true });
const HTML_PATH = path.join(OUT_DIR, '_host_v12_orbital_drop.html');

const hostHtml = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;overflow:hidden;background:#020408}
canvas{display:block;width:1280px;height:720px}
</style></head><body><canvas id="c" width="1280" height="720"></canvas><script>
const canvas = document.getElementById('c');
const gl = canvas.getContext('webgl2', { antialias: true, preserveDrawingBuffer: true });
if (!gl) throw new Error('WebGL2 unavailable');

// --- Matrix & Math ---
function ident(){ const m=new Float32Array(16); m[0]=m[5]=m[10]=m[15]=1; return m; }
function mul(a,b){
  const o=new Float32Array(16);
  for(let c=0;c<4;c++) for(let r=0;r<4;r++)
    o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];
  return o;
}
function T(x,y,z){ const m=ident(); m[12]=x; m[13]=y; m[14]=z; return m; }
function S(x,y,z){ const m=ident(); m[0]=x; m[5]=y; m[10]=z; return m; }
function RX(a){ const m=ident(),c=Math.cos(a),s=Math.sin(a); m[5]=c;m[6]=s;m[9]=-s;m[10]=c; return m; }
function RY(a){ const m=ident(),c=Math.cos(a),s=Math.sin(a); m[0]=c;m[2]=-s;m[8]=s;m[10]=c; return m; }
function RZ(a){ const m=ident(),c=Math.cos(a),s=Math.sin(a); m[0]=c;m[1]=s;m[4]=-s;m[5]=c; return m; }
function persp(fovDeg, aspect, near, far){
  const f=1/Math.tan(fovDeg*Math.PI/360), nf=1/(near-far);
  const m=new Float32Array(16);
  m[0]=f/aspect; m[5]=f; m[10]=(far+near)*nf; m[11]=-1; m[14]=2*far*near*nf;
  return m;
}
function lookAt(eye, tgt, up){
  let zx=eye[0]-tgt[0], zy=eye[1]-tgt[1], zz=eye[2]-tgt[2];
  let zl=Math.hypot(zx,zy,zz)||1; zx/=zl; zy/=zl; zz/=zl;
  let xx=up[1]*zz-up[2]*zy, xy=up[2]*zx-up[0]*zz, xz=up[0]*zy-up[1]*zx;
  let xl=Math.hypot(xx,xy,xz)||1; xx/=xl; xy/=xl; xz/=xl;
  let yx=zy*xz-zz*xy, yy=zz*xx-zx*xz, yz=zx*xy-zy*xx;
  const m=ident();
  m[0]=xx;m[4]=xy;m[8]=xz;m[12]=-(xx*eye[0]+xy*eye[1]+xz*eye[2]);
  m[1]=yx;m[5]=yy;m[9]=yz;m[13]=-(yx*eye[0]+yy*eye[1]+yz*eye[2]);
  m[2]=zx;m[6]=zy;m[10]=zz;m[14]=-(zx*eye[0]+zy*eye[1]+zz*eye[2]);
  return m;
}
function clamp(x,a,b){ return Math.max(a, Math.min(b, x)); }
function ss(a,b,x){ const t=clamp((x-a)/(b-a),0,1); return t*t*(3-2*t); }
function lerp(a,b,t){ return a+(b-a)*t; }
function lerp3(a,b,t){ return [lerp(a[0],b[0],t), lerp(a[1],b[1],t), lerp(a[2],b[2],t)]; }
function hash(n){ const x=Math.sin(n*127.1+311.7)*43758.5453; return x-Math.floor(x); }

// --- Shaders ---
function compile(type, src){
  const s=gl.createShader(type); gl.shaderSource(s,src); gl.compileShader(s);
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
  return s;
}
function makeProg(vs, fs){
  const p=gl.createProgram();
  gl.attachShader(p, compile(gl.VERTEX_SHADER, vs));
  gl.attachShader(p, compile(gl.FRAGMENT_SHADER, fs));
  gl.linkProgram(p);
  if(!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  return p;
}

// Solid/clay whitebox shader with directional sun + rim + optional fog
const solidProg = makeProg(
  \`#version 300 es
  layout(location=0) in vec3 aPos;
  layout(location=1) in vec3 aNorm;
  uniform mat4 uVP; uniform mat4 uModel;
  out vec3 vNorm; out vec3 vWorld;
  void main(){
    vec4 wp = uModel * vec4(aPos, 1.0);
    vWorld = wp.xyz;
    vNorm = normalize(mat3(uModel) * aNorm);
    gl_Position = uVP * wp;
  }\`,
  \`#version 300 es
  precision highp float;
  in vec3 vNorm; in vec3 vWorld;
  uniform vec3 uColor; uniform float uEmissive; uniform float uAlpha;
  uniform vec3 uEye; uniform vec3 uFogCol; uniform float uFogDist;
  uniform vec3 uSunDir; uniform float uAmbient;
  out vec4 fragColor;
  void main(){
    vec3 N = normalize(vNorm);
    vec3 L = normalize(uSunDir);
    vec3 V = normalize(uEye - vWorld);
    float diff = max(dot(N, L), 0.0);
    float rim = pow(1.0 - max(dot(N, V), 0.0), 2.5);
    vec3 col = uColor * (uAmbient + diff * (1.0 - uAmbient) + rim * 0.14);
    col = mix(col, uColor, clamp(uEmissive, 0.0, 1.0));
    if (uFogDist > 1.0) {
      float d = length(vWorld - uEye);
      float f = clamp(d / uFogDist, 0.0, 0.92);
      col = mix(col, uFogCol, f);
    }
    fragColor = vec4(col, uAlpha);
  }\`
);

// Planet sphere shader (renders curved Earth + glowing blue atmospheric limb + swirling cyclone!)
const planetProg = makeProg(
  \`#version 300 es
  layout(location=0) in vec3 aPos;
  layout(location=1) in vec3 aNorm;
  uniform mat4 uVP; uniform mat4 uModel;
  out vec3 vLocal; out vec3 vWorld; out vec3 vNorm;
  void main(){
    vLocal = aPos;
    vec4 wp = uModel * vec4(aPos, 1.0);
    vWorld = wp.xyz;
    vNorm = normalize(mat3(uModel) * aNorm);
    gl_Position = uVP * wp;
  }\`,
  \`#version 300 es
  precision highp float;
  in vec3 vLocal; in vec3 vWorld; in vec3 vNorm;
  uniform vec3 uEye; uniform float uTime; uniform float uAlpha;
  out vec4 fragColor;
  float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float noise(vec2 p){
    vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
    return mix(mix(h2(i),h2(i+vec2(1,0)),f.x), mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x), f.y);
  }
  float fbm(vec2 p){
    float v=0.0, a=0.5;
    for(int i=0;i<5;i++){ v+=a*noise(p); p*=2.05; a*=0.5; }
    return v;
  }
  void main(){
    vec3 N = normalize(vNorm);
    vec3 V = normalize(uEye - vWorld);
    vec3 L = normalize(vec3(0.55, 0.72, 0.35));
    float diff = max(dot(N, L), 0.12);
    float ndv = max(dot(N, V), 0.0);

    // Polar coords near north pole of planet (y ~ +0.5) where cyclone sits directly below drop zone!
    vec2 p = vLocal.xz * 7.5;
    float r = length(p);
    float ang = atan(p.y, p.x);
    // Swirling Pacific Super-Cyclone centered near (0,0)
    float swirl = ang + 3.4 / (r + 0.35) - uTime * 0.04;
    vec2 sp = vec2(cos(swirl), sin(swirl)) * r;
    float bands = fbm(sp * 3.2 + vec2(r * 2.5, 0.0));
    float eyeMask = smoothstep(0.08, 0.24, r);
    float cycEnv = exp(-r * 0.85);
    float cloud = clamp(bands * 1.15 * eyeMask * (0.45 + 0.85 * cycEnv) + fbm(p * 4.5) * 0.32, 0.0, 1.0);

    vec3 ocean = vec3(0.04, 0.11, 0.22);
    vec3 cloudCol = vec3(0.80, 0.85, 0.90);
    vec3 surf = mix(ocean, cloudCol, smoothstep(0.32, 0.76, cloud)) * diff;

    // Soft realistic Rayleigh blue atmospheric limb (never neon cyan)
    float limb = pow(1.0 - ndv, 4.2);
    vec3 atmo = vec3(0.24, 0.48, 0.85) * limb * 0.95;
    vec3 col = surf + atmo;
    fragColor = vec4(col, uAlpha);
  }\`
);

// Animated storm ocean shader (only rendered AFTER cloud breakout!)
const oceanProg = makeProg(
  \`#version 300 es
  layout(location=0) in vec3 aPos;
  uniform mat4 uVP; uniform float uTime; uniform vec3 uCenter;
  out vec3 vWorld; out float vWave; out vec3 vNorm;
  void main(){
    vec3 wp = aPos + uCenter;
    float w1 = sin(wp.x*0.025 + uTime*1.8) * cos(wp.z*0.022 + uTime*1.3) * 2.8;
    float w2 = sin(wp.x*0.070 - wp.z*0.055 + uTime*2.8) * 1.2;
    float w3 = cos(wp.x*0.14 + wp.z*0.11 - uTime*3.6) * 0.45;
    float h = w1 + w2 + w3;
    float dx = 0.025*cos(wp.x*0.025+uTime*1.8)*cos(wp.z*0.022+uTime*1.3)*2.8 + 0.07*cos(wp.x*0.07-wp.z*0.055+uTime*2.8)*1.2;
    float dz = -0.022*sin(wp.x*0.025+uTime*1.8)*sin(wp.z*0.022+uTime*1.3)*2.8 - 0.055*cos(wp.x*0.07-wp.z*0.055+uTime*2.8)*1.2;
    vNorm = normalize(vec3(-dx, 1.0, -dz));
    wp.y = h; vWorld = wp; vWave = h;
    gl_Position = uVP * vec4(wp, 1.0);
  }\`,
  \`#version 300 es
  precision highp float;
  in vec3 vWorld; in float vWave; in vec3 vNorm;
  uniform vec3 uEye; uniform vec3 uFogCol; uniform float uFogFar; uniform float uAlpha;
  out vec4 fragColor;
  void main(){
    vec3 N = normalize(vNorm);
    vec3 L = normalize(vec3(-0.3, 0.85, 0.4));
    vec3 V = normalize(uEye - vWorld);
    float diff = max(dot(N, L), 0.0);
    float fres = pow(1.0 - max(dot(N, V), 0.0), 3.0);
    vec3 base = mix(vec3(0.05, 0.08, 0.12), vec3(0.11, 0.17, 0.23), diff);
    float crest = smoothstep(2.0, 3.4, vWave);
    base = mix(base, vec3(0.72, 0.80, 0.86), crest * 0.55);
    base += vec3(0.22, 0.30, 0.38) * fres * 0.35;
    float dist = length(vWorld - uEye);
    float fog = clamp((dist - 180.0) / uFogFar, 0.0, 0.94);
    base = mix(base, uFogCol, fog);
    fragColor = vec4(base, uAlpha);
  }\`
);

function createMesh(v, n, idx){
  const vao=gl.createVertexArray(); gl.bindVertexArray(vao);
  const vb=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,3,gl.FLOAT,false,0,0);
  const nb=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, nb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(n), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1,3,gl.FLOAT,false,0,0);
  const ib=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
  const arr = v.length/3 > 65000 ? new Uint32Array(idx) : new Uint16Array(idx);
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, arr, gl.STATIC_DRAW);
  return { vao, count: idx.length, itype: v.length/3 > 65000 ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT };
}
function makeBox(){
  const faces=[
    [[0,0,1],[-.5,-.5,.5],[.5,-.5,.5],[.5,.5,.5],[-.5,.5,.5]],
    [[0,0,-1],[.5,-.5,-.5],[-.5,-.5,-.5],[-.5,.5,-.5],[.5,.5,-.5]],
    [[1,0,0],[.5,-.5,.5],[.5,-.5,-.5],[.5,.5,-.5],[.5,.5,.5]],
    [[-1,0,0],[-.5,-.5,-.5],[-.5,-.5,.5],[-.5,.5,.5],[-.5,.5,-.5]],
    [[0,1,0],[-.5,.5,.5],[.5,.5,.5],[.5,.5,-.5],[-.5,.5,-.5]],
    [[0,-1,0],[-.5,-.5,-.5],[.5,-.5,-.5],[.5,-.5,.5],[-.5,-.5,.5]],
  ];
  const v=[],n=[],idx=[];
  faces.forEach((f,fi)=>{ const[nm,...pts]=f; pts.forEach(p=>{v.push(...p);n.push(...nm);}); const o=fi*4; idx.push(o,o+1,o+2,o,o+2,o+3); });
  return createMesh(v,n,idx);
}
function makeCyl(segs=20){
  const v=[],n=[],idx=[];
  for(let i=0;i<=segs;i++){ const a=i/segs*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a); v.push(ca*.5,-.5,sa*.5, ca*.5,.5,sa*.5); n.push(ca,0,sa, ca,0,sa); }
  for(let i=0;i<segs;i++){ const o=i*2; idx.push(o,o+1,o+3,o,o+3,o+2); }
  const tc=v.length/3; v.push(0,.5,0); n.push(0,1,0);
  for(let i=0;i<=segs;i++){ const a=i/segs*Math.PI*2; v.push(Math.cos(a)*.5,.5,Math.sin(a)*.5); n.push(0,1,0); }
  for(let i=0;i<segs;i++) idx.push(tc,tc+1+i+1,tc+1+i);
  const bc=v.length/3; v.push(0,-.5,0); n.push(0,-1,0);
  for(let i=0;i<=segs;i++){ const a=i/segs*Math.PI*2; v.push(Math.cos(a)*.5,-.5,Math.sin(a)*.5); n.push(0,-1,0); }
  for(let i=0;i<segs;i++) idx.push(bc,bc+1+i,bc+1+i+1);
  return createMesh(v,n,idx);
}
function makeCone(segs=20){
  const v=[],n=[],idx=[];
  for(let i=0;i<=segs;i++){
    const a=i/segs*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a),nl=Math.hypot(ca,.5,sa);
    v.push(ca*.5,-.5,sa*.5, 0,.5,0); n.push(ca/nl,.5/nl,sa/nl, ca/nl,.5/nl,sa/nl);
  }
  for(let i=0;i<segs;i++){ const o=i*2; idx.push(o,o+1,o+2); }
  return createMesh(v,n,idx);
}
function makeSphere(lat=28, lon=40){
  const v=[],n=[],idx=[];
  for(let y=0;y<=lat;y++){
    const th=y/lat*Math.PI, st=Math.sin(th), ct=Math.cos(th);
    for(let x=0;x<=lon;x++){
      const ph=x/lon*Math.PI*2, sp=Math.sin(ph), cp=Math.cos(ph);
      const nx=st*cp, ny=ct, nz=st*sp;
      v.push(nx*.5,ny*.5,nz*.5); n.push(nx,ny,nz);
    }
  }
  for(let y=0;y<lat;y++) for(let x=0;x<lon;x++){
    const a=y*(lon+1)+x, b=a+lon+1; idx.push(a,b,a+1, b,b+1,a+1);
  }
  return createMesh(v,n,idx);
}
function makeRing(segs=48){
  const v=[],n=[],idx=[];
  for(let i=0;i<=segs;i++){
    const a=i/segs*Math.PI*2;
    v.push(Math.cos(a)*.5,0,Math.sin(a)*.5, Math.cos(a)*.36,0,Math.sin(a)*.36);
    n.push(0,1,0, 0,1,0);
  }
  for(let i=0;i<segs;i++){ const o=i*2; idx.push(o,o+1,o+3,o,o+3,o+2); }
  return createMesh(v,n,idx);
}
function makeOcean(N=110, size=6000){
  const v=[],n=[],idx=[];
  for(let z=0;z<=N;z++) for(let x=0;x<=N;x++){
    v.push((x/N-.5)*size, 0, (z/N-.5)*size); n.push(0,1,0);
  }
  for(let z=0;z<N;z++) for(let x=0;x<N;x++){
    const a=z*(N+1)+x, b=a+N+1; idx.push(a,b,a+1, b,b+1,a+1);
  }
  return createMesh(v,n,idx);
}

const BOX=makeBox(), CYL=makeCyl(20), CONE=makeCone(20), SPH=makeSphere(14,20), PLANET=makeSphere(40,56), RING=makeRing(48), OCEAN=makeOcean(110, 6000);

const uS = {}; ['uVP','uModel','uColor','uEmissive','uAlpha','uEye','uFogCol','uFogDist','uSunDir','uAmbient'].forEach(k=>uS[k]=gl.getUniformLocation(solidProg,k));
const uP = {}; ['uVP','uModel','uEye','uTime','uAlpha'].forEach(k=>uP[k]=gl.getUniformLocation(planetProg,k));
const uO = {}; ['uVP','uTime','uCenter','uEye','uFogCol','uFogFar','uAlpha'].forEach(k=>uO[k]=gl.getUniformLocation(oceanProg,k));

function drawSolid(mesh, M, col, em=0, al=1){
  gl.uniformMatrix4fv(uS.uModel, false, M);
  gl.uniform3fv(uS.uColor, col);
  gl.uniform1f(uS.uEmissive, em);
  gl.uniform1f(uS.uAlpha, al);
  gl.bindVertexArray(mesh.vao);
  gl.drawElements(gl.TRIANGLES, mesh.count, mesh.itype, 0);
}

// Draw Soviet Orbital Drop Pod (nose points along -Y in local space before rotation, length ~10m, diam ~4.2m)
function drawDropPod(M, retroAmt, plasmaAmt, coolGlowAmt, vaporAmt, t){
  // Main armored ribbed hull cylinder
  drawSolid(CYL, mul(M, S(4.0, 6.2, 4.0)), [0.68, 0.71, 0.73], 0.05, 1.0);
  // Structural armor collars
  drawSolid(CYL, mul(M, mul(T(0, 1.6, 0), S(4.35, 0.55, 4.35))), [0.42, 0.45, 0.48], 0.05, 1.0);
  drawSolid(CYL, mul(M, mul(T(0, -1.6, 0), S(4.35, 0.55, 4.35))), [0.42, 0.45, 0.48], 0.05, 1.0);
  // Soviet Red Star emblem band (muted crimson clay marker)
  drawSolid(BOX, mul(M, mul(T(0, 0.2, 2.02), S(1.4, 1.4, 0.15))), [0.76, 0.20, 0.18], 0.15, 1.0);
  drawSolid(BOX, mul(M, mul(T(0, 0.2, -2.02), S(1.4, 1.4, 0.15))), [0.76, 0.20, 0.18], 0.15, 1.0);
  drawSolid(BOX, mul(M, mul(T(2.02, 0.2, 0), S(0.15, 1.4, 1.4))), [0.76, 0.20, 0.18], 0.15, 1.0);
  // Heavy blunt conical ablative heat-shield nose (-Y end)
  const noseCol = lerp3([0.24, 0.25, 0.27], [1.0, 0.42, 0.10], Math.max(plasmaAmt, coolGlowAmt * 0.75));
  const noseEm  = clamp(plasmaAmt * 0.95 + coolGlowAmt * 0.55, 0, 1);
  drawSolid(CYL, mul(M, mul(T(0, -3.55, 0), S(4.5, 0.9, 4.5))), noseCol, noseEm, 1.0);
  drawSolid(SPH, mul(M, mul(T(0, -4.0, 0), S(4.4, 1.6, 4.4))), noseCol, noseEm, 1.0);
  // 4 heavy aerodynamic grid/stabilizer fins at rear (+Y end)
  for(let i=0;i<4;i++){
    const ang = i * Math.PI * 0.5 + Math.PI * 0.25;
    const Mf = mul(M, mul(RY(ang), mul(T(2.55, 2.3, 0), RZ(-0.28))));
    drawSolid(BOX, mul(Mf, S(1.7, 2.4, 0.28)), [0.38, 0.40, 0.43], 0.05, 1.0);
  }
  // Aft retro-rocket nozzles (+Y end)
  for(let i=0;i<4;i++){
    const a = i * Math.PI * 0.5;
    drawSolid(CYL, mul(M, mul(T(Math.cos(a)*1.1, 3.35, Math.sin(a)*1.1), S(0.75, 0.7, 0.75))), [0.22, 0.24, 0.26], 0.05, 1.0);
  }
  // Retrograde cold-gas / de-orbit thruster plumes (Phase 1!)
  if(retroAmt > 0.01){
    for(let i=0;i<4;i++){
      const a = i * Math.PI * 0.5;
      const fl = 4.5 * retroAmt * (0.85 + 0.3 * Math.sin(t*55 + i));
      drawSolid(CONE, mul(M, mul(T(Math.cos(a)*1.6, -3.2 - fl*0.45, Math.sin(a)*1.6), mul(RX(Math.PI), S(0.85, fl, 0.85)))),
                [0.82, 0.92, 1.0], 0.95, 0.75 * retroAmt);
    }
  }
  // Hypersonic bow-shock plasma envelope (Phase 2!)
  if(plasmaAmt > 0.01){
    gl.depthMask(false);
    const pulse = 1.0 + 0.06 * Math.sin(t * 72);
    // Blinding white-yellow inner shock cap
    drawSolid(SPH, mul(M, mul(T(0, -4.15, 0), S(5.2*pulse, 2.6, 5.2*pulse))), [1.0, 0.92, 0.65], 1.0, 0.85 * plasmaAmt);
    // Outer incandescent orange plasma wake sheath
    drawSolid(CONE, mul(M, mul(T(0, -0.4, 0), S(6.4*pulse, 9.5, 6.4*pulse))), [1.0, 0.44, 0.10], 1.0, 0.50 * plasmaAmt);
    // Trailing ionized plasma streaks & sparks streaming aft (+Y)
    for(let s=0; s<16; s++){
      const phase = ((t * 5.2 + s * 0.37) % 1.0);
      const ang = s * 2.39996;
      const rad = 1.8 + phase * 3.8;
      const py = -3.2 + phase * 24.0;
      drawSolid(BOX, mul(M, mul(T(Math.cos(ang)*rad, py, Math.sin(ang)*rad), S(0.28, 2.8, 0.28))),
                s%2===0 ? [1.0, 0.78, 0.32] : [1.0, 0.38, 0.08], 1.0, (1.0 - phase) * 0.85 * plasmaAmt);
    }
    gl.depthMask(true);
  }
  // Transonic Prandtl-Glauert condensation vapor cone (Phase 3 cloud-entry!)
  if(vaporAmt > 0.01){
    gl.depthMask(false);
    drawSolid(CONE, mul(M, mul(T(0, -0.8, 0), mul(RX(Math.PI), S(8.5, 5.2, 8.5)))), [0.92, 0.95, 0.98], 0.35, 0.48 * vaporAmt);
    gl.depthMask(true);
  }
}

// Draw brutalist Soviet Orbital Satellite Platform (Phase 1)
function drawSovietStation(M){
  // Main heavy truss spine
  drawSolid(BOX, mul(M, S(34, 3.2, 3.2)), [0.58, 0.61, 0.64], 0.05, 1.0);
  // Central pressurized hub & docking collar
  drawSolid(CYL, mul(M, mul(T(10, 0, 0), mul(RZ(Math.PI/2), S(6.8, 12.0, 6.8)))), [0.64, 0.67, 0.70], 0.05, 1.0);
  drawSolid(CYL, mul(M, mul(T(2, 0, 0), mul(RZ(Math.PI/2), S(5.2, 4.0, 5.2)))), [0.35, 0.37, 0.40], 0.05, 1.0);
  // Red star hull band
  drawSolid(BOX, mul(M, mul(T(11, 0, 3.45), S(2.6, 2.6, 0.2))), [0.76, 0.20, 0.18], 0.12, 1.0);
  // Giant twin solar wing arrays (angled cleanly)
  for(const zOff of [-16, 16]){
    drawSolid(BOX, mul(M, mul(T(8, 0, zOff), mul(RX(0.28), S(7.5, 0.35, 24.0)))), [0.22, 0.30, 0.44], 0.12, 1.0);
    drawSolid(BOX, mul(M, mul(T(-10, 0, zOff*0.85), mul(RX(0.28), S(5.5, 0.35, 20.0)))), [0.22, 0.30, 0.44], 0.12, 1.0);
  }
  // Empty drop-bay cradle clamp arms on the -X end where the pod releases!
  drawSolid(BOX, mul(M, mul(T(-2.5, 2.8, 0), S(5.5, 0.7, 1.2))), [0.46, 0.48, 0.50], 0.05, 1.0);
  drawSolid(BOX, mul(M, mul(T(-2.5, -2.8, 0), S(5.5, 0.7, 1.2))), [0.46, 0.48, 0.50], 0.05, 1.0);
}

// Pre-seeded deterministic cloud bank particles for Phase 3 (thick 3.8s volumetric cloud passage!)
const CLOUD_PUFFS = [];
for(let i=0; i<210; i++){
  const layer = i / 210; // 0 = top anvil (y=1200), 1 = storm ceiling bottom (y=360)
  const ang = hash(i*3.1) * Math.PI * 2;
  const minR = (layer > 0.15 && layer < 0.88) ? 7.0 : 18.0;
  const rad = minR + Math.pow(hash(i*7.7), 0.7) * 260;
  CLOUD_PUFFS.push({
    x: Math.cos(ang) * rad,
    y: lerp(1380, 360, layer) + (hash(i*11.3)-0.5)*35,
    z: Math.sin(ang) * rad,
    rx: 28 + hash(i*13.9) * 78,
    ry: 14 + hash(i*17.1) * 32,
    rz: 28 + hash(i*19.3) * 78,
    shade: lerp(0.86, 0.30, Math.pow(layer, 0.85)) + (hash(i*23.7)-0.5)*0.08,
  });
}

// =========================================================================
// MAIN FRAME RENDERER (t = 0.0s .. 15.0s, UNBROKEN SINGLE SHOT!)
// World Y mapping (camera & pod descend smoothly in one unified coordinate frame):
//   Y = 2600 -> 1400 : LEO Vacuum & Mesosphere/Stratosphere (Planet sphere far below; Ocean OFF!)
//   Y = 1400 -> 360  : Thick 1040-unit Multi-Layer Storm Cloud Deck (Planet fades out behind clouds; Ocean still OFF until Y < 520!)
//   Y = 360  -> 0    : Sub-Cloud 1.8km Storm Airspace -> Ocean Surface at Y = 0 (Ocean ON! Fog wall looms ahead!)
// =========================================================================
window.renderFrame = function(t){
  // Continuous smooth descent trajectory along a 55° ballistic dive:
  // Pod starts docked at station (X=-3, Y=2600, Z=0), releases at t=0.8s, plunges diagonally (+X, -Y), impacts ocean at t=13.4s at (X=1850, Y=0, Z=0)!
  const rel = ss(0.8, 3.0, t);
  const diveT = clamp((t - 0.8) / (13.4 - 0.8), 0, 1);

  // Carefully shaped altitude curve so each atmospheric layer gets REAL screen time & true velocity:
  //   t=0.8 -> Y=2600 (LEO)
  //   t=3.2 -> Y=2440 (Clear of station, beginning re-entry)
  //   t=7.4 -> Y=1400 (Entering upper cyclone cloud anvil!)
  //   t=11.2 -> Y=360 (Punching OUT bottom of storm cloud ceiling — 3.8 full seconds INSIDE clouds!)
  //   t=13.4 -> Y=0   (High-speed terminal plunge across 360 units in 2.2s = ZERO hovering! Slam into waves!)
  let podY;
  if (t <= 0.8) {
    podY = 2600;
  } else if (t <= 3.2) {
    const u = (t - 0.8) / 2.4;
    podY = lerp(2600, 2440, u * u);
  } else if (t <= 7.4) {
    const u = (t - 3.2) / 4.2;
    podY = lerp(2440, 1400, Math.pow(u, 1.15));
  } else if (t <= 11.2) {
    const u = (t - 7.4) / 3.8;
    podY = lerp(1400, 360, u);
  } else if (t <= 13.4) {
    const u = (t - 11.2) / 2.2;
    // Slight acceleration right into impact (NO slowing down!)
    podY = lerp(360, -8, Math.pow(u, 1.12));
  } else {
    podY = -20; // Submerged after impact
  }

  // Forward ballistic X drift matching 55-deg steep diagonal fall (cos/sin ratio)
  const podX = (2600 - Math.max(0, podY)) * 0.58;
  const podZ = 0;

  // Pod pitch: starts horizontal (-90 deg = lying along station truss) -> smoothly pitches nose-down into ballistic dive!
  const diveAngle = lerp(Math.PI * 0.5, 0.52, ss(0.8, 3.2, t)); // 0.52 rad = ~30 deg off vertical = 60 deg steep dive!

  // Camera: ONE continuous unbroken chase-to-impact-reveal shot!
  // Phase 1 (0..3.2s): Behind-left-above station & pod, framing curved Earth & cyclone behind pod
  // Phase 2 (3.2..7.4s): Steep hypersonic chase behind-above pod looking down its plasma-lit ballistic vector
  // Phase 3 (7.4..11.2s): Tight dynamic chase plunging through volumetric clouds (turbulence shake!)
  // Phase 4 (11.2..13.4s): Breaks out below cloud ceiling, pulls back slightly to reveal vast ocean scale as pod rockets straight into waves!
  // Phase 4b (13.4..15.0s): Levels out low (Y=42) over stormy waves past the 130m impact plume toward colossal distant fog wall!
  // Camera offset relative to pod during descent, smoothly transitioning to low sea-level hero reveal on impact
  const breakOut = ss(11.0, 13.4, t);
  const postHit  = ss(13.4, 15.0, t);

  // Turbulence buffeting during plasma re-entry & cloud punch
  const shakeAmp = ss(4.2, 5.5, t) * (1.0 - ss(11.8, 13.2, t)) * 0.65 + ss(13.35, 13.5, t) * Math.exp(-Math.max(0, t-13.4)*2.2) * 3.5;
  const shX = Math.sin(t * 73.1) * shakeAmp;
  const shY = Math.cos(t * 61.7) * shakeAmp * 0.8;

  // Keep pod clearly framed through cloud breakout (don't shrink it to a dot!), then pull wider right before ocean impact
  const camOffX = lerp(-24, -56, breakOut) - postHit * 42;
  const camOffY = lerp(12, 26, ss(1.0, 6.0, t)) * (1.0 - breakOut) + lerp(0, 42, breakOut);
  const camOffZ = lerp(26, 20, ss(0, 7.0, t)) + breakOut * 48 + postHit * 45;

  let eye, tgt, fov;
  if (t <= 13.4) {
    eye = [podX + camOffX + shX, Math.max(36, podY + camOffY + shY), podZ + camOffZ];
    tgt = [
      podX + lerp(2, 16, breakOut),
      lerp(podY - 5, Math.max(10, podY - 14), ss(2.5, 11.5, t)),
      0
    ];
    fov = lerp(46, 56, ss(3.5, 9.5, t)) - breakOut * 5;
  } else {
    const impX = 2600 * 0.58;
    const e0 = [impX - 56, 42, 68];
    const e1 = [impX - 135, 34, 128];
    eye = lerp3(e0, e1, postHit);
    eye[0] += shX; eye[1] += shY;
    // Level camera gaze past towering impact plume toward colossal looming fog wall ahead (+X)
    tgt = lerp3([impX + 16, 22, 0], [impX + 240, 62, -20], postHit);
    fov = lerp(51, 48, postHit);
  }

  // Atmospheric Sky Color Progression (Black Vacuum -> Cobalt Stratosphere -> Sunlit Anvil Grey -> Dark Typhoon Overcast)
  let skyCol;
  if (t < 4.5) {
    skyCol = lerp3([0.006, 0.010, 0.020], [0.015, 0.038, 0.085], ss(2.8, 4.5, t));
  } else if (t < 7.6) {
    skyCol = lerp3([0.015, 0.038, 0.085], [0.28, 0.34, 0.42], ss(4.5, 7.6, t));
  } else if (t < 11.2) {
    const cMid = ss(7.6, 9.0, t);
    const cBot = ss(9.0, 11.2, t);
    const s1 = lerp3([0.28, 0.34, 0.42], [0.60, 0.64, 0.68], cMid);
    skyCol = lerp3(s1, [0.16, 0.20, 0.25], cBot);
  } else {
    skyCol = [0.16, 0.20, 0.25];
  }

  gl.viewport(0, 0, 1280, 720);
  gl.clearColor(skyCol[0], skyCol[1], skyCol[2], 1.0);
  gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.enable(gl.DEPTH_TEST);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

  const VP = mul(persp(fov, 1280/720, 1.0, 26000.0), lookAt(eye, tgt, [0,1,0]));

  // 1. CURVED EARTH PLANET SPHERE: surface top LOCKED strictly at planetTopY = 1320 (below cloud deck Y=1400!), NEVER intersects camera!
  const planetAlpha = 1.0 - ss(7.4, 8.6, t);
  if (planetAlpha > 0.01) {
    gl.useProgram(planetProg);
    const R = lerp(4200, 8800, ss(2.8, 7.8, t));
    const planetTopY = 1320.0; // Always below cloud entry Y=1400 so camera never clips inside planet!
    const pCenterY = planetTopY - R;
    const pCenterX = podX + lerp(220, 40, ss(0, 7.4, t));
    const Mp = mul(T(pCenterX, pCenterY, -160), S(R*2, R*2, R*2));
    gl.uniformMatrix4fv(uP.uVP, false, VP);
    gl.uniformMatrix4fv(uP.uModel, false, Mp);
    gl.uniform3fv(uP.uEye, eye);
    gl.uniform1f(uP.uTime, t);
    gl.uniform1f(uP.uAlpha, planetAlpha);
    gl.bindVertexArray(PLANET.vao);
    gl.drawElements(gl.TRIANGLES, PLANET.count, PLANET.itype, 0);
  }

  // 2. STORM OCEAN (STRICTLY OFF during space & upper clouds! Appears ONLY as we emerge below cloud base at t >= 10.6s!)
  const oceanAlpha = ss(10.6, 11.4, t);
  if (oceanAlpha > 0.01) {
    gl.useProgram(oceanProg);
    gl.uniformMatrix4fv(uO.uVP, false, VP);
    gl.uniform1f(uO.uTime, t * 2.2);
    gl.uniform3f(uO.uCenter, Math.round(eye[0]/80)*80, 0, Math.round(eye[2]/80)*80);
    gl.uniform3fv(uO.uEye, eye);
    gl.uniform3fv(uO.uFogCol, skyCol);
    gl.uniform1f(uO.uFogFar, 2200.0);
    gl.uniform1f(uO.uAlpha, oceanAlpha);
    gl.bindVertexArray(OCEAN.vao);
    gl.drawElements(gl.TRIANGLES, OCEAN.count, OCEAN.itype, 0);
  }

  // Switch to solid whitebox shader
  gl.useProgram(solidProg);
  gl.uniformMatrix4fv(uS.uVP, false, VP);
  gl.uniform3fv(uS.uEye, eye);
  gl.uniform3fv(uS.uFogCol, skyCol);
  gl.uniform1f(uS.uFogDist, t < 7.2 ? 0.0 : (t < 11.2 ? 650.0 : 2800.0));
  gl.uniform3fv(uS.uSunDir, t < 7.5 ? [0.65, 0.70, 0.35] : [-0.25, 0.85, 0.45]);
  gl.uniform1f(uS.uAmbient, t < 5.0 ? 0.14 : 0.34);

  // 3. SOVIET ORBITAL STATION PLATFORM (stays in orbit at Y=2600 while pod & camera drop away!)
  if (t < 5.2) {
    const Mstat = mul(T(8 - t * 2.5, 2600, 0), RY(0.18));
    drawSovietStation(Mstat);
  }

  // 4. COLOSSAL STORM FOG WALL ON FAR HORIZON (Visible after cloud breakout at t >= 11.0s — bridges directly into Shot 2!)
  const impX = 2600 * 0.58;
  if (t >= 10.8) {
    const fwAlpha = ss(10.8, 11.8, t);
    gl.depthMask(false);
    // Massive 1500m-tall fog wall bank sealing the far right/ahead horizon!
    for(let i=0; i<16; i++){
      const fx = impX + 950 + (i % 3) * 140;
      const fz = -900 + i * 125;
      const fy = 120 + (i % 4) * 55;
      drawSolid(SPH, mul(T(fx, fy, fz), S(420, 320, 420)), [0.64, 0.68, 0.72], 0.18, 0.48 * fwAlpha);
    }
    gl.depthMask(true);
  }

  // 5. SOVIET ORBITAL DROP POD + SECONDARY TRAILING DEBRIS FRAGMENTS
  const retroAmt    = ss(0.9, 1.3, t) * (1.0 - ss(2.3, 2.9, t));
  const plasmaAmt   = ss(3.8, 5.2, t) * (1.0 - ss(7.4, 8.6, t));
  const coolGlowAmt = ss(7.2, 8.2, t) * (1.0 - ss(12.2, 13.4, t));
  const vaporAmt    = ss(7.8, 8.5, t) * (1.0 - ss(10.0, 10.9, t));

  if (t < 13.55) {
    const Mpod = mul(T(podX, podY, podZ), mul(RZ(diveAngle), RY(t * 0.35)));
    drawDropPod(Mpod, retroAmt, plasmaAmt, coolGlowAmt, vaporAmt, t);

    // 2 smaller secondary Soviet orbital drop debris fragments falling slightly behind/flanking (RA3 Orbital Drop feel!)
    if (t > 1.8) {
      const sep = ss(1.8, 12.0, t);
      for(const [dx, dy, dz, sc] of [[-26*sep-8, 22*sep+10, -18*sep-6, 0.42], [-18*sep-6, 36*sep+14, 22*sep+8, 0.32]]){
        const Md = mul(T(podX + dx, podY + dy, podZ + dz), mul(RZ(diveAngle + 0.15), RX(t*1.4)));
        drawSolid(CYL, mul(Md, S(3.2*sc, 5.2*sc, 3.2*sc)), [0.48, 0.50, 0.52], 0.1 + plasmaAmt*0.7, 1.0);
        if (plasmaAmt > 0.05) {
          drawSolid(SPH, mul(Md, mul(T(0, -2.5*sc, 0), S(4.2*sc, 3.0*sc, 4.2*sc))), [1.0, 0.55, 0.14], 1.0, 0.75*plasmaAmt);
        }
      }
    }
  }

  // 6. CONTINUOUS BALLISTIC SMOKE TRAIL (from cloud entry t=7.4s all the way into ocean impact!)
  if (t > 7.3) {
    gl.depthMask(false);
    const trailStart = Math.max(7.3, t - 3.6);
    for(let k=0; k<34; k++){
      const kt = lerp(trailStart, Math.min(t, 13.4), k / 33);
      // Sample exact past pod position
      let sy;
      if (kt <= 7.4) sy = 1400;
      else if (kt <= 11.2) sy = lerp(1400, 360, (kt - 7.4) / 3.8);
      else sy = lerp(360, 0, Math.pow(clamp((kt - 11.2)/2.2, 0, 1), 1.12));
      const sx = (2600 - sy) * 0.58;
      const age = t - kt;
      const rad = 2.6 + age * 6.5;
      const al = clamp(0.68 - age * 0.14, 0.05, 0.65);
      const col = age < 0.25 && t < 13.4 ? [0.75, 0.42, 0.22] : [0.22, 0.24, 0.27];
      drawSolid(SPH, mul(T(sx + Math.sin(k*3.7)*age*1.4, sy + age*2.0, Math.cos(k*2.9)*age*1.4), S(rad, rad, rad)), col, 0.05, al);
    }
    gl.depthMask(true);
  }

  // 7. THICK MULTI-LAYER VOLUMETRIC CLOUD DECK (Y = 1380 down to Y = 360 -> 3.8s true cloud-depth passage!)
  if (t > 5.0 && t < 14.5) {
    gl.depthMask(false);
    const cloudVis = ss(5.0, 6.8, t);
    const cloudBaseX = (2600 - 870) * 0.58; // Centered along ballistic corridor through cloud deck
    for(let i=0; i<CLOUD_PUFFS.length; i++){
      const c = CLOUD_PUFFS[i];
      // Shift X along the diagonal dive axis so clouds wrap continuously around the entire descent path!
      const cx = (2600 - c.y) * 0.58 + c.x;
      const dy = Math.abs(c.y - eye[1]);
      if (dy > 950) continue;
      // Subtle lightning flash inside storm core (t ~ 9.4-10.3s)
      const bolt = (t > 9.45 && t < 9.70 && i % 9 === 0) ? 0.35 : 0.0;
      const sh = clamp(c.shade + bolt, 0.18, 0.95);
      // Fade puffs slightly right near camera lens to avoid hard clipping pops
      const dist = Math.hypot(cx - eye[0], c.y - eye[1], c.z - eye[2]);
      const nearFade = ss(10.0, 38.0, dist);
      const al = 0.52 * cloudVis * nearFade;
      if (al > 0.02) {
        drawSolid(SPH, mul(T(cx, c.y, c.z), S(c.rx, c.ry, c.rz)), [sh*0.92, sh*0.96, sh*1.02], 0.15 + bolt, al);
      }
    }
    gl.depthMask(true);
  }

  // 8. CATACLYSMIC OCEAN IMPACT PLUME & SHOCKWAVE RING (t = 13.4s -> 15.0s!)
  if (t >= 13.35) {
    const dt = t - 13.35;
    gl.depthMask(false);
    // Initial incandescent steam/flash core at impact
    const flash = Math.exp(-dt * 4.5);
    if (flash > 0.02) {
      drawSolid(SPH, mul(T(impX, 18 + dt*20, 0), S(42 + dt*55, 42 + dt*55, 42 + dt*55)), [1.0, 0.78, 0.42], 1.0, 0.85 * flash);
    }
    // Towering 130m boiling white water & steam column shooting skyward!
    const hMax = Math.min(135, 22 + dt * 115);
    for(let p=0; p<14; p++){
      const frac = p / 13;
      const py = frac * hMax;
      const spread = (1.0 - frac * 0.45) * (24 + dt * 28) + frac * dt * 18;
      const col = lerp3([0.82, 0.88, 0.92], [0.96, 0.98, 1.0], frac);
      drawSolid(SPH, mul(T(impX + Math.sin(p*2.1)*spread*0.25, py, Math.cos(p*3.3)*spread*0.25), S(spread, spread*0.95, spread)),
                col, 0.22, clamp(0.84 - dt * 0.14, 0.25, 0.84));
    }
    // Expanding white sea-surface shockwave ring!
    const ringR = 25 + dt * 165;
    drawSolid(RING, mul(T(impX, 2.5, 0), S(ringR*2, 4.0, ringR*2)), [0.90, 0.95, 0.98], 0.45, clamp(0.85 - dt*0.42, 0.1, 0.85));
    gl.depthMask(true);
  }
};
</script></body></html>`;

fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9258;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', '--use-gl=angle', '--use-angle=metal', '--enable-webgl',
  '--ignore-gpu-blocklist', '--hide-scrollbars', '--window-size=1280,720',
  `--remote-debugging-port=${port}`, 'about:blank',
], { stdio: 'ignore' });

async function waitCDP(){
  for(let i=0;i<40;i++){
    try{
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if(r.ok){
        const list = await r.json();
        const page = list.find(t=>t.type==='page');
        if(page) return page.webSocketDebuggerUrl;
      }
    }catch{}
    await new Promise(r=>setTimeout(r,250));
  }
  throw new Error('CDP timeout');
}
function connectWS(url){
  return new Promise((resolve,reject)=>{
    const ws = new WebSocket(url);
    let id=0; const pending=new Map();
    ws.onopen = ()=>resolve({
      send(method, params={}){
        const cid=++id; ws.send(JSON.stringify({id:cid, method, params}));
        return new Promise((res,rej)=>pending.set(cid,{res,rej}));
      },
      close: ()=>ws.close(),
    });
    ws.onerror = reject;
    ws.onmessage = (ev)=>{
      const msg=JSON.parse(ev.data);
      if(msg.id && pending.has(msg.id)){
        const {res,rej}=pending.get(msg.id); pending.delete(msg.id);
        if(msg.error) rej(new Error(msg.error.message)); else res(msg.result);
      }
    };
  });
}

const TMP_DIR = path.join(OUT_DIR, '_tmp_frames');
fs.rmSync(TMP_DIR, { recursive: true, force: true });
fs.mkdirSync(TMP_DIR, { recursive: true });

(async ()=>{
  try{
    const wsUrl = await waitCDP();
    const cdp = await connectWS(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
    await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
    await new Promise(r=>setTimeout(r, 900));

    const fps = 24, dur = 15.0, total = Math.round(dur * fps);
    for(let i=0; i<total; i++){
      const t = i / fps;
      await cdp.send('Runtime.evaluate', { expression: `window.renderFrame(${t.toFixed(4)})` });
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 90 });
      fs.writeFileSync(path.join(TMP_DIR, `f_${String(i).padStart(4,'0')}.jpg`), Buffer.from(data, 'base64'));
    }
    const outMp4 = path.join(OUT_DIR, 'WB_V12_SovietOrbitalDrop_15s.mp4');
    execSync(`ffmpeg -y -framerate ${fps} -i "${TMP_DIR}/f_%04d.jpg" -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -movflags +faststart "${outMp4}" 2>/dev/null`);

    // Save 3 clean anchor stills from white-box (Start t=0.2s, Mid-Plasma t=5.8s, Breakout/Impact t=14.2s)
    for(const [tag, fr] of [['WB_01_OrbitStart', 5], ['WB_02_PlasmaReentry', 139], ['WB_03_CloudBreakout', 284], ['WB_04_OceanImpact', 344]]){
      fs.copyFileSync(path.join(TMP_DIR, `f_${String(fr).padStart(4,'0')}.jpg`), path.join(OUT_DIR, `${tag}.jpg`));
    }

    // Build 16-frame QA board
    const times = [0.2, 1.2, 2.2, 3.2, 4.4, 5.6, 6.8, 7.8, 8.8, 9.8, 10.8, 11.6, 12.4, 13.2, 13.9, 14.7];
    const inp = [], fp = [];
    times.forEach((tt, i)=>{
      inp.push(`-ss ${tt.toFixed(2)} -i "${outMp4}"`);
      fp.push(`[${i}:v]scale=384:216,drawbox=x=0:y=0:w=78:h=22:color=black@0.75:t=fill,drawtext=text='${tt.toFixed(1)}s':x=6:y=5:fontsize=14:fontcolor=yellow[v${i}]`);
    });
    const layout = times.map((_,i)=>`${(i%4)*384}_${Math.floor(i/4)*216}`).join('|');
    fp.push(times.map((_,i)=>`[v${i}]`).join('') + `xstack=inputs=16:layout=${layout}[out]`);
    const qaJpg = path.join(OUT_DIR, 'QA_WB_V12_OrbitalDrop_15s.jpg');
    execSync(`ffmpeg -y -hide_banner -loglevel error ${inp.join(' ')} -filter_complex "${fp.join(';')}" -map "[out]" -frames:v 1 -q:v 2 "${qaJpg}"`);

    console.log('DONE:', outMp4);
    console.log('QA:', qaJpg);
    cdp.close();
  } finally {
    chrome.kill('SIGKILL');
    fs.rmSync(TMP_DIR, { recursive: true, force: true });
  }
})();
