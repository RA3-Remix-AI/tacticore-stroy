/**
 * High-Detail 1:1 Meter-Scale 3D Previs Library (The Third Floor / ILM Style)
 * Animated Vertex Storm Ocean + 15 Multi-Part RA3/Remix 0.37 Whitebox Assets + Living Battlefield VFX
 */
window.Previs3D = (function() {
  // --- Matrix Math ---
  function ident() { const m = new Float32Array(16); m[0]=m[5]=m[10]=m[15]=1; return m; }
  function mul(a, b) {
    const o = new Float32Array(16);
    for (let c=0;c<4;c++) for (let r=0;r<4;r++)
      o[c*4+r] = a[r]*b[c*4] + a[4+r]*b[c*4+1] + a[8+r]*b[c*4+2] + a[12+r]*b[c*4+3];
    return o;
  }
  function T(x,y,z){ const m=ident(); m[12]=x; m[13]=y; m[14]=z; return m; }
  function S(x,y,z){ const m=ident(); m[0]=x; m[5]=y; m[10]=z; return m; }
  function RX(a){ const m=ident(), c=Math.cos(a), s=Math.sin(a); m[5]=c; m[6]=s; m[9]=-s; m[10]=c; return m; }
  function RY(a){ const m=ident(), c=Math.cos(a), s=Math.sin(a); m[0]=c; m[2]=-s; m[8]=s; m[10]=c; return m; }
  function RZ(a){ const m=ident(), c=Math.cos(a), s=Math.sin(a); m[0]=c; m[1]=s; m[4]=-s; m[5]=c; return m; }
  function persp(fovyDeg, aspect, near, far) {
    const f = 1 / Math.tan(fovyDeg * Math.PI / 360), nf = 1 / (near - far);
    const m = new Float32Array(16);
    m[0]=f/aspect; m[5]=f; m[10]=(far+near)*nf; m[11]=-1; m[14]=2*far*near*nf;
    return m;
  }
  function lookAt(eye, tgt, up) {
    let zx=eye[0]-tgt[0], zy=eye[1]-tgt[1], zz=eye[2]-tgt[2];
    let zl=Math.hypot(zx,zy,zz)||1; zx/=zl; zy/=zl; zz/=zl;
    let xx=up[1]*zz-up[2]*zy, xy=up[2]*zx-up[0]*zz, xz=up[0]*zy-up[1]*zx;
    let xl=Math.hypot(xx,xy,xz)||1; xx/=xl; xy/=xl; xz/=xl;
    let yx=zy*xz-zz*xy, yy=zz*xx-zx*xz, yz=zx*xy-zy*xx;
    const m = ident();
    m[0]=xx; m[4]=xy; m[8]=xz; m[12]=-(xx*eye[0]+xy*eye[1]+xz*eye[2]);
    m[1]=yx; m[5]=yy; m[9]=yz; m[13]=-(yx*eye[0]+yy*eye[1]+yz*eye[2]);
    m[2]=zx; m[6]=zy; m[10]=zz; m[14]=-(zx*eye[0]+zy*eye[1]+zz*eye[2]);
    return m;
  }
  function ss(a, b, x) { const t = Math.max(0, Math.min(1, (x-a)/(b-a))); return t*t*(3-2*t); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function hash(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // --- WebGL2 Context & Shaders ---
  let gl, prog, oceanProg, u = {}, ou = {};
  let BOX, CYL, CONE, SPHERE, RING, OCEAN;

  function compile(type, src) {
    const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  }

  function createMesh(v, n, idx, mode) {
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    const vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
    const nb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, nb);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(n), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 0, 0);
    const ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
    const arr = v.length/3 > 65000 ? new Uint32Array(idx) : new Uint16Array(idx);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, arr, gl.STATIC_DRAW);
    return { vao, count: idx.length, mode: mode || gl.TRIANGLES, itype: v.length/3 > 65000 ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT };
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

  function makeCyl(segs=16) {
    const v=[], n=[], idx=[];
    for (let i=0;i<=segs;i++) {
      const a=i/segs*Math.PI*2, ca=Math.cos(a), sa=Math.sin(a);
      v.push(ca*.5,-.5,sa*.5, ca*.5,.5,sa*.5); n.push(ca,0,sa, ca,0,sa);
    }
    for (let i=0;i<segs;i++) { const o=i*2; idx.push(o,o+1,o+3, o,o+3,o+2); }
    const tc=v.length/3; v.push(0,.5,0); n.push(0,1,0);
    for (let i=0;i<=segs;i++) { const a=i/segs*Math.PI*2; v.push(Math.cos(a)*.5,.5,Math.sin(a)*.5); n.push(0,1,0); }
    for (let i=0;i<segs;i++) idx.push(tc, tc+1+i+1, tc+1+i);
    const bc=v.length/3; v.push(0,-.5,0); n.push(0,-1,0);
    for (let i=0;i<=segs;i++) { const a=i/segs*Math.PI*2; v.push(Math.cos(a)*.5,-.5,Math.sin(a)*.5); n.push(0,-1,0); }
    for (let i=0;i<segs;i++) idx.push(bc, bc+1+i, bc+1+i+1);
    return createMesh(v, n, idx);
  }

  function makeCone(segs=16) {
    const v=[], n=[], idx=[];
    for (let i=0;i<=segs;i++) {
      const a=i/segs*Math.PI*2, ca=Math.cos(a), sa=Math.sin(a);
      v.push(ca*.5,-.5,sa*.5, 0,.5,0);
      const nl=Math.hypot(ca, 0.5, sa);
      n.push(ca/nl, 0.5/nl, sa/nl, ca/nl, 0.5/nl, sa/nl);
    }
    for (let i=0;i<segs;i++) { const o=i*2; idx.push(o,o+1,o+2); }
    return createMesh(v, n, idx);
  }

  function makeSphere(lat=10, lon=14) {
    const v=[], n=[], idx=[];
    for (let y=0;y<=lat;y++) {
      const th=y/lat*Math.PI, st=Math.sin(th), ct=Math.cos(th);
      for (let x=0;x<=lon;x++) {
        const ph=x/lon*Math.PI*2, sp=Math.sin(ph), cp=Math.cos(ph);
        const nx=st*cp, ny=ct, nz=st*sp;
        v.push(nx*.5, ny*.5, nz*.5); n.push(nx, ny, nz);
      }
    }
    for (let y=0;y<lat;y++) for (let x=0;x<lon;x++) {
      const a=y*(lon+1)+x, b=a+lon+1;
      idx.push(a,b,a+1, b,b+1,a+1);
    }
    return createMesh(v, n, idx);
  }

  function makeRing(segs=40) {
    const v=[], n=[], idx=[];
    for (let i=0;i<=segs;i++) {
      const a=i/segs*Math.PI*2;
      v.push(Math.cos(a)*.5,0,Math.sin(a)*.5, Math.cos(a)*.40,0,Math.sin(a)*.40);
      n.push(0,1,0, 0,1,0);
    }
    for (let i=0;i<segs;i++) { const o=i*2; idx.push(o,o+1,o+3, o,o+3,o+2); }
    return createMesh(v, n, idx);
  }

  function makeOceanMesh(N=96, size=2400) {
    const v=[], n=[], idx=[];
    for (let z=0;z<=N;z++) for (let x=0;x<=N;x++) {
      v.push((x/N - 0.5)*size, 0, (z/N - 0.5)*size);
      n.push(0, 1, 0);
    }
    for (let z=0;z<N;z++) for (let x=0;x<N;x++) {
      const a=z*(N+1)+x, b=a+N+1;
      idx.push(a,b,a+1, b,b+1,a+1);
    }
    return createMesh(v, n, idx);
  }

  function init(canvas) {
    gl = canvas.getContext('webgl2', { antialias: true, preserveDrawingBuffer: true });
    if (!gl) throw new Error('WebGL2 unavailable');

    const vs = `#version 300 es
    layout(location=0) in vec3 aPos;
    layout(location=1) in vec3 aNorm;
    uniform mat4 uVP; uniform mat4 uModel;
    out vec3 vNorm; out vec3 vWorld;
    void main() {
      vec4 w = uModel * vec4(aPos, 1.0);
      vWorld = w.xyz; vNorm = normalize(mat3(uModel) * aNorm);
      gl_Position = uVP * w;
    }`;
    const fs = `#version 300 es
    precision highp float;
    in vec3 vNorm; in vec3 vWorld;
    uniform vec3 uColor; uniform vec3 uEye;
    uniform float uEmissive; uniform float uAlpha; uniform float uFogFar;
    out vec4 fragColor;
    void main() {
      vec3 N = normalize(vNorm);
      vec3 L1 = normalize(vec3(-0.35, 0.88, 0.45));
      vec3 L2 = normalize(vec3(0.75, 0.30, -0.55));
      vec3 V = normalize(uEye - vWorld);
      float d1 = max(dot(N, L1), 0.0);
      float d2 = max(dot(N, L2), 0.0);
      float spec = pow(max(dot(reflect(-L1, N), V), 0.0), 22.0) * 0.25;
      float rim = pow(1.0 - max(dot(N, V), 0.0), 2.8);
      vec3 col = uColor * (0.24 + 0.68*d1 + 0.20*d2) + vec3(0.55,0.72,0.92)*rim*0.30 + vec3(spec);
      col = mix(col, uColor * 1.45, uEmissive);
      float dist = length(vWorld - uEye);
      float fog = clamp((dist - 160.0) / uFogFar, 0.0, 0.86);
      vec3 fogCol = vec3(0.065, 0.095, 0.135);
      col = mix(col, fogCol, fog);
      fragColor = vec4(col, uAlpha);
    }`;
    prog = gl.createProgram();
    gl.attachShader(prog, compile(gl.VERTEX_SHADER, vs));
    gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(prog);
    ['uVP','uModel','uColor','uEye','uEmissive','uAlpha','uFogFar'].forEach(k => u[k] = gl.getUniformLocation(prog, k));

    // Storm Ocean Shader with Real Animated Swells + 20m Scale Grid + Whitecap Crests
    const ovs = `#version 300 es
    layout(location=0) in vec3 aPos;
    uniform mat4 uVP; uniform float uTime; uniform vec3 uCenter;
    out vec3 vWorld; out float vWave; out vec3 vNorm;
    float waveH(vec2 p, float t) {
      return sin(p.x*0.045 + t*1.9)*1.35 + cos(p.y*0.038 - t*1.5)*1.10
           + sin((p.x+p.y)*0.085 + t*2.8)*0.65 + cos((p.x-p.y)*0.13 - t*3.1)*0.32;
    }
    void main() {
      vec3 wp = aPos + vec3(uCenter.x, 0.0, uCenter.z);
      float h = waveH(wp.xz, uTime);
      float hx = waveH(wp.xz + vec2(1.2, 0.0), uTime) - h;
      float hz = waveH(wp.xz + vec2(0.0, 1.2), uTime) - h;
      vNorm = normalize(vec3(-hx, 1.2, -hz));
      wp.y = h; vWorld = wp; vWave = h;
      gl_Position = uVP * vec4(wp, 1.0);
    }`;
    const ofs = `#version 300 es
    precision highp float;
    in vec3 vWorld; in float vWave; in vec3 vNorm;
    uniform vec3 uEye; uniform float uFogFar; uniform float uUnderwater;
    out vec4 fragColor;
    void main() {
      vec3 N = normalize(vNorm);
      vec3 L = normalize(vec3(-0.35, 0.88, 0.45));
      vec3 V = normalize(uEye - vWorld);
      float diff = max(dot(N, L), 0.0);
      float fres = pow(1.0 - max(dot(N, V), 0.0), 3.2);
      vec3 base = mix(vec3(0.05, 0.09, 0.14), vec3(0.11, 0.18, 0.26), diff);
      // Whitecaps on storm wave peaks
      float crest = smoothstep(1.75, 2.75, vWave);
      base = mix(base, vec3(0.68, 0.80, 0.90), crest * 0.55);
      // Subtle 20m architectural scale grid
      vec2 g = abs(fract(vWorld.xz / 20.0 - 0.5) - 0.5) / (fwidth(vWorld.xz / 20.0) + 0.001);
      float line = 1.0 - min(min(g.x, g.y), 1.0);
      base += vec3(0.16, 0.30, 0.45) * line * 0.28;
      base += vec3(0.24, 0.36, 0.50) * fres * 0.38;
      float dist = length(vWorld - uEye);
      float fog = clamp((dist - 120.0) / uFogFar, 0.0, 0.90);
      vec3 fogCol = mix(vec3(0.065, 0.095, 0.135), vec3(0.03, 0.10, 0.15), uUnderwater);
      base = mix(base, fogCol, fog);
      fragColor = vec4(base, mix(1.0, 0.72, uUnderwater));
    }`;
    oceanProg = gl.createProgram();
    gl.attachShader(oceanProg, compile(gl.VERTEX_SHADER, ovs));
    gl.attachShader(oceanProg, compile(gl.FRAGMENT_SHADER, ofs));
    gl.linkProgram(oceanProg);
    ['uVP','uTime','uCenter','uEye','uFogFar','uUnderwater'].forEach(k => ou[k] = gl.getUniformLocation(oceanProg, k));

    BOX = makeBox(); CYL = makeCyl(16); CONE = makeCone(14); SPHERE = makeSphere(10,14); RING = makeRing(36); OCEAN = makeOceanMesh(96, 2200);
  }

  let curVP, curEye, curFogFar = 950;
  function beginFrame(eye, tgt, fovyDeg, t, fogFar=950, underwater=0.0, skyCol=[0.065,0.095,0.135]) {
    curEye = eye; curFogFar = fogFar;
    gl.viewport(0, 0, 1920, 1080);
    gl.clearColor(skyCol[0], skyCol[1], skyCol[2], 1.0);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    curVP = mul(persp(fovyDeg, 1920/1080, 0.8, 3500.0), lookAt(eye, tgt, [0,1,0]));

    // Draw Storm Ocean
    gl.useProgram(oceanProg);
    gl.uniformMatrix4fv(ou.uVP, false, curVP);
    gl.uniform1f(ou.uTime, t);
    gl.uniform3f(ou.uCenter, Math.round(eye[0]/40)*40, 0, Math.round(eye[2]/40)*40);
    gl.uniform3fv(ou.uEye, eye);
    gl.uniform1f(ou.uFogFar, fogFar);
    gl.uniform1f(ou.uUnderwater, underwater);
    gl.bindVertexArray(OCEAN.vao);
    gl.drawElements(OCEAN.mode, OCEAN.count, OCEAN.itype, 0);

    // Switch to solid whitebox program
    gl.useProgram(prog);
    gl.uniformMatrix4fv(u.uVP, false, curVP);
    gl.uniform3fv(u.uEye, eye);
    gl.uniform1f(u.uFogFar, fogFar);
  }

  function draw(mesh, M, color, em=0.0, al=1.0) {
    gl.uniformMatrix4fv(u.uModel, false, M);
    gl.uniform3fv(u.uColor, color);
    gl.uniform1f(u.uEmissive, em);
    gl.uniform1f(u.uAlpha, al);
    gl.bindVertexArray(mesh.vao);
    gl.drawElements(mesh.mode, mesh.count, mesh.itype, 0);
  }

  function seg(p1, p2, r, col, em=0.4, al=1.0) {
    const dx=p2[0]-p1[0], dy=p2[1]-p1[1], dz=p2[2]-p1[2];
    const len=Math.hypot(dx,dy,dz); if (len < 0.01) return;
    const yaw=Math.atan2(dx, dz), pitch=Math.acos(Math.max(-1, Math.min(1, dy/len)));
    let M = mul(T((p1[0]+p2[0])/2,(p1[1]+p2[1])/2,(p1[2]+p2[2])/2), mul(RY(yaw), mul(RX(pitch), S(r*2, len, r*2))));
    draw(CYL, M, col, em, al);
  }

  // Faction Clay Colors (Industrial Whitebox + Subtle Faction Identification)
  const C_SOV = [0.58, 0.62, 0.56], C_SOV_D = [0.34, 0.38, 0.36], C_SOV_R = [0.85, 0.24, 0.22];
  const C_ALL = [0.76, 0.80, 0.85], C_ALL_D = [0.38, 0.46, 0.54], C_ALL_B = [0.22, 0.62, 0.96];
  const C_EMP = [0.86, 0.86, 0.89], C_EMP_D = [0.34, 0.36, 0.40], C_EMP_R = [0.88, 0.22, 0.24];
  const C_CYAN = [0.35, 0.88, 1.0], C_FIRE = [1.0, 0.56, 0.16], C_WHITE = [0.95, 0.97, 1.0];

  // --- Wake Foam Trail Behind Warships ---
  function drawWake(M, length, width, alpha=0.38) {
    draw(BOX, mul(M, mul(T(-length*0.6, -1.2, 0), S(length, 0.4, width*0.7))), [0.78,0.88,0.96], 0.45, alpha);
    draw(BOX, mul(M, mul(T(-length*0.5, -1.1, width*0.42), mul(RY(0.14), S(length*0.9, 0.35, width*0.22)))), [0.85,0.92,0.98], 0.5, alpha*0.8);
    draw(BOX, mul(M, mul(T(-length*0.5, -1.1, -width*0.42), mul(RY(-0.14), S(length*0.9, 0.35, width*0.22)))), [0.85,0.92,0.98], 0.5, alpha*0.8);
  }

  // ================= 15 HIGH-DETAIL 1:1 METER ASSETS =================

  // 1. T4 Giga-Fortress Sea (240m diameter x 72m central tower)
  function drawGigaSea(M, firePulse=0) {
    draw(CYL, mul(M, S(96, 14, 96)), C_EMP);
    for (let i=0;i<6;i++) {
      const a = i * Math.PI / 3;
      const pm = mul(M, mul(RY(a), T(76, -1, 0)));
      draw(BOX, mul(pm, S(86, 12, 34)), C_EMP);
      draw(BOX, mul(pm, mul(T(26, 7, 0), S(24, 7, 20))), C_EMP_D);
      draw(BOX, mul(pm, mul(T(-16, 7, 0), S(18, 4, 16))), C_CYAN, 0.7 + firePulse*0.3);
      draw(BOX, mul(pm, mul(T(36, 3, 0), S(16, 4, 24))), C_EMP_R, 0.2);
    }
    // Central 72m Pagoda Spire
    draw(CYL, mul(M, mul(T(0, 22, 0), S(42, 32, 42))), C_EMP);
    draw(BOX, mul(M, mul(T(0, 46, 0), S(24, 22, 24))), C_EMP_D);
    draw(BOX, mul(M, mul(T(0, 62, 0), S(38, 5, 10))), C_EMP_R, 0.3);
    draw(BOX, mul(M, mul(T(0, 68, 0), S(8, 12, 8))), C_EMP);
  }

  // 2. T4 Giga-Fortress Air Head (110m wide x 105m tall, independent mechanical oni head)
  function drawGigaAir(M, charge=0) {
    draw(SPHERE, mul(M, S(104, 98, 92)), C_EMP);
    // Cheek & Brow Armor Plates
    draw(BOX, mul(M, mul(T(-34, 12, 36), mul(RY(0.45), S(48, 34, 24)))), C_EMP_D);
    draw(BOX, mul(M, mul(T(-34, 12, -36), mul(RY(-0.45), S(48, 34, 24)))), C_EMP_D);
    draw(BOX, mul(M, mul(T(-46, 26, 0), S(22, 12, 68))), C_EMP_R, 0.25);
    // Glowing Cyan Oni Eyes
    draw(BOX, mul(M, mul(T(-48, 14, 20), S(12, 8, 18))), C_CYAN, 0.95);
    draw(BOX, mul(M, mul(T(-48, 14, -20), S(12, 8, 18))), C_CYAN, 0.95);
    // Crown Horns & Pagoda Crest
    draw(BOX, mul(M, mul(T(-12, 58, 0), S(24, 26, 28))), C_EMP_D);
    draw(CONE, mul(M, mul(T(-32, 64, 24), mul(RX(-0.4), S(14, 34, 14)))), C_EMP_R, 0.2);
    draw(CONE, mul(M, mul(T(-32, 64, -24), mul(RX(0.4), S(14, 34, 14)))), C_EMP_R, 0.2);
    // Mouth Energy Cannon Cavity
    draw(CYL, mul(M, mul(T(-46, -22, 0), mul(RZ(Math.PI/2), S(32, 22, 32)))), C_EMP_D);
    draw(SPHERE, mul(M, mul(T(-50, -22, 0), S(20 + charge*18, 20 + charge*18, 20 + charge*18))), C_CYAN, 1.0, 0.85);
  }

  // 3. T4 Allied Zeus Warship (195m long x 105m span x 48m tall)
  function drawZeus(M, shieldAlpha=0, smoking=false, t=0) {
    // Iconic twin-prow elongated hull
    draw(BOX, mul(M, mul(T(38, 0, 14), S(115, 16, 18))), C_ALL);
    draw(BOX, mul(M, mul(T(38, 0, -14), S(115, 16, 18))), C_ALL);
    draw(BOX, mul(M, mul(T(-18, 2, 0), S(110, 22, 44))), C_ALL_D);
    // Central glowing proton ribs
    for (let i=-3;i<=4;i++) {
      draw(BOX, mul(M, mul(T(i*18, 11, 0), S(8, 3, 28))), C_CYAN, 0.85);
    }
    // Swept rear booster wings (105m span) + 4 huge thruster pods
    draw(BOX, mul(M, mul(T(-52, -2, 0), S(42, 10, 105))), C_ALL);
    for (const sz of [-44, -26, 26, 44]) {
      draw(CYL, mul(M, mul(T(-62, -6, sz), mul(RZ(Math.PI/2), S(16, 32, 16)))), C_ALL_D);
      draw(CYL, mul(M, mul(T(-82, -6, sz), mul(RZ(Math.PI/2), S(11, 16, 11)))), C_CYAN, 1.0, 0.75);
    }
    // Bridge & 4 proton turrets
    draw(BOX, mul(M, mul(T(-28, 22, 0), S(34, 18, 22))), C_ALL);
    draw(BOX, mul(M, mul(T(-28, 33, 0), S(14, 10, 14))), C_ALL_B, 0.5);
    if (shieldAlpha > 0.02) {
      draw(SPHERE, mul(M, S(225, 115, 140)), C_CYAN, 0.9, shieldAlpha);
    }
    if (smoking) {
      for (let k=0;k<6;k++) {
        const s = 14 + k*6;
        draw(SPHERE, mul(M, mul(T(-72 - k*18 - (t*25%18), 4 + k*5, 38), S(s, s, s))), [0.16,0.17,0.19], 0.0, 0.65 - k*0.08);
      }
    }
  }

  // 4. T4 Soviet Iron Fortress Sea Mode (155m long x 140m splayed legs x 24m above water, NO AA)
  function drawIronFortressSea(M, damage=0) {
    // Low-slung armored carapace (distinctly bare dome top = NO AA turrets!)
    draw(BOX, mul(M, S(92, 18, 56)), C_SOV);
    draw(SPHERE, mul(M, mul(T(-6, 12, 0), S(64, 20, 48))), C_SOV_D);
    draw(BOX, mul(M, mul(T(12, 15, 0), S(20, 4, 18))), C_SOV_R, 0.25);
    // Iconic 3 short recessed circular sea-mode front cannon muzzles + red multi-eye cluster
    for (const pz of [-11, 0, 11]) {
      draw(CYL, mul(M, mul(T(50, 2, pz), mul(RZ(Math.PI/2), S(9, 14, 9)))), C_SOV_D);
    }
    for (const ez of [-18, 18]) {
      draw(SPHERE, mul(M, mul(T(44, 8, ez), S(6, 6, 6))), [1.0, 0.22, 0.15], 0.9);
    }
    // 6 splayed articulated spider legs extending horizontally into water (140m total span)
    const legX = [-32, 0, 32];
    for (const side of [-1, 1]) {
      for (let i=0;i<3;i++) {
        const lx = legX[i];
        const lm = mul(M, mul(T(lx, -2, side*32), mul(RY(side*(0.28 - i*0.28)), RX(side*0.28))));
        draw(BOX, mul(lm, mul(T(0, 0, side*16), S(14, 10, 34))), C_SOV_D);
        draw(BOX, mul(lm, mul(T(0, -6, side*36), mul(RX(side*0.45), S(12, 9, 26)))), C_SOV_R);
      }
    }
    if (damage > 0.1) {
      draw(SPHERE, mul(M, mul(T(0, 18, 0), S(38*damage, 44*damage, 38*damage))), C_FIRE, 1.0, 0.85);
    }
  }

  // 5. Allied Aircraft Carrier (138m x 44m x 36m)
  function drawCarrier(M, wake=true) {
    if (wake) drawWake(M, 130, 42);
    draw(BOX, mul(M, S(138, 14, 34)), C_ALL_D);
    draw(BOX, mul(M, mul(T(0, 9, 0), S(136, 4, 44))), C_ALL);
    // Cyan catapult deck rails
    draw(BOX, mul(M, mul(T(12, 11.4, -7), S(95, 0.8, 3))), C_CYAN, 0.85);
    draw(BOX, mul(M, mul(T(12, 11.4, 5), S(95, 0.8, 3))), C_CYAN, 0.85);
    // Starboard dual island superstructure
    draw(BOX, mul(M, mul(T(-18, 20, 16), S(26, 20, 10))), C_ALL);
    draw(BOX, mul(M, mul(T(-18, 33, 16), S(8, 10, 6))), C_ALL_B, 0.5);
  }

  // 6. Empire Shogun Battleship (125m x 32m x 42m)
  function drawShogun(M, firing=0, shield=0, wake=true) {
    if (wake) drawWake(M, 120, 32);
    // Twin catamaran armored prow + glowing red ramming blade
    draw(BOX, mul(M, S(120, 12, 28)), C_EMP);
    draw(BOX, mul(M, mul(T(54, 1, 11), S(32, 9, 8))), C_EMP);
    draw(BOX, mul(M, mul(T(54, 1, -11), S(32, 9, 8))), C_EMP);
    draw(BOX, mul(M, mul(T(64, 0, 0), S(18, 6, 6))), C_EMP_R, 0.65);
    // Tiered Pagoda Superstructure (42m)
    draw(BOX, mul(M, mul(T(-14, 16, 0), S(32, 18, 18))), C_EMP_D);
    draw(BOX, mul(M, mul(T(-16, 28, 0), S(20, 12, 14))), C_EMP);
    draw(BOX, mul(M, mul(T(-16, 37, 0), S(24, 4, 10))), C_EMP_R, 0.25);
    // Fore & Aft Triple Heavy Plasma Turrets
    for (const tx of [26, -42]) {
      draw(BOX, mul(M, mul(T(tx, 10, 0), S(16, 7, 14))), C_EMP_D);
      for (const gz of [-3.2, 0, 3.2]) {
        draw(CYL, mul(M, mul(T(tx+14, 12, gz), mul(RZ(Math.PI/2 - 0.18), S(2.0, 22, 2.0)))), C_EMP);
      }
      if (firing > 0.1) {
        draw(SPHERE, mul(M, mul(T(tx+26, 15, 0), S(16*firing, 14*firing, 16*firing))), C_FIRE, 1.0, firing*0.9);
      }
    }
    if (shield > 0.02) {
      draw(SPHERE, mul(M, mul(T(0, 12, 0), S(155, 86, 95))), C_CYAN, 0.85, shield);
    }
  }

  // 7. Soviet Dreadnought Battleship (115m x 26m x 32m, iconic triple angled V4 racks)
  function drawDreadnought(M, v4Raise=0, wake=true) {
    if (wake) drawWake(M, 110, 26);
    draw(BOX, mul(M, S(115, 11, 24)), C_SOV);
    draw(BOX, mul(M, mul(T(46, 2, 0), S(26, 8, 14))), C_SOV_D);
    draw(BOX, mul(M, mul(T(-6, 15, 0), S(24, 18, 14))), C_SOV_D);
    draw(CYL, mul(M, mul(T(-6, 28, 0), S(4, 14, 4))), C_SOV_R);
    // Iconic 3 Angled V4 Launchers
    const vx = [26, -24, -40];
    vx.forEach((x, idx) => {
      const ang = 0.55 + (idx === 0 ? v4Raise * 0.45 : 0);
      const rm = mul(M, mul(T(x, 10, 0), RZ(-ang)));
      draw(CYL, mul(rm, S(4.2, 20, 4.2)), C_SOV);
      draw(CONE, mul(rm, mul(T(0, 12, 0), S(4.4, 7, 4.4))), C_SOV_R, 0.35);
    });
  }

  // 8. Empire Naginata Cruiser (76m x 18m x 22m)
  function drawNaginata(M, frozen=0, wake=true) {
    if (wake && frozen < 0.5) drawWake(M, 75, 18);
    const col = frozen > 0.3 ? [0.55, 0.86, 1.0] : C_EMP;
    draw(BOX, mul(M, S(74, 7.5, 15)), col, frozen*0.35);
    draw(BOX, mul(M, mul(T(42, 1.5, 0), mul(RZ(-0.22), S(18, 5, 6)))), frozen > 0.3 ? C_CYAN : C_EMP_R, 0.3);
    draw(BOX, mul(M, mul(T(-8, 11, 0), S(18, 15, 8))), col, frozen*0.3);
    draw(BOX, mul(M, mul(T(-12, 19, 0), S(7, 8, 3))), C_EMP_R);
    if (frozen > 0.1) {
      // Jagged crystalline ice spikes encasing forward hull!
      for (let k=0;k<7;k++) {
        const a = k*0.9;
        draw(CONE, mul(M, mul(T(18 + Math.cos(a)*20, 12*frozen, Math.sin(a)*14), mul(RZ(Math.sin(a)*0.45), S(14, 34*frozen, 14)))), C_CYAN, 0.85, 0.82);
      }
    }
  }

  // 9. Allied Assault Destroyer (65m x 22m x 24m) + optional underwater rudders/props
  function drawAssaultDestroyer(M, rudderAngle=0, propSpin=0, wake=true) {
    if (wake) drawWake(M, 70, 24);
    draw(BOX, mul(M, S(65, 9, 20)), C_ALL);
    draw(BOX, mul(M, mul(T(20, 6, 0), S(14, 5, 10))), C_ALL_D);
    draw(CYL, mul(M, mul(T(31, 7, 0), mul(RZ(Math.PI/2), S(2.0, 16, 2.0)))), C_ALL_D);
    draw(BOX, mul(M, mul(T(-12, 13, 0), S(18, 15, 12))), C_ALL);
    draw(SPHERE, mul(M, mul(T(-12, 23, 0), S(7, 7, 7))), C_ALL_B, 0.5);
    // Underwater Twin Props & Giant Twin Rudders (visible in PV-07 underwater dive!)
    for (const sz of [-5.5, 5.5]) {
      draw(CYL, mul(M, mul(T(-31, -5.5, sz), mul(RZ(Math.PI/2), S(2.2, 6, 2.2)))), C_ALL_D);
      draw(BOX, mul(M, mul(T(-34, -5.5, sz), mul(RX(propSpin), S(0.8, 6.2, 1.8)))), [0.85,0.72,0.40], 0.2);
      draw(BOX, mul(M, mul(T(-34, -5.5, sz), mul(RX(propSpin + Math.PI/2), S(0.8, 6.2, 1.8)))), [0.85,0.72,0.40], 0.2);
      draw(BOX, mul(M, mul(T(-38, -6.0, sz), mul(RY(rudderAngle), S(6.5, 7.0, 1.2)))), C_ALL_B, 0.25);
    }
  }

  // 10. Allied Harbinger Gunship (46m wingspan x 30m long x 11m tall)
  function drawHarbinger(M, beamAlpha=0) {
    // Broad flying-wing blended hull
    draw(BOX, mul(M, S(28, 7, 16)), C_ALL);
    draw(BOX, mul(M, mul(T(-4, 0, 0), S(16, 4.5, 46))), C_ALL);
    draw(BOX, mul(M, mul(T(14, -0.8, 0), S(8, 4.2, 10))), C_ALL_D);
    for (const sz of [-16, -9, 9, 16]) {
      draw(CYL, mul(M, mul(T(-10, -1, sz), mul(RZ(Math.PI/2), S(4.2, 10, 4.2)))), C_ALL_D);
      draw(CYL, mul(M, mul(T(-16, -1, sz), mul(RZ(Math.PI/2), S(3.0, 4, 3.0)))), C_CYAN, 1.0, 0.8);
    }
    // Belly Collider Proton Cannon Turret
    draw(CYL, mul(M, mul(T(2, -5.5, 0), S(7, 4, 7))), C_ALL_B, 0.5);
    if (beamAlpha > 0.05) {
      draw(CYL, mul(M, mul(T(2, -75, 0), S(8.5, 145, 8.5))), C_CYAN, 1.0, beamAlpha);
    }
  }

  // 11. Pioneer Quad-Ducted Transport (32m) + Hoisted Apocalypse Tank (11m)
  function drawPioneerWithApoc(pioPos, pioPitch, turretYawDeg, turretPitchDeg, swingDeg, flash) {
    const M_pio = mul(T(...pioPos), RZ(pioPitch));
    draw(BOX, mul(M_pio, S(26, 4.8, 5.4)), C_SOV);
    draw(BOX, mul(M_pio, mul(T(13.5, -0.6, 0), mul(RZ(-0.22), S(5.5, 3.6, 4.2)))), C_SOV_D);
    draw(BOX, mul(M_pio, mul(T(2, 2.7, 0), S(5, 0.6, 4))), C_SOV_R, 0.2);
    draw(BOX, mul(M_pio, mul(T(-14.5, 2.2, 0), S(4.5, 5.2, 1.0))), C_SOV);
    draw(BOX, mul(M_pio, mul(T(5.5, 0.8, 0), S(4.2, 1.4, 24))), C_SOV);
    draw(BOX, mul(M_pio, mul(T(-7.5, 1.2, 0), S(4.2, 1.4, 25.5))), C_SOV);
    for (const [dx,dy,dz] of [[5.5,.8,12.8],[5.5,.8,-12.8],[-7.5,1.2,13.5],[-7.5,1.2,-13.5]]) {
      const md = mul(M_pio, T(dx,dy,dz));
      draw(CYL, mul(md, S(6.4, 4.2, 6.4)), C_SOV_D);
      draw(CYL, mul(md, mul(T(0, 2.2, 0), S(5.8, 0.2, 5.8))), [0.75,0.88,0.98], 0.45, 0.45);
    }
    const cableLen = 9.5, swingRad = -swingDeg * Math.PI / 180;
    const piv = [pioPos[0]+1.0, pioPos[1]-2.4, pioPos[2]];
    const tk = [piv[0] + Math.sin(swingRad)*cableLen, piv[1] - Math.cos(swingRad)*cableLen, piv[2]];
    for (const [cx,cz] of [[3.8,2.4],[3.8,-2.4],[-3.8,2.4],[-3.8,-2.4]]) {
      seg([piv[0]+cx*1.15, piv[1], piv[2]+cz*1.1], [tk[0]+cx, tk[1]+1.6, tk[2]+cz], 0.16, [0.95,0.74,0.30], 0.25);
    }
    const M_tk = mul(T(...tk), RZ(swingRad*0.85));
    for (const sx of [-3.4,3.4]) for (const sz of [-2.7,2.7])
      draw(BOX, mul(M_tk, mul(T(sx,-1.2,sz), S(4.6,2.0,1.5))), C_SOV_D);
    draw(BOX, mul(M_tk, S(10.8, 2.2, 5.4)), C_SOV);
    const M_tur = mul(M_tk, mul(T(-0.4, 1.8, 0), RY(-turretYawDeg*Math.PI/180)));
    draw(BOX, mul(M_tur, S(5.6, 2.0, 4.4)), C_SOV);
    draw(BOX, mul(M_tur, mul(T(0, 1.1, 0), S(2.8, 0.5, 2.4))), C_SOV_R, 0.25);
    const M_gun = mul(M_tur, RZ(turretPitchDeg*Math.PI/180));
    const rb = flash * 1.1;
    for (const bz of [-0.95, 0.95])
      draw(CYL, mul(M_gun, mul(T(5.4-rb, 0.1, bz), mul(RZ(Math.PI/2), S(0.68, 7.6, 0.68)))), C_WHITE);
    if (flash > 0.04) {
      const fs = 1.0 + (1.0 - flash)*9.0;
      draw(SPHERE, mul(M_gun, mul(T(10.5, 0.1, 0), S(6.5*flash+2.0, 5.5*flash+1.8, 5.5*flash+1.8))), C_FIRE, 1.0, Math.min(0.95, flash*1.4));
      draw(RING, mul(M_gun, mul(T(11.8, 0.1, 0), mul(RZ(Math.PI/2), S(fs*2.2, 1, fs*2.2)))), [1,0.9,0.55], 1.0, flash*0.9);
    }
  }

  // 12. Fast Small Craft (MiG-31 19m, Twinblade 22m, VX 16m, Hydrofoil 26m, Tengu 10m Mech)
  function drawMiG(M) {
    draw(BOX, mul(M, S(19, 2.4, 3.2)), C_SOV);
    draw(BOX, mul(M, mul(T(-2, 0, 0), S(7, 0.7, 15))), C_SOV_R);
    draw(BOX, mul(M, mul(T(-7, 2.2, 1.8), S(4, 3.5, 0.5))), C_SOV_R);
    draw(BOX, mul(M, mul(T(-7, 2.2, -1.8), S(4, 3.5, 0.5))), C_SOV_R);
    draw(CYL, mul(M, mul(T(-11, 0, 0), mul(RZ(Math.PI/2), S(2.2, 5.5, 2.2)))), C_FIRE, 1.0, 0.85);
  }
  function drawTwinblade(M) {
    draw(BOX, mul(M, S(18, 3.8, 3.6)), C_SOV);
    draw(BOX, mul(M, mul(T(1, -0.4, 0), S(3.2, 0.8, 12))), C_SOV_R);
    draw(CYL, mul(M, mul(T(1, 3.2, 0), S(18, 0.25, 18))), [0.75,0.85,0.95], 0.35, 0.38);
  }
  function drawVX(M) {
    draw(BOX, mul(M, S(15, 3.2, 3.4)), C_EMP);
    draw(BOX, mul(M, mul(T(0, 0, 0), S(3.2, 1.4, 12))), C_EMP_R);
    draw(CYL, mul(M, mul(T(0, 2.8, 0), S(13, 0.25, 13))), C_CYAN, 0.4, 0.4);
  }
  function drawHydrofoil(M) {
    draw(BOX, mul(M, mul(T(0, 4.5, 0), S(26, 4.8, 8.5))), C_ALL);
    draw(BOX, mul(M, mul(T(4, 1.5, 0), S(3, 5.5, 12))), C_ALL_D);
    draw(BOX, mul(M, mul(T(-6, 1.5, 0), S(3, 5.5, 12))), C_ALL_D);
    draw(SPHERE, mul(M, mul(T(-3, 9.5, 0), S(3.5, 3.5, 3.5))), C_CYAN, 0.9);
  }
  function drawTenguMech(M, frozen=0) {
    const col = frozen > 0.3 ? C_CYAN : C_EMP;
    draw(BOX, mul(M, mul(T(0, 6.2, 0), S(3.2, 3.8, 4.2))), col, frozen*0.4);
    draw(BOX, mul(M, mul(T(0, 8.8, 0), S(2.0, 1.6, 2.0))), C_EMP_R);
    for (const sz of [-1.4, 1.4]) {
      draw(BOX, mul(M, mul(T(0, 2.6, sz), S(1.4, 5.2, 1.3))), frozen > 0.2 ? C_CYAN : C_EMP_D, frozen*0.5);
      draw(CYL, mul(M, mul(T(2.6, 6.0, sz*1.8), mul(RZ(Math.PI/2), S(0.9, 4.2, 0.9)))), C_EMP_D);
    }
    if (frozen > 0.1) draw(CONE, mul(M, mul(T(0, 2.5, 0), S(5.5, 6.5*frozen, 5.5))), C_CYAN, 0.8, 0.78);
  }
  function drawCryoTrooper(M, beamEnd=null) {
    draw(BOX, mul(M, mul(T(0, 1.1, 0), S(0.9, 1.4, 1.0))), C_ALL);
    draw(SPHERE, mul(M, mul(T(0, 2.0, 0), S(0.55, 0.55, 0.55))), [1.0, 0.78, 0.22], 0.6);
    // Iconic twin wing-like cryo jetpacks
    draw(CYL, mul(M, mul(T(-0.5, 1.6, 0.65), mul(RX(0.35), S(0.55, 1.4, 0.55)))), C_ALL_B, 0.3);
    draw(CYL, mul(M, mul(T(-0.5, 1.6, -0.65), mul(RX(-0.35), S(0.55, 1.4, 0.55)))), C_ALL_B, 0.3);
    if (beamEnd) seg([M[12]+0.8, M[13]+1.3, M[14]], beamEnd, 0.25, C_CYAN, 1.0, 0.9);
  }
  function drawTanya(M) {
    draw(BOX, mul(M, mul(T(0, 0.9, 0), S(0.55, 1.2, 0.65))), C_ALL_D);
    draw(SPHERE, mul(M, mul(T(0, 1.65, 0), S(0.38, 0.42, 0.38))), [0.92, 0.78, 0.66], 0.15);
    draw(BOX, mul(M, mul(T(0.1, 0.95, 0), S(0.65, 0.18, 0.75))), C_CYAN, 0.95); // Chrono Belt glow!
  }

  // 13. 600m Sea Reef with Shattering Basalt Shell + Internal 180m FutureTech Steel Wall!
  function drawReef(M, shatter=0) {
    // Inner FutureTech 180m Riveted Steel Wall + Deep-Sea Blue Emergency Light Slits
    draw(BOX, mul(M, mul(T(0, 52, 0), S(180, 110, 110))), [0.18, 0.22, 0.27]);
    for (let k=-3;k<=3;k++) {
      draw(BOX, mul(M, mul(T(k*24, 52, 56), S(2.8, 86, 2.0))), C_CYAN, 0.95);
    }
    // Giant submarine evacuation gate at waterline
    draw(BOX, mul(M, mul(T(0, 14, 57), S(48, 28, 4))), [0.06, 0.10, 0.14]);
    draw(BOX, mul(M, mul(T(0, 29, 58), S(52, 3, 4))), C_CYAN, 0.9);

    // Outer Basalt Rock Mountain Wings (left & right remain rugged rock)
    draw(CONE, mul(M, mul(T(-165, 72, -10), S(240, 165, 220))), [0.22, 0.24, 0.26]);
    draw(CONE, mul(M, mul(T(175, 65, -20), S(250, 150, 230))), [0.20, 0.22, 0.25]);
    draw(CONE, mul(M, mul(T(0, 128, -40), S(220, 90, 160))), [0.21, 0.23, 0.25]);

    // Front Basalt Shell Chunks that SHATTER & FALL into the sea when shatter > 0!
    for (let i=0;i<14;i++) {
      const gx = ((i%5)-2)*34, gy = 22 + Math.floor(i/5)*34;
      const spread = shatter * shatter;
      const fx = gx + (hash(i+1)-0.5)*90*spread;
      const fy = gy - 115*spread + Math.sin(shatter*Math.PI)*18*hash(i+9);
      const fz = 62 + 85*spread*hash(i+3);
      const rot = shatter * (hash(i+5)-0.5) * 4.5;
      if (fy > -40) {
        draw(BOX, mul(M, mul(T(fx, fy, fz), mul(RX(rot), mul(RZ(rot*0.7), S(38, 36, 18))))), [0.24, 0.25, 0.27]);
      }
    }
  }

  // 14. Living Battlefield VFX (Water Plumes, Flak Clouds, Orbital Beams, Tracers)
  function drawPlume(x, z, h, r, al=0.78) {
    draw(CYL, mul(T(x, h*0.5, z), S(r, h, r)), [0.82, 0.90, 0.96], 0.45, al);
    draw(SPHERE, mul(T(x, h, z), S(r*1.8, r*1.3, r*1.8)), [0.90, 0.95, 1.0], 0.5, al*0.75);
  }
  function drawExplosion(x, y, z, r, al=0.92) {
    draw(SPHERE, mul(T(x, y, z), S(r, r, r)), C_FIRE, 1.0, al);
    draw(SPHERE, mul(T(x, y + r*0.45, z), S(r*1.3, r*1.3, r*1.3)), [0.16, 0.16, 0.18], 0.0, al*0.65);
  }
  function drawFlak(x, y, z, r, flash=0) {
    draw(SPHERE, mul(T(x, y, z), S(r, r, r)), [0.12, 0.13, 0.15], 0.0, 0.72);
    if (flash > 0.1) draw(SPHERE, mul(T(x, y, z), S(r*0.55, r*0.55, r*0.55)), C_FIRE, 1.0, flash);
  }

  return {
    init, beginFrame, draw, seg, ident, mul, T, S, RX, RY, RZ, ss, lerp, hash,
    get BOX() { return BOX; }, get CYL() { return CYL; }, get CONE() { return CONE; },
    get SPHERE() { return SPHERE; }, get RING() { return RING; },
    C_SOV, C_SOV_D, C_SOV_R, C_ALL, C_ALL_D, C_ALL_B, C_EMP, C_EMP_D, C_EMP_R, C_CYAN, C_FIRE, C_WHITE,
    drawWake, drawGigaSea, drawGigaAir, drawZeus, drawIronFortressSea, drawCarrier, drawShogun,
    drawDreadnought, drawNaginata, drawAssaultDestroyer, drawHarbinger, drawPioneerWithApoc,
    drawMiG, drawTwinblade, drawVX, drawHydrofoil, drawTenguMech, drawCryoTrooper, drawTanya,
    drawReef, drawPlume, drawExplosion, drawFlak
  };
})();
