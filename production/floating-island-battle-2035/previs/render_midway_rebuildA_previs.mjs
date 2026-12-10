#!/usr/bin/env node
/**
 * MIDWAY (2019) REBUILD A — Deck-Level 1.7m Eye-Level High-Velocity 3D Previs
 * Zero-HUD, Zero-Text, 1280x720 @ 24fps .mp4 clips:
 *   1. clean_motion_A1_deck_whipby_3s.mp4       — Standing 1.7m on Naginata wet deck behind sailors: bomber explodes from tiny dot to FILLING 100% SKY overhead in 0.45s + black oil deluge hits camera!
 *   2. clean_motion_A3_rocket_deck_flash_3s.mp4 — Crouched 1.2m on oil-slick deck looking left: 0.7s stillness -> 9-frame supersonic rocket screams straight past/into superstructure -> BLINDING WHITE SHOCKWAVE & CAMERA KNOCKBACK!
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/clean_motion';
const TMP_DIR = path.join(OUT_DIR, '_tmp_midwayA');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_midwayA.html');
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

const G_DARK   = [0.15, 0.18, 0.22];
const G_MID    = [0.38, 0.42, 0.46];
const G_LIGHT  = [0.58, 0.62, 0.66];
const G_OIL    = [0.03, 0.03, 0.04];
const G_CRIM   = [0.46, 0.16, 0.15];
const G_WHITE  = [1.00, 1.00, 1.00];
const G_FIRE   = [1.00, 0.50, 0.14];
const G_FIRE2  = [1.00, 0.80, 0.35];
const G_SMOKE  = [0.14, 0.15, 0.17];

const box = (P, M, sz, c, em = 0, al = 1) => P.draw(P.BOX, P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const sph = (P, M, r,  c, em = 0, al = 1) => P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, em, al);

function drawDeckForeground(P, oilCoat) {
  // Wet steel foredeck of Naginata Cruiser at Y = 5.0m (camera stands at Y = 6.7m = 1.7m human eye level!)
  const deckC = [P.lerp(0.32, 0.04, oilCoat), P.lerp(0.36, 0.04, oilCoat), P.lerp(0.40, 0.05, oilCoat)];
  box(P, P.T(0, 4.7, 0), [68, 0.6, 18], deckC);
  // 1.1m steel guardrails & stanchions right in front of camera for HUGE foreground parallax!
  box(P, P.T(0, 6.1, -8.5), [64, 0.09, 0.09], G_DARK);
  box(P, P.T(0, 5.55, -8.5), [64, 0.07, 0.07], G_DARK);
  for (let x = -28; x <= 28; x += 3.5) {
    box(P, P.T(x, 5.55, -8.5), [0.09, 1.15, 0.09], G_DARK);
  }
  // Forward armored turret & towering bridge superstructure on the right (+X = +16..+36)
  box(P, P.T(12, 6.8, -1.5), [7.5, 3.2, 5.8], oilCoat > 0.5 ? G_DARK : G_MID);
  box(P, P.T(5, 7.2, -1.5), [10.0, 0.7, 0.7], G_DARK);
  box(P, P.T(28, 12.5, 0), [16, 15.0, 12], oilCoat > 0.5 ? G_DARK : G_LIGHT);
  box(P, P.T(29, 22.0, 0), [9, 7.0, 8], G_CRIM);
  box(P, P.T(29, 29.0, 0), [2.5, 9.0, 2.5], G_DARK);

  // 3 terrified 1.75m Empire deck sailors right in foreground!
  for (const [sx, sz, h] of [[-4.2, -5.8, 1.75], [-1.8, -6.5, 1.70], [2.4, -5.2, 1.78]]) {
    box(P, P.T(sx, 5.0 + h * 0.45, sz), [0.55, h * 0.85, 0.40], G_DARK);
    sph(P, P.T(sx, 5.0 + h * 0.94, sz), 0.24, G_MID); // helmet
  }
}

function drawDesolaterMassive(P, M) {
  // 28m rugged twin-boom Soviet bomber (nose facing +X, flying violently LEFT -> RIGHT!)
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

window.renderMidway = function(key, t) {
  const P = window.Previs3D;

  // =========================================================================
  // A1_v3 (3.0s): TRUE NONLINEAR DEPTH ACCELERATION + IMPERIAL WARRIORS FIRING BACK!
  // Far-left diving inward through rising AA tracers & flak (0.0-0.9s) ->
  // EXPONENTIAL OPTICAL EXPLOSION roaring 10m straight overhead (0.9-1.45s) + black oil deluge!
  // =========================================================================
  if (key === 'A1') {
    const passT = 1.25; // Exact moment bomber blasts 10m directly overhead!
    const distFromPass = Math.abs(t - passT);
    const roarShake = Math.exp(-distFromPass * 5.2) * 0.55 * Math.sin(t * 115);
    const roarShakeY = Math.exp(-distFromPass * 5.2) * 0.42 * Math.cos(t * 96);

    // Handheld camera crouched behind firing Imperial Warriors: tracks far-left diving bomber, then WHIPS violently upward & right as it explodes overhead!
    const whip = P.ss(0.85, 1.55, t);
    const duckDown = P.ss(1.55, 2.35, t);
    const eye = [
      -9.5 + roarShake,
      6.55 + roarShakeY - duckDown * 0.6,
      1.8
    ];
    const tgt = [
      P.lerp(-52, 42, whip),
      P.lerp(18, 34, Math.sin(whip * Math.PI)) - duckDown * 18 + 6,
      P.lerp(-42, -5, whip)
    ];
    const fov = P.lerp(52, 76, Math.sin(whip * Math.PI)); // Tele-to-wide visceral expansion!
    P.beginFrame(eye, tgt, fov, t * 2.2, 1600);

    const oilCoat = P.ss(1.10, 1.85, t);
    drawDeckForeground(P, oilCoat);

    // ACTIVE COUNTER-FIRE! Rising orange-white rifle & deck AA tracer streaks + flak bursts firing UP-LEFT at the incoming bomber (0.0 -> 1.15s)!
    if (t < 1.30) {
      for (let r = 0; r < 14; r++) {
        const rp = ((t * 4.8 + r * 0.19) % 1.0);
        const sx = -4.2 + (r % 3) * 3.2;
        const sy = 6.2;
        const sz = -5.5;
        const ex = -165 + (r % 5) * 28;
        const ey = 46 + (r % 4) * 14;
        const ez = -75 + (r % 3) * 18;
        const p1 = [P.lerp(sx, ex, rp), P.lerp(sy, ey, rp), P.lerp(sz, ez, rp)];
        const p2 = [P.lerp(sx, ex, Math.min(1, rp + 0.16)), P.lerp(sy, ey, Math.min(1, rp + 0.16)), P.lerp(sz, ez, Math.min(1, rp + 0.16))];
        P.seg(p1, p2, 0.24, G_FIRE2, 1.0, 0.95);
      }
      // Bursting dark AA flak puffs near the approaching bomber!
      P.drawFlak(-115, 36, -55, 8.5, (t % 0.4 < 0.12) ? 0.9 : 0.0);
      P.drawFlak(-70, 28, -32, 7.5, ((t + 0.2) % 0.4 < 0.12) ? 0.9 : 0.0);
    }

    // TRUE 3D DEPTH PLUNGE: Bomber starts FAR LEFT-BACK (-270, 48, -110) and accelerates exponentially INTO FOREGROUND right over camera!
    if (t < 1.85) {
      const p = t / 1.75;
      const accel = Math.pow(p, 1.38); // Nonlinear acceleration curve!
      const bx = P.lerp(-270, 145, accel);
      const by = P.lerp(48, 15.5, P.ss(0.0, 1.25, t)) + P.ss(1.25, 1.80, t) * 32;
      const bz = P.lerp(-115, 6, accel); // Plunges straight from deep background OVER the deck!
      const yaw = -0.34; // Diagonal inward dive vector left-back -> right-front!
      const pitch = -0.18 * (1.0 - P.ss(0.95, 1.35, t)) + P.ss(1.25, 1.75, t) * 0.34;
      const bank = -0.26 + P.ss(0.95, 1.65, t) * 0.65;
      const Mb = P.mul(P.T(bx, by, bz), P.mul(P.RY(yaw), P.mul(P.RZ(pitch), P.RX(bank))));
      drawDesolaterMassive(P, Mb);
    }

    // Thick black crude oil torrent slamming down right as bomber roars overhead (t = 0.90 -> 1.95s)!
    for (let d = 0; d < 120; d++) {
      const emitT = 0.85 + (d / 120) * 0.65;
      const dt = t - emitT;
      if (dt > 0 && dt < 0.65) {
        const ep = emitT / 1.75;
        const ea = Math.pow(ep, 1.38);
        const ex = P.lerp(-270, 145, ea);
        const ey = P.lerp(46, 13.5, P.ss(0.0, 1.25, emitT)) + P.ss(1.25, 1.80, emitT) * 32;
        const ez = P.lerp(-115, 6, ea);
        const px = ex + dt * 45 + ((d * 17) % 7 - 3);
        const py = Math.max(5.0, ey - dt * dt * 55 - dt * 14);
        const pz = Math.min(-3.0, ez + dt * 14);
        P.seg([px - 1.6, py + 3.4, pz], [px, py, pz], 0.36, G_OIL, 0.0, 0.90);
      }
    }
    return;
  }

  // =========================================================================
  // A3 (3.0s): CROUCHED 1.2m ON OIL-DRENCHED DECK LOOKING LEFT ->
  // 0.70s STILLNESS -> 9-FRAME SUPERSONIC ROCKET SCREAMS PAST LENS ->
  // BLINDING WHITE SHOCKWAVE & VIOLENT CAMERA KNOCKBACK!
  // =========================================================================
  if (key === 'A3') {
    const launchT = 0.65;
    const hitT = 1.05; // 9.6 frames (0.40s) from distant speck straight past camera into superstructure!
    const hit = t >= hitT;
    const hdt = hit ? (t - hitT) : 0;

    // Violent whip-pan right following rocket past camera + massive knockback roll on impact!
    const trackWhip = P.ss(0.82, 1.10, t);
    const knockX = hit ? Math.exp(-hdt * 2.5) * 4.8 * Math.sin(t * 125) : 0;
    const knockY = hit ? Math.exp(-hdt * 2.5) * 3.2 * Math.cos(t * 108) : 0;

    const eye = [
      -12.5 + knockX,
      6.35 + knockY,
      -2.2
    ];
    const tgt = [
      P.lerp(-58, 26, trackWhip),
      P.lerp(7.5, 11.5, trackWhip) + (hit ? Math.min(8, hdt * 12) : 0),
      P.lerp(-14, -1.5, trackWhip)
    ];
    P.beginFrame(eye, tgt, P.lerp(56, 72, trackWhip), t * 1.6, 1500);

    // Oil-blackened Naginata foredeck + terrified sailors right in foreground!
    drawDeckForeground(P, 1.0);

    // 9-FRAME SUPERSONIC ROCKET screaming straight from far left horizon -> 3m past camera lens -> slams midships superstructure!
    if (t >= launchT && t <= hitT + 0.04) {
      const rp = Math.min(1.0, (t - launchT) / (hitT - launchT));
      const pStart = [-260, 19, -38];
      const pEnd   = [22, 11.5, -1.5];
      // Accelerating optical expansion as it whips past camera!
      const rx = P.lerp(pStart[0], pEnd[0], rp);
      const ry = P.lerp(pStart[1], pEnd[1], rp);
      const rz = P.lerp(pStart[2], pEnd[2], rp);
      const tx = P.lerp(pStart[0], pEnd[0], Math.max(0, rp - 0.28));
      const ty = P.lerp(pStart[1], pEnd[1], Math.max(0, rp - 0.28));
      const tz = P.lerp(pStart[2], pEnd[2], Math.max(0, rp - 0.28));
      P.seg([tx, ty, tz], [rx, ry, rz], 0.95, G_SMOKE, 0.25, 0.85);
      P.seg([P.lerp(tx, rx, 0.70), P.lerp(ty, ry, 0.70), P.lerp(tz, rz, 0.70)], [rx, ry, rz], 1.15, G_FIRE, 1.0, 0.98);
      P.seg([P.lerp(tx, rx, 0.88), P.lerp(ty, ry, 0.88), P.lerp(tz, rz, 0.88)], [rx, ry, rz], 0.85, G_WHITE, 1.0, 1.0);
    }

    // BLINDING WHITE SHOCKWAVE & ROARING DECK-ENGULFING FIRE WALL!
    if (hit) {
      if (hdt < 0.25) {
        sph(P, P.T(14, 11, -2), 10 + hdt * 180, G_WHITE, 1.0, Math.max(0, 1.0 - hdt * 3.8));
      }
      P.drawExplosion(18, 12 + hdt * 8, -2, Math.min(48, 8 + hdt * 62), 0.96);
      if (hdt > 0.12) {
        P.drawExplosion(2, 9 + hdt * 6, -3, Math.min(36, (hdt - 0.12) * 58), 0.94);
      }
    }
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9245;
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
  const JOBS = [
    { key: 'A1', name: 'clean_motion_A1_deck_whipby_3s',       dur: 3.0 },
    { key: 'A3', name: 'clean_motion_A3_rocket_deck_flash_3s', dur: 3.0 },
  ];

  for (const job of JOBS) {
    const frames = Math.round(job.dur * FPS);
    const fdir = path.join(TMP_DIR, job.key);
    fs.rmSync(fdir, { recursive: true, force: true });
    fs.mkdirSync(fdir, { recursive: true });
    for (let f = 0; f < frames; f++) {
      const t = f / FPS;
      await cdp.send('Runtime.evaluate', { expression: `window.renderMidway('${job.key}', ${t.toFixed(5)});` });
      const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
      fs.writeFileSync(path.join(fdir, `f_${String(f).padStart(4, '0')}.jpg`), Buffer.from(shot.data, 'base64'));
    }
    const outMp4 = path.join(OUT_DIR, `${job.name}.mp4`);
    execFileSync('ffmpeg', [
      '-y', '-framerate', String(FPS), '-i', path.join(fdir, 'f_%04d.jpg'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', outMp4,
    ], { stdio: 'ignore' });

    const strip = path.join(OUT_DIR, `strip_${job.name}.jpg`);
    execFileSync('ffmpeg', [
      '-y', '-i', outMp4,
      '-vf', "select='eq(n,4)+eq(n,14)+eq(n,22)+eq(n,30)+eq(n,44)+eq(n,64)',scale=426:240,tile=3x2",
      '-frames:v', '1', '-q:v', '3', strip,
    ], { stdio: 'ignore' });
    console.log('Rendered:', outMp4, '| Strip:', strip);
  }
  cdp.close();
} finally {
  chrome.kill('SIGKILL');
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
