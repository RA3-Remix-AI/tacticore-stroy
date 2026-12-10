#!/usr/bin/env node
/**
 * Path B 3D Previs Engine (Zero external dependencies: Chrome Headless WebGL 2.0 + Node v25 CDP + ffmpeg)
 * Scene: PV-05 — Soviet Pioneer (32m) Sling-Carrying Apocalypse Tank (11m) + Escort Twinblades (22m)
 *        vs Empire Naginata Cruiser (76m). True 1:1 meter scale, 35mm Anamorphic camera tracking,
 *        turret rotation 0->75 deg, twin 125mm recoil swing 15 deg, 40m ocean downwash ring.
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const FRAMES_DIR = path.join(OUT_DIR, '_pv05_frames');
fs.mkdirSync(FRAMES_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_pv05_webgl_scene.html');
const MP4_PATH = path.join(OUT_DIR, 'pv05_pioneer_apoc_previs.mp4');
const SHEET_PATH = path.join(OUT_DIR, 'pv05_keyframe_sheet.jpg');

const html = `<!doctype html>
<html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1920px; height:1080px; overflow:hidden; background:#0d131c; font-family:"DIN Alternate","PingFang SC",monospace; }
canvas { position:absolute; inset:0; width:1920px; height:1080px; }
#hud {
  position:absolute; inset:0; pointer-events:none; color:#dbe7f5;
  display:flex; flex-direction:column; justify-content:space-between;
  padding:22px 32px;
}
.topbar, .botbar {
  display:flex; justify-content:space-between; align-items:center;
  background:rgba(10,16,24,0.68); border:1px solid rgba(148,163,184,0.28);
  padding:8px 16px; border-radius:3px; font-size:15px; letter-spacing:1.2px;
}
.tag-red { color:#f87171; font-weight:700; }
.tag-blue { color:#38bdf8; font-weight:700; }
.tag-amber { color:#fbbf24; font-weight:700; }
.crosshair {
  position:absolute; left:50%; top:50%; width:42px; height:42px;
  transform:translate(-50%,-50%); opacity:0.32;
}
.crosshair:before, .crosshair:after {
  content:""; position:absolute; background:#94a3b8;
}
.crosshair:before { left:20px; top:0; width:2px; height:42px; }
.crosshair:after { top:20px; left:0; height:2px; width:42px; }
.safe-frame {
  position:absolute; left:96px; right:96px; top:76px; bottom:76px;
  border:1px dashed rgba(148,163,184,0.20);
}
</style></head><body>
<canvas id="gl" width="1920" height="1080"></canvas>
<div class="safe-frame"></div>
<div class="crosshair"></div>
<div id="hud">
  <div class="topbar">
    <div><span class="tag-amber">PREVIS PV-05</span> · 3D WHITEBOX (1:1 METERS) · PIONEER 32m + APOCALYPSE 11m + TWINBLADE 22m vs NAGINATA 76m</div>
    <div id="phaseLbl" class="tag-blue">PHASE: TRANSPORT CRUISE</div>
  </div>
  <div class="botbar">
    <div id="camLbl">CAM: 35mm ANAMORPHIC · ALT 14.0m · TRACKING</div>
    <div id="physLbl">TURRET YAW: 0.0° · CABLE SWING: 0.0° · DOWNWASH: Ø40m</div>
    <div id="tcLbl">00:00.00 · F000/120 · 24fps</div>
  </div>
</div>
<script>
const canvas = document.getElementById('gl');
const gl = canvas.getContext('webgl2', { antialias: true, preserveDrawingBuffer: true });
if (!gl) throw new Error('WebGL2 unavailable');

// --- Minimal Matrix Math ---
function mat4Ident() { const m = new Float32Array(16); m[0]=m[5]=m[10]=m[15]=1; return m; }
function mat4Mul(a, b) {
  const o = new Float32Array(16);
  for (let c=0;c<4;c++) for (let r=0;r<4;r++)
    o[c*4+r] = a[0*4+r]*b[c*4+0] + a[1*4+r]*b[c*4+1] + a[2*4+r]*b[c*4+2] + a[3*4+r]*b[c*4+3];
  return o;
}
function mat4Trans(x,y,z){ const m=mat4Ident(); m[12]=x; m[13]=y; m[14]=z; return m; }
function mat4Scale(x,y,z){ const m=mat4Ident(); m[0]=x; m[5]=y; m[10]=z; return m; }
function mat4RotX(a){ const m=mat4Ident(), c=Math.cos(a), s=Math.sin(a); m[5]=c; m[6]=s; m[9]=-s; m[10]=c; return m; }
function mat4RotY(a){ const m=mat4Ident(), c=Math.cos(a), s=Math.sin(a); m[0]=c; m[2]=-s; m[8]=s; m[10]=c; return m; }
function mat4RotZ(a){ const m=mat4Ident(), c=Math.cos(a), s=Math.sin(a); m[0]=c; m[1]=s; m[4]=-s; m[5]=c; return m; }
function mat4Persp(fovyDeg, aspect, near, far) {
  const f = 1 / Math.tan(fovyDeg * Math.PI / 360), nf = 1 / (near - far);
  const m = new Float32Array(16);
  m[0]=f/aspect; m[5]=f; m[10]=(far+near)*nf; m[11]=-1; m[14]=2*far*near*nf;
  return m;
}
function mat4LookAt(eye, tgt, up) {
  let zx=eye[0]-tgt[0], zy=eye[1]-tgt[1], zz=eye[2]-tgt[2];
  let zl=Math.hypot(zx,zy,zz); zx/=zl; zy/=zl; zz/=zl;
  let xx=up[1]*zz-up[2]*zy, xy=up[2]*zx-up[0]*zz, xz=up[0]*zy-up[1]*zx;
  let xl=Math.hypot(xx,xy,xz); xx/=xl; xy/=xl; xz/=xl;
  let yx=zy*xz-zz*xy, yy=zz*xx-zx*xz, yz=zx*xy-zy*xx;
  const m = mat4Ident();
  m[0]=xx; m[4]=xy; m[8]=xz; m[12]=-(xx*eye[0]+xy*eye[1]+xz*eye[2]);
  m[1]=yx; m[5]=yy; m[9]=yz; m[13]=-(yx*eye[0]+yy*eye[1]+yz*eye[2]);
  m[2]=zx; m[6]=zy; m[10]=zz; m[14]=-(zx*eye[0]+zy*eye[1]+zz*eye[2]);
  return m;
}

// --- Shaders: Blender Workbench-style Clay Gray + Rim + Subtle Wire ---
const vsSrc = \`#version 300 es
layout(location=0) in vec3 aPos;
layout(location=1) in vec3 aNorm;
uniform mat4 uVP;
uniform mat4 uModel;
out vec3 vNorm;
out vec3 vWorld;
void main() {
  vec4 w = uModel * vec4(aPos, 1.0);
  vWorld = w.xyz;
  vNorm = normalize(mat3(uModel) * aNorm);
  gl_Position = uVP * w;
}\`;

const fsSrc = \`#version 300 es
precision highp float;
in vec3 vNorm;
in vec3 vWorld;
uniform vec3 uColor;
uniform vec3 uEye;
uniform float uEmissive;
uniform float uAlpha;
out vec4 fragColor;
void main() {
  vec3 N = normalize(vNorm);
  vec3 L1 = normalize(vec3(-0.45, 0.85, 0.55));
  vec3 L2 = normalize(vec3(0.7, 0.35, -0.6));
  vec3 V = normalize(uEye - vWorld);
  float d1 = max(dot(N, L1), 0.0);
  float d2 = max(dot(N, L2), 0.0);
  float rim = pow(1.0 - max(dot(N, V), 0.0), 3.0);
  vec3 col = uColor * (0.28 + 0.62 * d1 + 0.22 * d2) + vec3(0.45, 0.62, 0.85) * rim * 0.28;
  col = mix(col, uColor * 1.4, uEmissive);
  // Subtle storm distance fog
  float dist = length(vWorld - uEye);
  float fog = clamp((dist - 120.0) / 520.0, 0.0, 0.82);
  vec3 fogCol = vec3(0.08, 0.12, 0.17);
  col = mix(col, fogCol, fog);
  fragColor = vec4(col, uAlpha);
}\`;

function compile(type, src) {
  const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
  if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
  return s;
}
const prog = gl.createProgram();
gl.attachShader(prog, compile(gl.VERTEX_SHADER, vsSrc));
gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, fsSrc));
gl.linkProgram(prog);
const uVP = gl.getUniformLocation(prog, 'uVP');
const uModel = gl.getUniformLocation(prog, 'uModel');
const uColor = gl.getUniformLocation(prog, 'uColor');
const uEye = gl.getUniformLocation(prog, 'uEye');
const uEmissive = gl.getUniformLocation(prog, 'uEmissive');
const uAlpha = gl.getUniformLocation(prog, 'uAlpha');

// --- Geometry Builders (Box, Cylinder, Ring, Ocean Grid) ---
function createMesh(verts, norms, idx, mode=gl.TRIANGLES) {
  const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
  const vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(verts), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  const nb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, nb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(norms), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 0, 0);
  const ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(idx), gl.STATIC_DRAW);
  return { vao, count: idx.length, mode };
}

function makeBox() {
  const faces = [
    [[0,0,1],  [-.5,-.5,.5],[.5,-.5,.5],[.5,.5,.5],[-.5,.5,.5]],
    [[0,0,-1], [.5,-.5,-.5],[-.5,-.5,-.5],[-.5,.5,-.5],[.5,.5,-.5]],
    [[1,0,0],  [.5,-.5,.5],[.5,-.5,-.5],[.5,.5,-.5],[.5,.5,.5]],
    [[-1,0,0], [-.5,-.5,-.5],[-.5,-.5,.5],[-.5,.5,.5],[-.5,.5,-.5]],
    [[0,1,0],  [-.5,.5,.5],[.5,.5,.5],[.5,.5,-.5],[-.5,.5,-.5]],
    [[0,-1,0], [-.5,-.5,-.5],[.5,-.5,-.5],[.5,-.5,.5],[-.5,-.5,.5]],
  ];
  const v=[], n=[], idx=[];
  faces.forEach((f, fi) => {
    const [nm, p0,p1,p2,p3] = f;
    [p0,p1,p2,p3].forEach(p => { v.push(...p); n.push(...nm); });
    const o = fi*4; idx.push(o,o+1,o+2, o,o+2,o+3);
  });
  return createMesh(v, n, idx);
}

function makeCyl(segs=20) {
  const v=[], n=[], idx=[];
  for (let i=0;i<=segs;i++) {
    const a = i/segs * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a);
    v.push(ca*0.5, -0.5, sa*0.5, ca*0.5, 0.5, sa*0.5);
    n.push(ca, 0, sa, ca, 0, sa);
  }
  for (let i=0;i<segs;i++) {
    const o = i*2; idx.push(o,o+1,o+3, o,o+3,o+2);
  }
  // top & bottom caps
  const tc = v.length/3; v.push(0,0.5,0); n.push(0,1,0);
  for (let i=0;i<=segs;i++) { const a=i/segs*Math.PI*2; v.push(Math.cos(a)*0.5,0.5,Math.sin(a)*0.5); n.push(0,1,0); }
  for (let i=0;i<segs;i++) idx.push(tc, tc+1+i+1, tc+1+i);
  const bc = v.length/3; v.push(0,-0.5,0); n.push(0,-1,0);
  for (let i=0;i<=segs;i++) { const a=i/segs*Math.PI*2; v.push(Math.cos(a)*0.5,-0.5,Math.sin(a)*0.5); n.push(0,-1,0); }
  for (let i=0;i<segs;i++) idx.push(bc, bc+1+i, bc+1+i+1);
  return createMesh(v, n, idx);
}

function makeOceanLines() {
  const v=[], n=[], idx=[];
  let c = 0;
  for (let x=-280; x<=360; x+=10) {
    v.push(x, 0, -240, x, 0, 240); n.push(0,1,0, 0,1,0); idx.push(c++, c++);
  }
  for (let z=-240; z<=240; z+=10) {
    v.push(-280, 0, z, 360, 0, z); n.push(0,1,0, 0,1,0); idx.push(c++, c++);
  }
  return createMesh(v, n, idx, gl.LINES);
}

function makeCircleRing(segs=48) {
  const v=[], n=[], idx=[];
  for (let i=0;i<=segs;i++) {
    const a = i/segs * Math.PI * 2;
    v.push(Math.cos(a)*0.5, 0, Math.sin(a)*0.5);
    v.push(Math.cos(a)*0.42, 0, Math.sin(a)*0.42);
    n.push(0,1,0, 0,1,0);
  }
  for (let i=0;i<segs;i++) {
    const o=i*2; idx.push(o,o+1,o+3, o,o+3,o+2);
  }
  return createMesh(v, n, idx);
}

const BOX = makeBox();
const CYL = makeCyl(20);
const GRID = makeOceanLines();
const RING = makeCircleRing(48);

function draw(mesh, M, color, emissive=0.0, alpha=1.0) {
  gl.uniformMatrix4fv(uModel, false, M);
  gl.uniform3fv(uColor, color);
  gl.uniform1f(uEmissive, emissive);
  gl.uniform1f(uAlpha, alpha);
  gl.bindVertexArray(mesh.vao);
  gl.drawElements(mesh.mode, mesh.count, gl.UNSIGNED_SHORT, 0);
}

function drawCable(p1, p2, radius, col) {
  const dx=p2[0]-p1[0], dy=p2[1]-p1[1], dz=p2[2]-p1[2];
  const len = Math.hypot(dx,dy,dz);
  const mx=(p1[0]+p2[0])/2, my=(p1[1]+p2[1])/2, mz=(p1[2]+p2[2])/2;
  // align Y axis with (dx,dy,dz)
  const yaw = Math.atan2(dx, dz);
  const pitch = Math.acos(Math.max(-1, Math.min(1, dy/len)));
  let M = mat4Trans(mx, my, mz);
  M = mat4Mul(M, mat4RotY(yaw));
  M = mat4Mul(M, mat4RotX(pitch));
  M = mat4Mul(M, mat4Scale(radius*2, len, radius*2));
  draw(CYL, M, col, 0.15);
}

function smoothstep(a, b, x) {
  const t = Math.max(0, Math.min(1, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
}

// --- Render Scene at Time t in [0, 5.0] ---
window.renderAt = function(t, frameIdx) {
  gl.viewport(0, 0, 1920, 1080);
  gl.clearColor(0.075, 0.11, 0.16, 1.0);
  gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.enable(gl.DEPTH_TEST);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  gl.useProgram(prog);

  // Key choreography phases (0..5s):
  // 0.0-1.1s: Pure transport flight left->right, turret locked forward (0 deg)
  // 1.1-2.5s: Intercepted by Naginata below-right! Turret violently slews +75 deg right-down
  // 2.65s:    TWIN 125mm MAIN CANNONS FIRE! Explosive shockwave ring + 15 deg recoil swing!
  // 2.65-5.0s: Damped pendulum swing + camera pushes around hero silhouette
  const turretYawDeg = 34.0 * smoothstep(1.05, 2.45, t);
  const turretPitchDeg = -13.0 * smoothstep(1.2, 2.5, t);
  let swingDeg = 0.0;
  let flash = 0.0;
  if (t >= 2.62) {
    const dt = t - 2.62;
    swingDeg = 16.5 * Math.exp(-dt * 1.15) * Math.sin(dt * 4.2);
    flash = Math.exp(-dt * 8.5);
  }
  const hoverBob = Math.sin(t * 2.4) * 0.45;
  const pioX = -10.0 + t * 4.8;
  const pioY = 26.5 + hoverBob;
  const pioZ = 0.0;
  const pioPitch = -0.05 + (t > 2.62 ? -0.04 * Math.exp(-(t-2.62)*2.0) : 0.0);

  // Camera: 28mm Anamorphic low-angle hero tracking shot framing ENTIRE 32m Pioneer + 11m Tank + Ø40m downwash + 76m Naginata!
  const camX = pioX - 28.0 + smoothstep(0, 5.0, t) * 14.0;
  const camY = 12.5 + smoothstep(0, 5.0, t) * 4.0 + (flash > 0.2 ? Math.sin(t*90)*0.45*flash : 0);
  const camZ = 56.0 - smoothstep(0, 5.0, t) * 8.0;
  const tgtX = pioX + 14.0 + smoothstep(1.5, 4.0, t) * 6.0;
  const tgtY = 18.0;
  const tgtZ = -4.0;
  const eye = [camX, camY, camZ];
  const P = mat4Persp(44.0, 1920/1080, 0.5, 1200.0); // ~28mm cinematic wide-hero vertical FOV
  const V = mat4LookAt(eye, [tgtX, tgtY, tgtZ], [0,1,0]);
  const VP = mat4Mul(P, V);
  gl.uniformMatrix4fv(uVP, false, VP);
  gl.uniform3fv(uEye, eye);

  // 1. Ocean Surface Plane + 10m Scale Grid + 40m Downwash Spray Rings
  draw(BOX, mat4Mul(mat4Trans(40, -0.3, 0), mat4Scale(720, 0.4, 520)), [0.11, 0.17, 0.24], 0.0, 1.0);
  draw(GRID, mat4Trans(0, 0.02, 0), [0.24, 0.36, 0.48], 0.25, 0.55);
  for (let k=0;k<3;k++) {
    const rScale = 16 + ((t * 14 + k * 11) % 32);
    const al = Math.max(0.08, 0.65 - (rScale - 16)/42);
    draw(RING, mat4Mul(mat4Trans(pioX, 0.15 + k*0.03, pioZ), mat4Scale(rScale, 1, rScale)), [0.78, 0.90, 0.98], 0.6, al);
  }

  // 2. PIONEER QUAD-DUCTED TRANSPORT HELICOPTER (32m span x 28m long x 9m tall)
  const CLAY_SOV = [0.64, 0.67, 0.62];
  const CLAY_DARK = [0.36, 0.40, 0.42];
  const RED_ACC = [0.78, 0.24, 0.22];
  let M_pio = mat4Mul(mat4Trans(pioX, pioY, pioZ), mat4RotZ(pioPitch));
  // Main fuselage (28m x 5.2m x 5.8m)
  draw(BOX, mat4Mul(M_pio, mat4Scale(26.0, 4.8, 5.4)), CLAY_SOV);
  // Armored nose cockpit
  draw(BOX, mat4Mul(M_pio, mat4Mul(mat4Trans(13.5, -0.6, 0), mat4Mul(mat4RotZ(-0.22), mat4Scale(5.5, 3.6, 4.2)))), CLAY_DARK);
  // Red star top beacon plate
  draw(BOX, mat4Mul(M_pio, mat4Mul(mat4Trans(2.0, 2.7, 0), mat4Scale(5.0, 0.6, 4.0))), RED_ACC, 0.15);
  // Tail boom & vertical fin
  draw(BOX, mat4Mul(M_pio, mat4Mul(mat4Trans(-14.5, 2.2, 0), mat4Scale(4.5, 5.2, 1.0))), CLAY_SOV);
  // Forward & Aft Stub Wings (total span 32m across Z = -16..+16)
  draw(BOX, mat4Mul(M_pio, mat4Mul(mat4Trans(5.5, 0.8, 0), mat4Scale(4.2, 1.4, 24.0))), CLAY_SOV);
  draw(BOX, mat4Mul(M_pio, mat4Mul(mat4Trans(-7.5, 1.2, 0), mat4Scale(4.2, 1.4, 25.5))), CLAY_SOV);
  // Four Giant Cylindrical Ducted Rotor Nacelles (Ø6.4m x 4.5m)
  const ducts = [[5.5, 0.8, 12.8], [5.5, 0.8, -12.8], [-7.5, 1.2, 13.5], [-7.5, 1.2, -13.5]];
  for (const [dx, dy, dz] of ducts) {
    const md = mat4Mul(M_pio, mat4Trans(dx, dy, dz));
    draw(CYL, mat4Mul(md, mat4Scale(6.4, 4.2, 6.4)), CLAY_DARK);
    // spinning rotor disc
    draw(CYL, mat4Mul(md, mat4Mul(mat4Trans(0, 2.2, 0), mat4Scale(5.8, 0.18, 5.8))), [0.75, 0.86, 0.96], 0.4, 0.45);
  }

  // 3. SUSPENDED APOCALYPSE TANK (11.0m long x 6.8m wide x 4.8m tall) — 9m cables below belly
  const cableLen = 9.5;
  const swingRad = -swingDeg * Math.PI / 180;
  const pivotX = pioX + 1.0, pivotY = pioY - 2.4, pivotZ = pioZ;
  const tankX = pivotX + Math.sin(swingRad) * cableLen;
  const tankY = pivotY - Math.cos(swingRad) * cableLen;
  const tankZ = pivotZ;
  let M_tank = mat4Mul(mat4Trans(tankX, tankY, tankZ), mat4RotZ(swingRad * 0.85));

  // Four taut steel hoist cables from Pioneer belly to Apocalypse hull corners
  const cOffs = [[3.8, 2.4], [3.8, -2.4], [-3.8, 2.4], [-3.8, -2.4]];
  for (const [cx, cz] of cOffs) {
    drawCable([pivotX + cx*1.15, pivotY, pivotZ + cz*1.1], [tankX + cx, tankY + 1.6, tankZ + cz], 0.16, [0.92, 0.72, 0.32]);
  }
  // Apocalypse 4-track pods (iconic quad tracks)
  for (const sx of [-3.4, 3.4]) for (const sz of [-2.7, 2.7]) {
    draw(BOX, mat4Mul(M_tank, mat4Mul(mat4Trans(sx, -1.2, sz), mat4Scale(4.6, 2.0, 1.5))), CLAY_DARK);
  }
  // Heavy hull
  draw(BOX, mat4Mul(M_tank, mat4Scale(10.8, 2.2, 5.4)), CLAY_SOV);
  // Independent Rotating Heavy Turret (+75 deg slew toward right-front Naginata!)
  let M_tur = mat4Mul(M_tank, mat4Mul(mat4Trans(-0.4, 1.8, 0), mat4RotY(-turretYawDeg * Math.PI / 180)));
  draw(BOX, mat4Mul(M_tur, mat4Scale(5.6, 2.0, 4.4)), CLAY_SOV);
  draw(BOX, mat4Mul(M_tur, mat4Mul(mat4Trans(0, 1.1, 0), mat4Scale(2.8, 0.5, 2.4))), RED_ACC, 0.15);
  // Twin 125mm Long Main Cannon Barrels (8.5m length, pitched down toward enemy ship)
  let M_gun = mat4Mul(M_tur, mat4RotZ(turretPitchDeg * Math.PI / 180));
  const recoilBack = flash * 1.1;
  for (const bz of [-0.95, 0.95]) {
    draw(CYL, mat4Mul(M_gun, mat4Mul(mat4Trans(5.4 - recoilBack, 0.1, bz), mat4Mul(mat4RotZ(Math.PI/2), mat4Scale(0.68, 7.6, 0.68)))), [0.82, 0.85, 0.88]);
  }
  // Twin Cannon Muzzle Blast & Shockwave Ring on Firing!
  if (flash > 0.04) {
    const fScale = 1.0 + (1.0 - flash) * 9.5;
    draw(CYL, mat4Mul(M_gun, mat4Mul(mat4Trans(10.5, 0.1, 0), mat4Mul(mat4RotZ(Math.PI/2), mat4Scale(4.2*flash+1.8, 5.5, 4.2*flash+1.8)))), [1.0, 0.62, 0.18], 1.0, Math.min(0.95, flash*1.4));
    draw(RING, mat4Mul(M_gun, mat4Mul(mat4Trans(11.5, 0.1, 0), mat4Mul(mat4RotZ(Math.PI/2), mat4Scale(fScale*2.2, 1, fScale*2.2)))), [1.0, 0.88, 0.55], 1.0, flash*0.9);
  }

  // 4. TWO ESCORT TWINBLADES (22m long) flanking left-rear for scale hierarchy
  for (const [ex, ey, ez] of [[pioX - 28, 30 + Math.cos(t*2)*0.8, -26], [pioX - 18, 22 + Math.sin(t*2.7)*0.6, -40]]) {
    const mt = mat4Mul(mat4Trans(ex, ey, ez), mat4RotZ(-0.12));
    draw(BOX, mat4Mul(mt, mat4Scale(18.0, 3.8, 3.6)), CLAY_SOV);
    draw(BOX, mat4Mul(mt, mat4Mul(mat4Trans(1.0, -0.4, 0), mat4Scale(3.2, 0.8, 12.0))), RED_ACC);
    draw(CYL, mat4Mul(mt, mat4Mul(mat4Trans(1.0, 3.2, 0), mat4Scale(18.0, 0.2, 18.0))), [0.75, 0.85, 0.95], 0.35, 0.35);
  }

  // 5. TARGET: EMPIRE NAGINATA CRUISER (76m long x 18m wide x 22m tall) down-right in stormy sea
  const nagX = 115.0 - t * 4.5, nagZ = -58.0;
  let M_nag = mat4Mul(mat4Trans(nagX, 3.5, nagZ), mat4RotY(0.28));
  const CLAY_EMP = [0.82, 0.84, 0.88];
  const EMP_RED = [0.85, 0.22, 0.24];
  // Main 76m sleek hull
  draw(BOX, mat4Mul(M_nag, mat4Scale(76.0, 7.0, 15.0)), CLAY_EMP);
  // Razor blade bow
  draw(BOX, mat4Mul(M_nag, mat4Mul(mat4Trans(-42.0, 1.0, 0), mat4Mul(mat4RotZ(0.22), mat4Scale(16.0, 5.0, 6.0)))), EMP_RED);
  // Iconic tall swept samurai-fin superstructure (22m tall)
  draw(BOX, mat4Mul(M_nag, mat4Mul(mat4Trans(8.0, 11.0, 0), mat4Scale(18.0, 15.0, 8.5))), CLAY_EMP);
  draw(BOX, mat4Mul(M_nag, mat4Mul(mat4Trans(12.0, 17.5, 0), mat4Scale(6.0, 7.0, 3.0))), EMP_RED);
  // Impact shell hit on Naginata at t >= 3.3s!
  if (t >= 3.25) {
    const hdt = t - 3.25;
    const hFlash = Math.exp(-hdt * 2.5);
    const hSize = 8.0 + (1.0 - hFlash) * 28.0;
    draw(CYL, mat4Mul(M_nag, mat4Mul(mat4Trans(-8, 12, 0), mat4Scale(hSize, hSize*1.6, hSize))), [1.0, 0.50, 0.15], 1.0, hFlash * 0.92);
  }

  // Update HUD Telemetry
  let phase = '1/3 TRANSPORT APPROACH (TURRET LOCKED)';
  let pCls = 'tag-blue';
  if (t >= 1.05 && t < 2.62) { phase = '2/3 INTERCEPTED — MID-AIR TURRET SLEW TO +34° TARGET LOCK!'; pCls = 'tag-amber'; }
  else if (t >= 2.62) { phase = '3/3 TWIN 125mm MID-AIR SALVO + 15° RECOIL SWING!'; pCls = 'tag-red'; }
  const pEl = document.getElementById('phaseLbl');
  pEl.textContent = phase; pEl.className = pCls;
  document.getElementById('camLbl').textContent = \`CAM: 28mm ANAMORPHIC · POS(\${camX.toFixed(1)}, \${camY.toFixed(1)}, \${camZ.toFixed(1)})m · 1:1 TRUE SCALE\`;
  document.getElementById('physLbl').textContent = \`TURRET YAW: +\${turretYawDeg.toFixed(1)}° · PITCH: \${turretPitchDeg.toFixed(1)}° · RECOIL SWING: \${swingDeg.toFixed(1)}°\`;
  document.getElementById('tcLbl').textContent = \`00:0\${t.toFixed(2)} · F\${String(frameIdx).padStart(3,'0')}/120 · 24fps\`;
};
window.renderAt(0, 0);
</script></body></html>`;

fs.writeFileSync(HTML_PATH, html, 'utf8');

// Launch single Chrome Headless with CDP on free port
const port = 9237;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new',
  '--use-gl=angle',
  '--use-angle=metal',
  '--enable-webgl',
  '--ignore-gpu-blocklist',
  '--hide-scrollbars',
  '--window-size=1920,1080',
  `--remote-debugging-port=${port}`,
  'about:blank',
], { stdio: 'ignore' });

async function waitForCDP() {
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      const list = await res.json();
      const page = list.find(t => t.type === 'page');
      if (page?.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise(r => setTimeout(r, 150));
  }
  throw new Error('Chrome CDP timeout');
}

let ws;
try {
  const wsUrl = await waitForCDP();
  ws = new WebSocket(wsUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });

  let seq = 1;
  const pending = new Map();
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const { res, rej } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) rej(new Error(msg.error.message));
      else res(msg.result);
    }
  };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const id = seq++;
    pending.set(id, { res, rej });
    ws.send(JSON.stringify({ id, method, params }));
  });

  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `file://${HTML_PATH}` });
  await new Promise(r => setTimeout(r, 700));

  const FPS = 24, TOTAL = 120;
  for (let f = 0; f < TOTAL; f++) {
    const t = f / FPS;
    await send('Runtime.evaluate', { expression: `window.renderAt(${t.toFixed(4)}, ${f});` });
    const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
    fs.writeFileSync(path.join(FRAMES_DIR, `f_${String(f).padStart(4, '0')}.jpg`), Buffer.from(data, 'base64'));
  }
  console.log(`CAPTURED ${TOTAL} 1080p WEBGL PREVIS FRAMES`);
} finally {
  try { ws?.close(); } catch {}
  chrome.kill('SIGTERM');
}

// Assemble 24fps 1080p MP4
execFileSync('ffmpeg', [
  '-y', '-framerate', '24',
  '-i', path.join(FRAMES_DIR, 'f_%04d.jpg'),
  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart',
  MP4_PATH,
], { stdio: 'pipe' });

// Build 2x2 Keyframe Review Sheet (t=0.2s, 1.8s, 2.67s firing, 3.4s recoil+impact)
const picks = ['f_0005.jpg', 'f_0044.jpg', 'f_0064.jpg', 'f_0082.jpg'];
execFileSync('ffmpeg', [
  '-y',
  '-i', path.join(FRAMES_DIR, picks[0]),
  '-i', path.join(FRAMES_DIR, picks[1]),
  '-i', path.join(FRAMES_DIR, picks[2]),
  '-i', path.join(FRAMES_DIR, picks[3]),
  '-filter_complex',
  '[0:v]scale=960:540[a];[1:v]scale=960:540[b];[2:v]scale=960:540[c];[3:v]scale=960:540[d];[a][b][c][d]xstack=inputs=4:layout=0_0|960_0|0_540|960_540[out]',
  '-map', '[out]', '-q:v', '2', '-frames:v', '1', SHEET_PATH,
], { stdio: 'pipe' });
console.log('RENDERED PREVIS MP4 & KEYFRAME SHEET:', MP4_PATH, SHEET_PATH);
