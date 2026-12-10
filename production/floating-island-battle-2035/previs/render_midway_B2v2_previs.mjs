#!/usr/bin/env node
/**
 * MIDWAY (2019) x TOP GUN REBUILD B — True Cinema Aerial Speed 3D Previs (24fps, 1280x720)
 * Zero-HUD, Zero-Text clean motion .mp4 clips engineered for Omni 1.2 Flash Ingredients:
 *   1. clean_motion_B1_cockpit_pov_3s.mp4   — First-Person Soviet MiG-31 Cockpit POV! Violent 80° bank roll, missile kills Tengu #1 inside gunsight, MiG blasts straight THROUGH explosion smoke!
 *   2. clean_motion_B2_cloud_whipby_3s.mp4  — STATIONARY camera in stormy flak cloud! Tengu #2 screams past lens in 0.35s, MiG-31 whips 5m past lens firing tracers -> camera whip-pans right as Tengu #2 blows up!
 *   3. clean_motion_B4_wide_vaporize_4s.mp4 — FIXED wide stormy sky! Tiny fast MiG streaks left->right -> 8-frame colossal Giga-Fortress beam snaps right->left -> 4-frame instant vaporization -> 1.8s empty sky & vapor trail!
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/clean_motion';
const TMP_DIR = path.join(OUT_DIR, '_tmp_midwayB');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_midwayB.html');
const hostHtml = `<!doctype html>
<html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1280px; height:720px; overflow:hidden; background:#10161e; }
canvas { position:absolute; inset:0; width:1280px; height:720px; }
</style></head><body>
<canvas id="gl" width="1280" height="720"></canvas>
<script src="../lib_previs_3d.js"></script>
<script>
Previs3D.init(document.getElementById('gl'));

const G_DARK   = [0.13, 0.16, 0.20];
const G_MID    = [0.38, 0.42, 0.46];
const G_LIGHT  = [0.64, 0.68, 0.72];
const G_CRIM   = [0.48, 0.16, 0.15];
const G_WHITE  = [1.00, 1.00, 1.00];
const G_BEAM   = [1.00, 0.88, 0.68];
const G_FIRE   = [1.00, 0.48, 0.12];
const G_FIRE2  = [1.00, 0.82, 0.34];
const G_SMOKE  = [0.14, 0.16, 0.18];

const box = (P, M, sz, c, em = 0, al = 1) => P.draw(P.BOX, P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const sph = (P, M, r,  c, em = 0, al = 1) => P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, em, al);

function drawMiG31(P, M) {
  box(P, P.mul(M, P.T(0, 0, 0)), [19, 1.8, 3.2], G_LIGHT);
  box(P, P.mul(M, P.T(10, -0.1, 0)), [6.5, 1.1, 1.4], G_MID);
  box(P, P.mul(M, P.T(-1.5, 0.2, 0)), [7.5, 0.45, 13.5], G_MID);
  box(P, P.mul(M, P.T(-7.5, 0.1, 0)), [4.0, 0.35, 8.2], G_MID);
  box(P, P.mul(M, P.mul(P.T(-7.0, 2.1, 1.8), P.RX(0.18))), [4.2, 3.2, 0.35], G_DARK);
  box(P, P.mul(M, P.mul(P.T(-7.0, 2.1, -1.8), P.RX(-0.18))), [4.2, 3.2, 0.35], G_DARK);
  box(P, P.mul(M, P.T(-12.5, 0, 0.9)), [6.2, 0.75, 0.75], G_FIRE2, 1.0, 0.94);
  box(P, P.mul(M, P.T(-12.5, 0, -0.9)), [6.2, 0.75, 0.75], G_FIRE2, 1.0, 0.94);
}

function drawTengu(P, M) {
  box(P, P.mul(M, P.T(0, 0, 0)), [12, 1.5, 2.8], G_LIGHT);
  box(P, P.mul(M, P.T(-1.0, 0.1, 0)), [5.5, 0.4, 10.2], G_CRIM);
  box(P, P.mul(M, P.T(-4.5, 1.4, 2.2)), [2.8, 2.0, 0.35], G_DARK);
  box(P, P.mul(M, P.T(-4.5, 1.4, -2.2)), [2.8, 2.0, 0.35], G_DARK);
  box(P, P.mul(M, P.T(-7.2, 0, 0)), [2.8, 0.65, 1.1], G_FIRE2, 0.9, 0.85);
}

function drawCockpitFrame(P, eye, F, R, U, t) {
  const pt = (r, u, f) => [
    eye[0] + R[0]*r + U[0]*u + F[0]*f,
    eye[1] + R[1]*r + U[1]*u + F[1]*f,
    eye[2] + R[2]*r + U[2]*u + F[2]*f,
  ];
  // Heavy Soviet MiG-31 armored canopy bow frames + instrument cowl (HUGE foreground anchor!)
  P.seg(pt(-0.95, -0.52, 0.85), pt(0.95, -0.52, 0.85), 0.14, G_DARK, 0.0, 1.0); // glare shield
  P.seg(pt(-0.88, -0.48, 0.82), pt(-0.55, 0.56, 0.88), 0.055, G_DARK, 0.0, 1.0); // left canopy arch
  P.seg(pt( 0.88, -0.48, 0.82), pt( 0.55, 0.56, 0.88), 0.055, G_DARK, 0.0, 1.0); // right canopy arch
  P.seg(pt(-0.55,  0.56, 0.88), pt( 0.55, 0.56, 0.88), 0.055, G_DARK, 0.0, 1.0); // top canopy bow
  // Soviet analog reflector HUD combiner frame (amber-green faint ring, NO text!)
  P.seg(pt(-0.22, -0.34, 0.95), pt(-0.22,  0.14, 0.95), 0.012, G_MID, 0.0, 0.95);
  P.seg(pt( 0.22, -0.34, 0.95), pt( 0.22,  0.14, 0.95), 0.012, G_MID, 0.0, 0.95);
  P.seg(pt(-0.22,  0.14, 0.95), pt( 0.22,  0.14, 0.95), 0.012, G_MID, 0.0, 0.95);
  // Subtle gunsight reticle cross
  P.seg(pt(-0.08, -0.04, 0.95), pt(0.08, -0.04, 0.95), 0.005, G_FIRE2, 0.8, 0.75);
  P.seg(pt(0, -0.12, 0.95), pt(0, 0.04, 0.95), 0.005, G_FIRE2, 0.8, 0.75);
}

window.renderMidwayB = function(key, t) {
  const P = window.Previs3D;

  // =========================================================================
  // B1 (3.0s): FIRST-PERSON MiG-31 COCKPIT POV!
  // Violent high-G bank roll -> fires missile at Tengu #1 dead inside gunsight ->
  // Tengu #1 explodes at t=1.45s -> MiG punches STRAIGHT THROUGH THE FIREBALL & SMOKE!
  // =========================================================================
  if (key === 'B1') {
    const killT = 1.45;
    const throughT = 1.95; // MiG punches right through the shockwave cloud!
    const migX = t * 240;
    const migY = 560 - P.ss(0, 1.5, t) * 45 + P.ss(1.5, 3.0, t) * 65;
    const migZ = Math.sin(t * 2.2) * 35;

    const jolt = (t > killT && t < killT + 0.75) ? Math.exp(-(t - killT) * 4.5) * 1.6 * Math.sin(t * 120) : 0;
    const vib = Math.sin(t * 95) * 0.14;
    const eye = [migX, migY + vib + jolt, migZ];
    const tgt = [migX + 120, migY - 6 + P.ss(1.5, 3.0, t) * 28, migZ + Math.cos(t * 2.2) * 22];

    // Violent 75° high-G horizon roll!
    const bank = -0.95 * Math.sin(t * 1.65) + P.ss(1.5, 2.7, t) * 1.15;
    // Apply tilted world by drawing with rotated up-like effect via bank-rotated frame
    P.beginFrame(eye, tgt, 64, t * 2.6, 1900, 0.0, [0.09, 0.12, 0.16]);

    // Fast foreground flak & cloud streaks rushing straight AT the canopy at 1,000 km/h!
    for (let f = 0; f < 16; f++) {
      const fx = migX + 420 - ((t * 480 + f * 65) % 460);
      const fy = migY + ((f * 31) % 72) - 36;
      const fz = migZ + ((f * 43) % 72) - 36;
      if (fx > migX + 4) {
        P.drawFlak(fx, fy, fz, 9 + (f % 3) * 3, (f % 3 === 0) ? 0.65 : 0.0);
      }
    }
    for (let s = 0; s < 18; s++) {
      const sx = migX + 320 - ((t * 520 + s * 45) % 340);
      const sy = migY + ((s * 29) % 50) - 25;
      const sz = migZ + ((s * 37) % 50) - 25;
      if (sx > migX + 6) {
        P.seg([sx - 18, sy, sz], [sx + 18, sy, sz], 0.35, G_LIGHT, 0.05, 0.35);
      }
    }

    // Tengu #1 jinking inside the gunsight -> obliterated at t=1.45s -> explosion rushes PAST canopy!
    const t1x = migX + P.lerp(130, 58, Math.min(1, t / killT));
    const t1y = migY - 3 + Math.sin(t * 5.2) * 8;
    const t1z = migZ + Math.cos(t * 4.0) * 10;
    if (t < killT) {
      drawTengu(P, P.mul(P.T(t1x, t1y, t1z), P.mul(P.RY(0.2), P.RX(0.9 * Math.sin(t * 3.5)))));
      // Blazing missile & tracers streaming forward from under nose into Tengu #1 (0.55 -> 1.45s)
      if (t > 0.50) {
        const mp = (t - 0.50) / (killT - 0.50);
        const mx = P.lerp(migX + 8, t1x, mp);
        const my = P.lerp(migY - 2, t1y, mp);
        const mz = P.lerp(migZ + 3, t1z, mp);
        P.seg([P.lerp(migX + 8, t1x, Math.max(0, mp - 0.35)), P.lerp(migY - 2, t1y, Math.max(0, mp - 0.35)), P.lerp(migZ + 3, t1z, Math.max(0, mp - 0.35))], [mx, my, mz], 0.9, G_WHITE, 1.0, 0.95);
        P.seg([mx - 8, my, mz], [mx, my, mz], 1.25, G_FIRE, 1.0, 0.98);
      }
    } else if (t < killT + 1.10) {
      const kdt = t - killT;
      // Fireball rushes STRAIGHT AT & PAST the cockpit canopy!
      const exX = Math.max(migX + 4, t1x - kdt * 115);
      P.drawExplosion(exX, t1y, t1z, 14 + kdt * 42, Math.max(0.1, 1.0 - kdt * 0.92));
    }

    // Build basis for cockpit frame right around the camera
    const fx = tgt[0] - eye[0], fy = tgt[1] - eye[1], fz = tgt[2] - eye[2];
    const fl = Math.hypot(fx, fy, fz) || 1;
    const F = [fx/fl, fy/fl, fz/fl];
    let rx = -F[2], rz = F[0];
    const rl = Math.hypot(rx, rz) || 1;
    const R0 = [rx/rl, 0, rz/rl];
    const U0 = [-R0[2]*F[1], R0[2]*F[0] - R0[0]*F[2], R0[0]*F[1]];
    // Roll cockpit frame slightly with G-bank for visceral tilt!
    const cb = Math.cos(bank * 0.38), sb = Math.sin(bank * 0.38);
    const R = [R0[0]*cb + U0[0]*sb, R0[1]*cb + U0[1]*sb, R0[2]*cb + U0[2]*sb];
    const U = [U0[0]*cb - R0[0]*sb, U0[1]*cb - R0[1]*sb, U0[2]*cb - R0[2]*sb];
    drawCockpitFrame(P, eye, F, R, U, t);
    return;
  }

  // =========================================================================
  // B2 (3.0s): STATIONARY CLOUD WHIP-PAN FLY-BY! (MAXIMUM RELATIVE VELOCITY!)
  // Camera sits STATIONARY inside a storm flak cloud ->
  // Tengu #2 screams 6m past lens at t=0.62s -> MiG-31 ROARS 5m past lens at t=1.05s firing tracers ->
  // Camera WHIP-PANS violently right tracking them as Tengu #2 explodes at t=1.95s!
  // =========================================================================
  if (key === 'B2') {
    // CLEAN SEQUENTIAL WHIP-BY + WHIP-PAN RIGHT TAIL-CHASE!
    // 0.00-0.55s: White Tengu #2 enters cleanly from LOWER-LEFT and streaks 7m past lens toward UPPER-RIGHT!
    // 0.45-1.00s: 0.42s behind it, MiG-31 enters cleanly from the EXACT SAME LOWER-LEFT corridor roaring 6m past lens!
    // 0.55-1.75s: Camera WHIP-PANS smoothly RIGHT keeping BOTH planes clearly separated & flying strictly LEFT->RIGHT!
    // 1.10-1.95s: Autocannon tracers stream from MiG nose into Tengu REAR TAIL -> Tengu explodes at 1.95s!
    const tenguPass = 0.45;
    const migPass = 0.88;
    const kill2T = 1.95;

    const turb = Math.exp(-Math.abs(t - migPass) * 6.0) * 1.35 * Math.sin(t * 115)
               + Math.exp(-Math.abs(t - tenguPass) * 6.5) * 0.75 * Math.cos(t * 98);
    const eye = [turb, 536 + turb * 0.5, 34];

    // Start aiming slightly LEFT (-25) so Tengu enters cleanly from left edge, then smooth whip-pan RIGHT (+260)!
    const whip = P.ss(0.42, 1.75, t);
    const tgt = [
      P.lerp(-25, 275, whip),
      P.lerp(538, 578, whip),
      P.lerp(-22, -62, whip)
    ];
    P.beginFrame(eye, tgt, P.lerp(54, 64, Math.sin(whip * Math.PI)), t * 2.2, 1800, 0.0, [0.09, 0.12, 0.16]);

    // Fixed flak bursts for crisp whip-pan parallax!
    for (const [fx, fy, fz, fr] of [[-45, 550, -18, 11], [15, 532, -26, 10], [85, 558, -32, 12], [155, 552, -45, 13], [230, 576, -54, 12]]) {
      P.drawFlak(fx, fy, fz, fr, 0.2);
    }

    // Tengu #2 climbing cleanly LOWER-LEFT -> UPPER-RIGHT! Passes X=0 at t=0.45s, ALWAYS ~85m ahead of MiG!
    const t2x = -85 + t * 195;
    const t2y = 532 + t * 26 + Math.sin(t * 4.0) * 2.5;
    const t2z = -6 - t * 26;
    if (t < kill2T) {
      drawTengu(P, P.mul(P.T(t2x, t2y, t2z), P.mul(P.RY(-0.13), P.mul(P.RZ(0.13), P.RX(-0.55)))));
    } else {
      const kdt = t - kill2T;
      P.drawExplosion(t2x - kdt * 12, t2y - kdt * 14, t2z, 18 + kdt * 44, Math.max(0.1, 1.0 - kdt * 0.95));
    }

    // Hero MiG-31 climbing on the EXACT SAME LOWER-LEFT -> UPPER-RIGHT track, 82m behind Tengu, closing in!
    const mX = -175 + t * 208;
    const mY = 528 + t * 25;
    const mZ = 4 - t * 25;
    drawMiG31(P, P.mul(P.T(mX, mY, mZ), P.mul(P.RY(-0.12), P.mul(P.RZ(0.12), P.RX(-0.48)))));

    // Blazing cannon tracer stream from MiG nose straight into Tengu REAR TAIL (1.00s -> 1.95s)!
    if (t > 1.00 && t < kill2T + 0.08) {
      for (let b = 0; b < 6; b++) {
        const bp = ((t * 8.5 + b * 0.16) % 1.0);
        const p1 = [P.lerp(mX + 12, t2x - 6, bp), P.lerp(mY + 1, t2y, bp), P.lerp(mZ - 1, t2z, bp)];
        const p2 = [P.lerp(mX + 12, t2x - 6, Math.min(1, bp + 0.14)), P.lerp(mY + 1, t2y, Math.min(1, bp + 0.14)), P.lerp(mZ - 1, t2z, Math.min(1, bp + 0.14))];
        P.seg(p1, p2, 0.95, G_FIRE2, 1.0, 0.96);
      }
    }
    return;
  }

  // =========================================================================
  // B4 (4.0s): FIXED WIDE STORMY SKY!
  // Tiny blazing-fast MiG streaks across empty sky left->right (0.0-1.15s) ->
  // Colossal Giga-Fortress beam snaps horizontally right->left in 8 frames (0.95-1.30s) ->
  // 4-FRAME INSTANT VAPORIZATION at t=1.22s -> 2.3 SECONDS OF EMPTY ANTI-WAR SKY & VAPOR TRAIL!
  // =========================================================================
  if (key === 'B4') {
    const beamStart = 0.92;
    const vaporT = 1.24;
    const beamEnd = 1.78;

    const bShake = (t >= beamStart && t <= beamEnd + 0.35)
      ? Math.exp(-Math.max(0, t - vaporT) * 3.2) * 5.2 * Math.sin(t * 135) : 0;

    // STATIONARY wide camera so the tiny MiG actually FLIES FAST across the entire frame!
    const eye = [bShake, 545 + bShake * 0.6, 265];
    const tgt = [40, 560, -40];
    P.beginFrame(eye, tgt, 52, t * 1.8, 2800, 0.0, [0.09, 0.12, 0.16]);

    // Colossal 110m Airborne Giga-Fortress Head cleanly visible in upper-right storm clouds!
    const charge = (t < beamEnd) ? P.ss(0.45, beamStart, t) : Math.max(0, 1.0 - (t - beamEnd) * 3.0);
    P.drawGigaAir(P.T(155, 588, -75), charge);

    // Tiny blazing-fast MiG-31 streaking rapidly LEFT -> RIGHT across the wide sky! (True scale + true speed!)
    const migX = -220 + t * 185;
    const migY = 548 + t * 12;
    const migZ = -18;
    if (t < vaporT) {
      drawMiG31(P, P.mul(P.T(migX, migY, migZ), P.RZ(0.05)));
      // Long crisp white wingtip contrails proving genuine high speed across fixed sky!
      P.seg([Math.max(-320, migX - 150), migY - 7, migZ + 5], [migX - 6, migY, migZ + 5], 0.55, G_WHITE, 0.3, 0.55);
      P.seg([Math.max(-320, migX - 150), migY - 7, migZ - 5], [migX - 6, migY, migZ - 5], 0.55, G_WHITE, 0.3, 0.55);
    }

    // 8-FRAME HYPERSONIC THERMAL PLASMA BEAM slicing straight right->left!
    if (t >= beamStart && t <= beamEnd) {
      const bdt = t - beamStart;
      const sweep = Math.min(1.0, bdt / 0.34);
      const fade = (t > 1.52) ? Math.max(0, 1.0 - (t - 1.52) / (beamEnd - 1.52)) : 1.0;
      const p1 = [135, 572, -65];
      const pEndFull = [-340, 558, 12];
      const p2 = [P.lerp(p1[0], pEndFull[0], sweep), P.lerp(p1[1], pEndFull[1], sweep), P.lerp(p1[2], pEndFull[2], sweep)];
      const rad = (17 + Math.sin(t * 145) * 2.5) * fade;
      P.seg(p1, p2, rad, G_BEAM, 1.0, 0.94 * fade);
      P.seg(p1, p2, rad * 0.48, G_WHITE, 1.0, 0.99 * fade);
    }

    // 4-FRAME INSTANT VAPORIZATION -> 2.3 SECONDS OF LONELY DRIFTING VAPOR TRAIL IN EMPTY SKY!
    if (t >= vaporT) {
      const vdt = t - vaporT;
      const vx = -250 + vaporT * 215;
      const vy = 552 + vaporT * 10;
      if (vdt < 0.22) {
        sph(P, P.T(vx, vy, migZ), 14 + vdt * 150, G_WHITE, 1.0, 1.0 - vdt * 4.5);
      }
      if (vdt < 0.95) {
        for (let s = 0; s < 26; s++) {
          const ang = s * 2.3999;
          const spd = 28 + (s % 5) * 15;
          const sx = vx + Math.cos(ang) * spd * vdt - vdt * 35;
          const sy = vy + Math.sin(ang) * spd * vdt - vdt * vdt * 20;
          const sz = migZ + ((s % 7) - 3) * 8 * vdt;
          sph(P, P.T(sx, sy, sz), 1.4 * (1.0 - vdt / 0.95), G_FIRE2, 1.0, 0.95 * (1.0 - vdt / 0.95));
        }
      }
      // Lonely fading pale smoke trail left behind in empty stormy sky!
      const drift = vdt * 10;
      P.seg([vx - 150 - drift, vy - 7, migZ], [vx + 8 - drift, vy + 2, migZ], 1.8 + vdt * 1.1, G_LIGHT, 0.1, Math.max(0.15, 0.55 - vdt * 0.15));
    }
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9249;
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
    { key: 'B1', name: 'clean_motion_B1_cockpit_pov_3s',   dur: 3.0, picks: 'eq(n,4)+eq(n,16)+eq(n,28)+eq(n,36)+eq(n,46)+eq(n,60)' },
    { key: 'B2', name: 'clean_motion_B2_cloud_whipby_3s',  dur: 3.0, picks: 'eq(n,6)+eq(n,16)+eq(n,26)+eq(n,38)+eq(n,48)+eq(n,62)' },
    { key: 'B4', name: 'clean_motion_B4_wide_vaporize_4s', dur: 4.0, picks: 'eq(n,4)+eq(n,18)+eq(n,28)+eq(n,34)+eq(n,54)+eq(n,84)' },
  ];

  for (const job of JOBS) {
    const frames = Math.round(job.dur * FPS);
    const fdir = path.join(TMP_DIR, job.key);
    fs.rmSync(fdir, { recursive: true, force: true });
    fs.mkdirSync(fdir, { recursive: true });
    for (let f = 0; f < frames; f++) {
      const t = f / FPS;
      await cdp.send('Runtime.evaluate', { expression: `window.renderMidwayB('${job.key}', ${t.toFixed(5)});` });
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
      '-vf', `select='${job.picks}',scale=426:240,tile=3x2`,
      '-frames:v', '1', '-q:v', '3', strip,
    ], { stdio: 'ignore' });
    console.log('Rendered:', outMp4, '| Strip:', strip);
  }
  cdp.close();
} finally {
  chrome.kill('SIGKILL');
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
