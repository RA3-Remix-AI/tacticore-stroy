#!/usr/bin/env node
/**
 * Render 100% CLEAN, ZERO-HUD, ZERO-TEXT, FULL-BLEED High-Speed 3D Motion Previs Clips
 * specifically engineered as Omni 1.2 Flash Video Ingredients (`reference_images`):
 *   - clean_motion_M02_4s.mp4 (4.0s @ 24fps, 1280x720): Ultra-low high-speed water skim whip-by past 65m Destroyer toward 600m Reef
 *   - clean_motion_M17_4s.mp4 (4.0s @ 24fps, 1280x720): Supersonic 5-frame beam snap + blistering high-velocity 60-rocket & Shogun salvo
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/clean_motion';
const TMP_DIR = path.join(OUT_DIR, '_tmp');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_clean_motion.html');
const hostHtml = `<!doctype html>
<html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1280px; height:720px; overflow:hidden; background:#141b24; }
canvas { position:absolute; inset:0; width:1280px; height:720px; }
</style></head><body>
<canvas id="gl" width="1280" height="720"></canvas>
<script src="../lib_previs_3d.js"></script>
<script>
Previs3D.init(document.getElementById('gl'));

// Neutral matte grey colors (NO cartoon neon blue domes!)
const G_DARK  = [0.22, 0.25, 0.29];
const G_MID   = [0.42, 0.46, 0.50];
const G_LIGHT = [0.58, 0.62, 0.65];
const G_HULL  = [0.34, 0.38, 0.42];
const G_WHITE = [0.96, 0.97, 0.99];
const G_BEAM  = [1.00, 0.88, 0.72];
const G_FIRE  = [1.00, 0.55, 0.18];
const G_SMOKE = [0.18, 0.20, 0.23];

const box = (P, M, sz, c, em = 0, al = 1) => P.draw(P.BOX, P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);

function drawStealthDestroyerClean(P, M) {
  // Neutral matte grey 65m Zumwalt/Assault Destroyer silhouette (ZERO blue spheres!)
  box(P, P.mul(M, P.T(0, 3.0, 0)), [65, 6.2, 20], G_HULL);
  box(P, P.mul(M, P.T(14, 2.2, 0)), [28, 4.8, 13], G_MID);
  // Forward stealth 155mm turret + long barrel
  box(P, P.mul(M, P.T(12, 7.6, 0)), [9.5, 3.4, 7.0], G_MID);
  box(P, P.mul(M, P.T(24, 8.2, 0)), [16, 1.0, 1.0], G_DARK);
  // Stepped stealth superstructure & faceted radar tower (matte grey, no blue ball!)
  box(P, P.mul(M, P.T(-8, 10.5, 0)), [20, 9.0, 13], G_MID);
  box(P, P.mul(M, P.T(-9, 17.5, 0)), [11, 7.5, 8.0], G_LIGHT);
  box(P, P.mul(M, P.T(-9, 23.5, 0)), [4.5, 6.0, 4.5], G_MID);
}

function drawShogunClean(P, M, fireAmt) {
  // 125m Empire Shogun Battleship neutral matte grey-white
  box(P, P.mul(M, P.T(0, 4.0, 0)), [125, 8.0, 28], G_LIGHT);
  box(P, P.mul(M, P.T(-8, 14.0, 0)), [34, 14.0, 18], G_MID);
  box(P, P.mul(M, P.T(-10, 26.0, 0)), [16, 14.0, 12], G_LIGHT);
  // Twin forward triple turrets
  box(P, P.mul(M, P.T(32, 9.5, 0)), [14, 4.5, 13], G_MID);
  box(P, P.mul(M, P.T(16, 11.5, 0)), [14, 4.5, 13], G_MID);
  for (const dz of [-3.2, 0, 3.2]) {
    box(P, P.mul(M, P.T(46, 10.2, dz)), [20, 1.1, 1.1], G_DARK);
    box(P, P.mul(M, P.T(30, 12.2, dz)), [20, 1.1, 1.1], G_DARK);
  }
  if (fireAmt > 0.05) {
    P.drawExplosion(M[12] - 58, 12, M[14], 14 * fireAmt, fireAmt);
  }
}

window.renderClean = function(key, t) {
  const P = window.Previs3D;
  if (key === 'M02') {
    // 4.0s BLISTERING LOW-WATER SKIM WHIP-BY PAST 65m DESTROYER TOWARD 600m VOLCANIC REEF (NO CLIPPING!)
    const p = t / 4.0;
    const slap = Math.sin(t * 28) * 0.45 + Math.sin(t * 63) * 0.16;
    const surge = Math.pow(p, 1.15);
    const eye = [
      P.lerp(-165, 130, surge),
      P.lerp(6.5, 9.5, p) + slap,
      P.lerp(42, 18, P.ss(0, 4.0, t)) + Math.cos(t * 19) * 0.35
    ];
    const tgt = [
      P.lerp(45, 480, surge),
      P.lerp(24, 58, p),
      P.lerp(-10, -35, p)
    ];
    const fov = P.lerp(48, 56, P.ss(0.2, 3.4, t));
    P.beginFrame(eye, tgt, fov, t * 2.6, 1700);

    // 600m Jagged Black Volcanic Sea Reef looming center-right (sharp lightning flash at t=2.55s!)
    P.drawReef(P.mul(P.T(500, 0, -45), P.RY(-0.32)), 0.0);
    if (t > 2.40 && t < 2.88) {
      const boltA = Math.exp(-Math.abs(t - 2.58) * 14);
      P.seg([530, 410, -70], [505, 220, -55], 3.6, G_WHITE, 1.0, boltA);
      P.seg([505, 220, -55], [525, 105, -50], 2.4, G_WHITE, 1.0, boltA);
    }

    // 65m Stealth Assault Destroyer cleanly on the left foreground whipping rapidly past left edge!
    const shipX = -55 - t * 28;
    const shipPitch = Math.sin(t * 3.8) * 0.04;
    const Mship = P.mul(P.T(shipX, 2.0 + Math.sin(t * 3.5) * 0.8, -14), P.mul(P.RY(Math.PI * 0.90), P.RZ(shipPitch)));
    drawStealthDestroyerClean(P, Mship);

    // Crisp fast surface wake foam streaks rushing past lens (no mushroom spheres!)
    for (let w = 0; w < 14; w++) {
      const wx = ((460 - (t * 155 + w * 48)) % 600) - 110;
      const wz = -35 + ((w * 29) % 105);
      box(P, P.T(wx, 0.5, wz), [26, 0.8, 3.2], [0.55, 0.62, 0.70]);
    }
    return;
  }

  if (key === 'M17') {
    // 4.0s APOCALYPTIC SUPERSONIC TOTAL SALVO — ALL UNITS CLEANLY IN FRAME matching M17_giga_total_salvo_start.png!
    const fire = t >= 0.35;
    const fdt = fire ? t - 0.35 : 0;
    const shake = fire ? (Math.exp(-fdt * 1.4) * 4.2 + 0.8) * Math.sin(t * 92) : Math.sin(t * 24) * 0.15;
    const shakeY = fire ? (Math.exp(-fdt * 1.5) * 3.0 + 0.6) * Math.cos(t * 78) : 0;

    const push = P.ss(0.0, 4.0, t);
    const eye = [
      P.lerp(-470, -395, push) + shake,
      P.lerp(42, 48, push) + shakeY,
      P.lerp(245, 205, push)
    ];
    const tgt = [
      P.lerp(55, 30, push),
      P.lerp(82, 76, push),
      P.lerp(15, 5, push)
    ];
    P.beginFrame(eye, tgt, P.lerp(52, 56, push), t * 1.8, 2200);

    // CENTERPIECE: 240m Sea Giga-Fortress
    const charge = fire ? 1.0 : P.ss(0.0, 0.35, t);
    P.drawGigaSea(P.T(150, 4, -15), charge);

    // UPPER-RIGHT: 110m Air Giga-Fortress Head (100% uncropped inside upper-right frame!)
    const headY = 148 - P.ss(0, 4, t) * 10 + (fire ? Math.exp(-fdt * 5) * 5 : 0);
    P.drawGigaAir(P.T(210, headY, -25), charge);

    // FLANKING 125m Shogun Battleships (left foreground & right foreground)
    const sh1Fire = fire && ((fdt % 0.85) < 0.22) ? 1.0 - ((fdt % 0.85) / 0.22) : 0;
    const sh2Fire = fire && (((fdt + 0.38) % 0.85) < 0.22) ? 1.0 - (((fdt + 0.38) % 0.85) / 0.22) : 0;
    drawShogunClean(P, P.mul(P.T(-65, 3, 95), P.RY(Math.PI * 0.92)), sh1Fire);
    drawShogunClean(P, P.mul(P.T(215, 3, 120), P.RY(Math.PI * 0.90)), sh2Fire);

    // 76m Naginata Cruiser center-front anchor
    P.drawNaginata(P.mul(P.T(95, 2, 130), P.RY(Math.PI * 0.95)));

    // 0.35s: BLISTERING 5-FRAME SUPERSONIC THERMAL BEAM STRIKE diagonally across left sky to ocean horizon!
    if (fire) {
      const bLen = Math.min(720, fdt * 3600);
      const p1 = [170, headY - 18, -25];
      const dx = -0.94, dy = -0.22, dz = 0.24;
      const p2 = [p1[0] + dx * bLen, Math.max(4, p1[1] + dy * bLen), p1[2] + dz * bLen];
      const pulse = 1.0 + Math.sin(t * 110) * 0.16;
      P.seg(p1, p2, 11 * pulse, G_BEAM, 1.0, 0.92);
      P.seg(p1, p2, 5.2 * pulse, G_WHITE, 1.0, 0.98);

      if (fdt >= 0.16) {
        const idt = fdt - 0.16;
        const detR = Math.min(85, 22 + idt * 50);
        P.drawExplosion(p2[0], 12, p2[2], detR, 0.92);
      }

      // 64 HIGH-VELOCITY ARCING ROCKETS & SHELLS streaking right-to-left at blazing speed!
      for (let r = 0; r < 64; r++) {
        const launchDelay = (r % 16) * 0.075 + Math.floor(r / 16) * 0.55;
        const rt = fdt - launchDelay;
        if (rt > 0 && rt < 1.35) {
          const fromGiga = (r % 3 !== 0);
          const sx = fromGiga ? (140 + ((r * 19) % 85) - 40) : (r % 2 === 0 ? -70 : 200);
          const sy = fromGiga ? (22 + (r % 4) * 9) : 14;
          const sz = fromGiga ? (-45 + ((r * 23) % 70)) : (r % 2 === 0 ? 95 : 120);
          const vx = -480 - (r % 5) * 45;
          const ex = sx + rt * vx;
          const ey = sy + Math.sin(Math.min(1, rt * 1.05) * Math.PI) * (75 + (r % 4) * 24) - rt * 22;
          const ez = sz + ((r % 7) - 3) * 14 * rt;
          const tx = ex - vx * 0.22;
          const ty = ey - 10;
          P.seg([tx, Math.max(2, ty), ez], [ex, Math.max(2, ey), ez], 2.0, G_SMOKE, 1.0, 0.72);
          P.seg([ex - vx * 0.06, Math.max(2, ey - 2), ez], [ex, Math.max(2, ey), ez], 1.5, G_FIRE, 1.0, 0.96);
          P.seg([ex - vx * 0.025, Math.max(2, ey), ez], [ex, Math.max(2, ey), ez], 0.9, G_WHITE, 1.0, 0.98);
        }
      }
    }
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9243;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', '--use-gl=angle', '--use-angle=metal', '--enable-webgl',
  '--ignore-gpu-blocklist', '--hide-scrollbars', '--window-size=1280,720',
  `--remote-debugging-port=${port}`, 'about:blank',
], { stdio: 'ignore' });

async function waitCDP() {
  for (let i = 0; i < 40; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find(x => x.type === 'page');
      if (page?.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise(r => setTimeout(r, 150));
  }
  throw new Error('CDP timeout');
}

let ws;
try {
  const wsUrl = await waitCDP();
  ws = new WebSocket(wsUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let seq = 1;
  const pending = new Map();
  ws.onmessage = (ev) => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) {
      const { res, rej } = pending.get(m.id);
      pending.delete(m.id);
      if (m.error) rej(new Error(m.error.message));
      else res(m.result);
    }
  };
  const send = (method, params={}) => new Promise((res, rej) => {
    const id = seq++; pending.set(id, { res, rej });
    ws.send(JSON.stringify({ id, method, params }));
  });

  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `file://${HTML_PATH}` });
  await new Promise(r => setTimeout(r, 700));

  const FPS = 24, TOTAL = 96; // Exact 4.0s
  for (const key of ['M02', 'M17']) {
    const sDir = path.join(TMP_DIR, key);
    fs.mkdirSync(sDir, { recursive: true });
    for (let f = 0; f < TOTAL; f++) {
      const t = f / FPS;
      const ev = await send('Runtime.evaluate', { expression: `window.renderClean('${key}', ${t.toFixed(4)});` });
      if (ev.exceptionDetails) throw new Error(`${key} f=${f}: ` + JSON.stringify(ev.exceptionDetails));
      const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
      fs.writeFileSync(path.join(sDir, `f_${String(f).padStart(4,'0')}.jpg`), Buffer.from(data, 'base64'));
    }
    const mp4 = path.join(OUT_DIR, `clean_motion_${key}_4s.mp4`);
    execFileSync('ffmpeg', [
      '-y', '-v', 'error', '-framerate', '24', '-i', path.join(sDir, 'f_%04d.jpg'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', mp4,
    ], { stdio: 'inherit' });

    // Build 4-frame motion strip (0.2s, 1.0s, 2.2s, 3.4s) for visual QA
    const strip = path.join(OUT_DIR, `strip_clean_motion_${key}.jpg`);
    execFileSync('ffmpeg', [
      '-y', '-v', 'error',
      '-i', path.join(sDir, 'f_0005.jpg'),
      '-i', path.join(sDir, 'f_0024.jpg'),
      '-i', path.join(sDir, 'f_0052.jpg'),
      '-i', path.join(sDir, 'f_0082.jpg'),
      '-filter_complex', '[0:v]scale=480:270[a];[1:v]scale=480:270[b];[2:v]scale=480:270[c];[3:v]scale=480:270[d];[a][b][c][d]hstack=inputs=4[out]',
      '-map', '[out]', '-q:v', '2', strip,
    ], { stdio: 'inherit' });
    fs.rmSync(sDir, { recursive: true, force: true });
    console.log(`RENDERED ${mp4} + ${strip}`);
  }
} finally {
  try { ws?.close(); } catch {}
  chrome.kill('SIGTERM');
}
