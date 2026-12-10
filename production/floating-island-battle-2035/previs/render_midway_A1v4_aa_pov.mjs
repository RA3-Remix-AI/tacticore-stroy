#!/usr/bin/env node
/**
 * MIDWAY (2019) A1_v4 — FIRST-PERSON SHIP AA GUNNER POV (3.0s @ 24fps, 1280x720)
 * Zero-HUD, Zero-Text clean 3D motion previs for Omni 1.2 Flash Ingredients:
 *   - Camera sits RIGHT BEHIND the Empire Naginata Cruiser's twin AA autocannon ring sight!
 *   - Twin gun barrels recoil violently left & right, firing rapid tracer bursts straight down the sight!
 *   - Soviet twin-boom Desolater bomber plunges STRAIGHT DOWN THE BORE AXIS from distant speck inside
 *     the ring sight -> exponentially swells through bursting flak -> FILLS 100% SKY overhead at t=1.65s
 *     -> torrent of thick BLACK CRUDE OIL slams straight down onto the gun sight & camera lens!
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/clean_motion';
const TMP_DIR = path.join(OUT_DIR, '_tmp_aa_pov');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_aa_pov.html');
const hostHtml = `<!doctype html>
<html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1280px; height:720px; overflow:hidden; background:#11171f; }
canvas { position:absolute; inset:0; width:1280px; height:720px; }
</style></head><body>
<canvas id="gl" width="1280" height="720"></canvas>
<script src="../lib_previs_3d.js"></script>
<script>
Previs3D.init(document.getElementById('gl'));

const G_DARK  = [0.14, 0.16, 0.20];
const G_MID   = [0.36, 0.40, 0.44];
const G_LIGHT = [0.58, 0.62, 0.66];
const G_CRIM  = [0.46, 0.16, 0.15];
const G_OIL   = [0.02, 0.02, 0.03];
const G_FIRE  = [1.00, 0.56, 0.14];
const G_FIRE2 = [1.00, 0.85, 0.42];
const G_WHITE = [1.00, 1.00, 1.00];

const box = (P, M, sz, c, em = 0, al = 1) => P.draw(P.BOX, P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const cyl = (P, M, sz, c, em = 0, al = 1) => P.draw(P.CYL, P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const sph = (P, M, r,  c, em = 0, al = 1) => P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, em, al);

function drawDesolaterBomber(P, M) {
  // 28m rugged Soviet twin-boom bomber (nose pointing +X)
  box(P, P.mul(M, P.T(2.5, 0, 0)), [15, 3.6, 3.8], G_MID);
  box(P, P.mul(M, P.T(1, 1.0, 0)), [5.6, 0.9, 28], G_LIGHT);
  box(P, P.mul(M, P.T(-8, 0.5, 5.2)), [18, 1.6, 1.6], G_MID);
  box(P, P.mul(M, P.T(-8, 0.5, -5.2)), [18, 1.6, 1.6], G_MID);
  box(P, P.mul(M, P.T(-16.5, 2.4, 5.2)), [3.6, 4.4, 0.6], G_DARK);
  box(P, P.mul(M, P.T(-16.5, 2.4, -5.2)), [3.6, 4.4, 0.6], G_DARK);
  box(P, P.mul(M, P.T(-16.5, 3.4, 0)), [2.8, 0.7, 11.4], G_MID);
  box(P, P.mul(M, P.T(0, -2.0, 2.1)), [9.0, 1.6, 1.6], G_DARK);
  box(P, P.mul(M, P.T(0, -2.0, -2.1)), [9.0, 1.6, 1.6], G_DARK);
}

function drawAAGunMountPOV(P, eye, aimDir, t, firing) {
  // Build basis aligned to the gun's aim direction so barrels & ring sight sit inches from camera!
  const fx = aimDir[0], fy = aimDir[1], fz = aimDir[2];
  const fl = Math.hypot(fx, fy, fz) || 1;
  const F = [fx / fl, fy / fl, fz / fl];
  // Right = normalize(F x [0,1,0])
  let rx = -F[2], ry = 0, rz = F[0];
  const rl = Math.hypot(rx, ry, rz) || 1;
  const R = [rx / rl, 0, rz / rl];
  // Up = R x F
  const U = [R[1]*F[2] - R[2]*F[1], R[2]*F[0] - R[0]*F[2], R[0]*F[1] - R[1]*F[0]];

  // Helper to place local point (right, up, forward) into world coordinates
  const pt = (r, u, f) => [
    eye[0] + R[0]*r + U[0]*u + F[0]*f,
    eye[1] + R[1]*r + U[1]*u + F[1]*f,
    eye[2] + R[2]*r + U[2]*u + F[2]*f,
  ];

  // Alternating violent twin-barrel recoil at 14 rounds/sec!
  const recL = firing ? Math.max(0, Math.sin(t * 75)) * 0.24 : 0;
  const recR = firing ? Math.max(0, Math.sin(t * 75 + Math.PI)) * 0.24 : 0;

  // Twin AA autocannon barrels flanking lower-left & lower-right of POV!
  P.seg(pt(-0.68, -0.44, 0.35 - recL), pt(-0.52, -0.26, 2.65 - recL), 0.075, G_DARK, 0.0, 1.0);
  P.seg(pt( 0.68, -0.44, 0.35 - recR), pt( 0.52, -0.26, 2.65 - recR), 0.075, G_DARK, 0.0, 1.0);
  // Armored gun shield shoulders (ceramic white + crimson trim)
  P.seg(pt(-1.05, -0.68, 0.65), pt(-0.48, -0.58, 0.72), 0.18, G_LIGHT, 0.0, 1.0);
  P.seg(pt( 1.05, -0.68, 0.65), pt( 0.48, -0.58, 0.72), 0.18, G_LIGHT, 0.0, 1.0);
  P.seg(pt(-0.78, -0.55, 0.70), pt( 0.78, -0.55, 0.70), 0.05, G_CRIM, 0.0, 1.0);

  // Iconic circular mechanical AA spider-web ring sight dead center in front of eye!
  const sightDist = 1.05;
  const sightR = 0.22;
  const segs = 20;
  for (let i = 0; i < segs; i++) {
    const a1 = (i / segs) * Math.PI * 2;
    const a2 = ((i + 1) / segs) * Math.PI * 2;
    P.seg(
      pt(Math.cos(a1) * sightR, Math.sin(a1) * sightR - 0.02, sightDist),
      pt(Math.cos(a2) * sightR, Math.sin(a2) * sightR - 0.02, sightDist),
      0.008, G_DARK, 0.0, 0.95
    );
  }
  // Crosshair wires inside ring sight
  P.seg(pt(-sightR, -0.02, sightDist), pt(sightR, -0.02, sightDist), 0.005, G_DARK, 0.0, 0.9);
  P.seg(pt(0, -sightR - 0.02, sightDist), pt(0, sightR - 0.02, sightDist), 0.005, G_DARK, 0.0, 0.9);
  P.seg(pt(0, -0.55, 0.85), pt(0, -sightR - 0.02, sightDist), 0.015, G_DARK, 0.0, 0.95);

  // Blazing alternating muzzle flashes right at barrel tips!
  if (firing) {
    if (recL > 0.12) {
      sph(P, P.T(...pt(-0.51, -0.25, 2.75)), 0.34, G_FIRE2, 1.0, 0.95);
    }
    if (recR > 0.12) {
      sph(P, P.T(...pt( 0.51, -0.25, 2.75)), 0.34, G_FIRE2, 1.0, 0.95);
    }
    // High-velocity glowing tracer streams firing STRAIGHT DOWN THE SIGHT AXIS toward the bomber!
    for (let k = 0; k < 10; k++) {
      const p = ((t * 6.5 + k * 0.10) % 1.0);
      const side = (k % 2 === 0 ? -1 : 1);
      const d1 = 3.0 + p * 195;
      const d2 = 3.0 + Math.min(1.0, p + 0.08) * 195;
      const spread = (1.0 - p) * 0.45 * side;
      P.seg(pt(spread, -0.22 * (1 - p), d1), pt(spread * 0.85, -0.22 * (1 - p) * 0.85, d2), 0.18 + p * 0.25, G_FIRE2, 1.0, 0.95);
    }
  }
}

window.renderAAPOV = function(t) {
  const P = window.Previs3D;
  const passT = 1.72; // Exact instant bomber roars 10m directly over the AA gun!
  const firing = t < 1.82;

  // Exponential 3D depth plunge: Bomber starts FAR away (-275, 58, -110) inside the AA ring sight ->
  // charges STRAIGHT AT THE AA GUN -> explodes to 150% full sky overhead at t=1.72s!
  const p = Math.min(1.18, t / 1.92);
  const accel = Math.pow(Math.max(0, p), 1.42);
  const bx = P.lerp(-275, 55, accel);
  const by = P.lerp(62, 16.5, P.ss(0.0, passT, t)) + P.ss(passT, 2.35, t) * 24;
  const bz = P.lerp(-115, 28, accel);

  // Camera sits in the AA gunner seat at (0, 8.5, 0), frantically tracking the diving bomber!
  const fireVibX = firing ? Math.sin(t * 145) * 0.16 : 0;
  const fireVibY = firing ? Math.cos(t * 130) * 0.14 : 0;
  const passShake = Math.exp(-Math.abs(t - passT) * 5.0) * 0.48 * Math.sin(t * 110);
  const eye = [fireVibX + passShake, 8.5 + fireVibY + passShake * 0.6, 0];

  // Gun aim desperately tracks the diving bomber head-on, pitching steeply UPWARD as it roars right overhead (NEVER flipping 180° backward!)
  const closeSurge = P.ss(0.85, 1.85, t);
  const tgt = [
    P.lerp(-180, -18, closeSurge),
    P.lerp(46, 56, closeSurge),
    P.lerp(-78, -8, closeSurge)
  ];
  const fov = P.lerp(46, 70, closeSurge);
  P.beginFrame(eye, tgt, fov, t * 2.2, 1600);

  // Distant wet bow rail below gun mount for naval context
  box(P, P.T(-26, 4.8, -12), [45, 0.5, 16], G_DARK);

  // Bursting black AA flak clouds right in front of the bomber — it flies RIGHT THROUGH THEM!
  if (t < 1.85) {
    P.drawFlak(-145, 44, -62, 10.5, (t % 0.35 < 0.10) ? 0.95 : 0.0);
    P.drawFlak(-92, 34, -38, 9.5, ((t + 0.16) % 0.35 < 0.10) ? 0.95 : 0.0);
    P.drawFlak(-45, 25, -18, 8.0, ((t + 0.25) % 0.35 < 0.10) ? 0.95 : 0.0);
  }

  // Incoming 28m Soviet Desolater Bomber plunging straight down the gun sight -> FILLS 130% OF SKY OVERHEAD at t=1.65-1.95s!
  if (t < 2.15) {
    const yaw = -0.38;
    const pitch = -0.14 * (1.0 - P.ss(1.2, passT, t)) + P.ss(passT, 2.1, t) * 0.25;
    const bank = -0.15 + P.ss(1.1, 1.9, t) * 0.42;
    const Mb = P.mul(P.T(bx, by + 5.5, bz), P.mul(P.RY(yaw), P.mul(P.RZ(pitch), P.RX(bank))));
    drawDesolaterBomber(P, Mb);
  }

  // Heavy black crude oil torrent slamming straight down onto the AA gun & camera lens (t=1.45..2.95s)!
  for (let d = 0; d < 130; d++) {
    const emitT = 1.25 + (d / 130) * 0.65;
    const dt = t - emitT;
    if (dt > 0 && dt < 0.85) {
      const ep = Math.min(1.18, emitT / 1.92);
      const ea = Math.pow(Math.max(0, ep), 1.42);
      const ex = P.lerp(-275, 55, ea);
      const ey = P.lerp(60, 14.5, P.ss(0.0, passT, emitT)) + P.ss(passT, 2.35, emitT) * 24;
      const ez = P.lerp(-115, 28, ea);
      const px = ex + dt * 16 + ((d * 17) % 9 - 4);
      const py = ey - dt * dt * 42 - dt * 10;
      const pz = ez + dt * 10 + ((d * 23) % 9 - 4);
      // Avoid near-plane full gray clip right at eye
      if (Math.hypot(px - eye[0], py - eye[1], pz - eye[2]) > 2.2) {
        P.seg([px - 0.6, py + 2.8, pz], [px, py, pz], 0.32, G_OIL, 0.0, 0.94);
      }
    }
  }

  // Dark black oil splatter droplets hitting the camera lens right after overhead pass (t = 1.85..3.0s)!
  if (t > 1.85) {
    const splat = P.ss(1.85, 2.30, t);
    const fx = tgt[0] - eye[0], fy = tgt[1] - eye[1], fz = tgt[2] - eye[2];
    const fl = Math.hypot(fx, fy, fz) || 1;
    const F = [fx/fl, fy/fl, fz/fl];
    let rx = -F[2], rz = F[0];
    const rl = Math.hypot(rx, rz) || 1;
    const R = [rx/rl, 0, rz/rl];
    const U = [-R[2]*F[1], R[2]*F[0]-R[0]*F[2], R[0]*F[1]];
    for (let s = 0; s < 14; s++) {
      const sr = ((s * 37) % 100 - 50) / 70;
      const su = ((s * 53) % 100 - 50) / 110 - (t - 1.85) * 0.12;
      const pos = [
        eye[0] + F[0]*0.72 + R[0]*sr + U[0]*su,
        eye[1] + F[1]*0.72 + R[1]*sr + U[1]*su,
        eye[2] + F[2]*0.72 + R[2]*sr + U[2]*su,
      ];
      sph(P, P.T(...pos), (0.04 + (s % 4) * 0.025) * splat, G_OIL, 0.0, 0.92 * splat);
    }
  }

  // Draw the First-Person AA Gun Mount & Ring Sight right in front of the camera!
  const aimDir = [tgt[0] - eye[0], tgt[1] - eye[1], tgt[2] - eye[2]];
  drawAAGunMountPOV(P, eye, aimDir, t, firing);
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9246;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', '--use-gl=angle', '--use-angle=metal', '--enable-webgl',
  '--ignore-gpu-blocklist', '--hide-scrollbars', '--window-size=1280,720',
  `--remote-debugging-port=${port}`, 'about:blank',
], { stdio: 'ignore' });

async function waitCDP() {
  for (let i = 0; i < 40; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (r.ok) {
        const list = await r.json();
        const page = list.find(t => t.type === 'page');
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await new Promise(r => setTimeout(r, 250));
  }
  throw new Error('CDP timeout');
}

function connectWS(url) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(url);
    let id = 0;
    const pending = new Map();
    ws.onopen = () => resolve({
      send(method, params = {}) {
        return new Promise((res, rej) => {
          const myId = ++id;
          pending.set(myId, { res, rej });
          ws.send(JSON.stringify({ id: myId, method, params }));
        });
      },
      close: () => ws.close(),
    });
    ws.onmessage = ev => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) {
        const { res, rej } = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) rej(new Error(msg.error.message));
        else res(msg.result);
      }
    };
    ws.onerror = reject;
  });
}

try {
  const wsUrl = await waitCDP();
  const cdp = await connectWS(wsUrl);
  await cdp.send('Page.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
  await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
  await new Promise(r => setTimeout(r, 900));

  const FPS = 24;
  const frames = Math.round(3.0 * FPS);
  const fdir = path.join(TMP_DIR, 'AA');
  fs.rmSync(fdir, { recursive: true, force: true });
  fs.mkdirSync(fdir, { recursive: true });
  for (let f = 0; f < frames; f++) {
    const t = f / FPS;
    await cdp.send('Runtime.evaluate', { expression: `window.renderAAPOV(${t.toFixed(5)});` });
    const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
    fs.writeFileSync(path.join(fdir, `f_${String(f).padStart(4, '0')}.jpg`), Buffer.from(shot.data, 'base64'));
  }
  const outMp4 = path.join(OUT_DIR, 'clean_motion_A1v4_aa_gunner_pov_3s.mp4');
  execFileSync('ffmpeg', [
    '-y', '-framerate', String(FPS), '-i', path.join(fdir, 'f_%04d.jpg'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', outMp4,
  ], { stdio: 'ignore' });

  const strip = path.join(OUT_DIR, 'strip_clean_motion_A1v4_aa_gunner_pov_3s.jpg');
  execFileSync('ffmpeg', [
    '-y', '-i', outMp4,
    '-vf', "select='eq(n,4)+eq(n,18)+eq(n,30)+eq(n,40)+eq(n,50)+eq(n,64)',scale=426:240,tile=3x2",
    '-frames:v', '1', '-q:v', '3', strip,
  ], { stdio: 'ignore' });
  console.log('Rendered:', outMp4, '| Strip:', strip);
  cdp.close();
} finally {
  chrome.kill('SIGKILL');
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
