#!/usr/bin/env node
/**
 * Plan B Flagship 24fps Clean 3D Motion & Cadence Previs Renderer
 * Zero-HUD, Zero-Text, Full-Bleed 1280x720 @ 24fps .mp4 clips engineered for Omni 1.2 Flash Video Ingredients:
 *   1. clean_motion_S38A_oil_spill_4s.mp4   — Soviet Desolater bomber low oil dump + 2.1s EERIE DEAD STILLNESS
 *   2. clean_motion_S38B_oil_ignite_4s.mp4  — 1.2s eerie stillness + 8-frame supersonic rocket + INSTANT full-ship inferno
 *   3. clean_motion_S23_mig_dogfight_4s.mp4 — Blistering high-G MiG-31 vs Jet Tengus dogfight (Kills #1 & #2)
 *   4. clean_motion_S24_mig_vaporize_4s.mp4 — Ace Kill #3 + 0.7s breath + Giga-Fortress hypersonic beam INSTANT vaporization
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/clean_motion';
const TMP_DIR = path.join(OUT_DIR, '_tmp_planB');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_planB_cadence.html');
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

const G_DARK   = [0.16, 0.19, 0.23];
const G_MID    = [0.40, 0.44, 0.48];
const G_LIGHT  = [0.62, 0.65, 0.68];
const G_OIL    = [0.05, 0.05, 0.06];
const G_CRIM   = [0.46, 0.16, 0.15];
const G_WHITE  = [0.98, 0.98, 1.00];
const G_BEAM   = [1.00, 0.88, 0.68];
const G_FIRE   = [1.00, 0.48, 0.12];
const G_FIRE2  = [1.00, 0.76, 0.28];
const G_SMOKE  = [0.12, 0.13, 0.15];
const G_CLOUD  = [0.26, 0.30, 0.35];

const box  = (P, M, sz, c, em = 0, al = 1) => P.draw(P.BOX,    P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const cyl  = (P, M, sz, c, em = 0, al = 1) => P.draw(P.CYL,    P.mul(M, P.S(sz[0], sz[1], sz[2])), c, em, al);
const sph  = (P, M, r,  c, em = 0, al = 1) => P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, em, al);

function drawNaginataOil(P, M, oilAmt, burnAmt, t) {
  // 76m weathered Empire Naginata Cruiser (razor prow facing +X local, rotated to face left-front)
  const hullC = [
    P.lerp(0.60, 0.07, oilAmt),
    P.lerp(0.62, 0.07, oilAmt),
    P.lerp(0.64, 0.08, oilAmt)
  ];
  const deckC = [
    P.lerp(0.36, 0.04, oilAmt),
    P.lerp(0.39, 0.04, oilAmt),
    P.lerp(0.42, 0.05, oilAmt)
  ];
  // Main hull + bladed bow
  box(P, P.mul(M, P.T(0, 2.8, 0)), [68, 5.5, 16], hullC);
  box(P, P.mul(M, P.T(36, 2.4, 0)), [18, 4.4, 9.5], hullC);
  box(P, P.mul(M, P.T(46, 2.0, 0)), [10, 3.6, 4.2], G_CRIM);
  // Wet oil slick deck coat
  box(P, P.mul(M, P.T(4, 5.8, 0)), [62, 0.6, 14.5], deckC);
  // Stepped low pagoda bridge & torpedo bays
  box(P, P.mul(M, P.T(-10, 9.5, 0)), [20, 7.5, 11], hullC);
  box(P, P.mul(M, P.T(-12, 15.2, 0)), [10, 5.0, 7.5], G_MID);
  box(P, P.mul(M, P.T(-13, 20.5, 0)), [3.2, 6.5, 3.2], G_DARK);
  // Forward gun / torpedo hood
  box(P, P.mul(M, P.T(18, 7.5, 0)), [10, 3.0, 7.2], G_MID);
  box(P, P.mul(M, P.T(26, 8.0, 0)), [12, 0.9, 0.9], G_DARK);

  // Tiny 1.8m crew silhouettes on foredeck (scale anchors!)
  for (const [cx, cz] of [[12, 4.2], [15, -3.5], [24, 2.1], [6, 5.0]]) {
    box(P, P.mul(M, P.T(cx, 6.9, cz)), [0.8, 1.9, 0.8], G_DARK);
  }

  // Glossy black oil pool spreading around hull on water
  if (oilAmt > 0.05) {
    box(P, P.mul(M, P.T(4, 0.35, 0)), [82 * oilAmt, 0.4, 34 * oilAmt], G_OIL, 0, 0.85);
  }

  // Full-ship churning oil inferno when ignited!
  if (burnAmt > 0.01) {
    for (let k = 0; k < 22; k++) {
      const lx = -32 + (k * 3.6) + Math.sin(t * 14 + k * 2.1) * 2.5;
      const lz = Math.sin(k * 3.7) * (10 + burnAmt * 22);
      const lift = ((t * 28 + k * 7) % (26 + burnAmt * 55));
      const r = (6 + burnAmt * 18) * (1.0 - lift / 95) * (0.75 + 0.35 * Math.sin(k * 5 + t * 18));
      const isSmoke = lift > (14 + burnAmt * 22);
      const col = isSmoke ? G_SMOKE : (k % 3 === 0 ? G_FIRE2 : G_FIRE);
      const em  = isSmoke ? 0.05 : 1.0;
      const al  = isSmoke ? 0.82 : 0.94;
      sph(P, P.mul(M, P.T(lx, 5 + lift, lz)), Math.max(2.5, r), col, em, al);
    }
  }
}

function drawDesolaterBomber(P, M) {
  // 28m rugged twin-boom Soviet heavy bomber (nose facing +X)
  box(P, P.mul(M, P.T(2, 0, 0)), [14, 3.4, 3.6], G_MID);       // central pod
  box(P, P.mul(M, P.T(1, 1.0, 0)), [5.5, 1.0, 28], G_LIGHT);   // 28m straight high wing
  box(P, P.mul(M, P.T(-8, 0.4, 5.2)), [18, 1.6, 1.6], G_MID);  // right tail boom
  box(P, P.mul(M, P.T(-8, 0.4, -5.2)), [18, 1.6, 1.6], G_MID); // left tail boom
  box(P, P.mul(M, P.T(-16.5, 2.2, 5.2)), [3.5, 4.2, 0.6], G_DARK);
  box(P, P.mul(M, P.T(-16.5, 2.2, -5.2)), [3.5, 4.2, 0.6], G_DARK);
  box(P, P.mul(M, P.T(-16.5, 3.2, 0)), [2.8, 0.7, 11.2], G_MID); // tail bridge
  // Belly fuel spray tanks
  box(P, P.mul(M, P.T(0, -2.0, 2.2)), [8.5, 1.6, 1.6], G_DARK);
  box(P, P.mul(M, P.T(0, -2.0, -2.2)), [8.5, 1.6, 1.6], G_DARK);
}

function drawMiG31Clean(P, M, ab = 1.0) {
  // 19m sleek twin-tail heavy interceptor (nose facing +X)
  box(P, P.mul(M, P.T(0, 0, 0)), [19, 1.8, 3.2], G_LIGHT);
  box(P, P.mul(M, P.T(10, -0.1, 0)), [6.5, 1.1, 1.4], G_MID);    // sharp radome
  box(P, P.mul(M, P.T(-1.5, 0.2, 0)), [7.5, 0.45, 13.5], G_MID); // swept delta wings
  box(P, P.mul(M, P.T(-7.5, 0.1, 0)), [4.0, 0.35, 8.2], G_MID);  // tailplanes
  // Twin canted vertical fins
  box(P, P.mul(M, P.mul(P.T(-7.0, 2.1, 1.8), P.RX(0.18))), [4.2, 3.2, 0.35], G_DARK);
  box(P, P.mul(M, P.mul(P.T(-7.0, 2.1, -1.8), P.RX(-0.18))), [4.2, 3.2, 0.35], G_DARK);
  // Twin afterburner plumes
  if (ab > 0.1) {
    box(P, P.mul(M, P.T(-12.5, 0, 0.9)), [5.5 * ab, 0.7, 0.7], G_FIRE2, 1.0, 0.92);
    box(P, P.mul(M, P.T(-12.5, 0, -0.9)), [5.5 * ab, 0.7, 0.7], G_FIRE2, 1.0, 0.92);
  }
}

function drawJetTenguClean(P, M) {
  // 12m Empire sharp angular stealth jet (nose facing +X)
  box(P, P.mul(M, P.T(0, 0, 0)), [12, 1.5, 2.8], G_LIGHT);
  box(P, P.mul(M, P.T(-1.0, 0.1, 0)), [5.5, 0.4, 10.2], G_CRIM);
  box(P, P.mul(M, P.T(-4.5, 1.4, 2.2)), [2.8, 2.0, 0.35], G_DARK);
  box(P, P.mul(M, P.T(-4.5, 1.4, -2.2)), [2.8, 2.0, 0.35], G_DARK);
  box(P, P.mul(M, P.T(-7.2, 0, 0)), [2.6, 0.65, 1.1], G_BEAM, 0.9, 0.85);
}

window.renderClean = function(key, t) {
  const P = window.Previs3D;

  // =========================================================================
  // 1. S38A: SOVIET DESOLATER OIL DUMP (0.0-1.6s) + 2.3s EERIE DEAD STILLNESS!
  // =========================================================================
  if (key === 'S38A') {
    const bomberPass = P.ss(0.0, 1.55, t);
    const passShake = (t < 1.55) ? Math.sin(t * 50) * 0.35 * Math.sin(bomberPass * Math.PI) : 0;
    const calm = P.ss(1.6, 2.2, t);
    // Centered so the entire 76m Naginata Cruiser sits cleanly uncropped matching KF_S38A_oil_spill.jpg!
    const eye = [
      P.lerp(-66, -62, P.ss(0, 4.0, t)) + passShake,
      P.lerp(20, 19, P.ss(0, 4.0, t)) + passShake * 0.5,
      P.lerp(106, 102, P.ss(0, 4.0, t))
    ];
    const tgt = [
      P.lerp(18, 12, P.ss(0, 4.0, t)),
      P.lerp(14, 11, calm),
      -2
    ];
    P.beginFrame(eye, tgt, 46, t * 1.4, 1500);

    // 76m Empire Naginata Cruiser centered cleanly in frame steaming slightly left-front
    const shipX = 18 - t * 2.4;
    const shipRoll = Math.sin(t * 2.2) * 0.022;
    const oilAmt = P.ss(0.30, 1.55, t);
    const Mship = P.mul(P.T(shipX, 1.5, 0), P.mul(P.RY(Math.PI * 0.88), P.RX(shipRoll)));
    drawNaginataOil(P, Mship, oilAmt, 0.0, t);

    // 28m Twin-Boom Desolater Bomber flying STRICTLY LEFT-TO-RIGHT (Soviet attack axis!) low directly over cruiser!
    if (t < 1.75) {
      const bp = t / 1.65;
      const bx = P.lerp(-145, 195, bp);
      const by = P.lerp(24, 38, P.ss(0.60, 1.65, t));
      const bz = P.lerp(22, -26, bp);
      const bank = -0.22 + P.ss(0.55, 1.5, t) * 0.45;
      const pitch = P.ss(0.65, 1.65, t) * 0.25;
      const Mb = P.mul(P.T(bx, by, bz), P.mul(P.RY(0.14), P.mul(P.RZ(pitch), P.RX(bank))));
      drawDesolaterBomber(P, Mb);
    }

    // Slender falling black oil curtain streaks pouring from Left->Right bomber onto cruiser (0.12 -> 1.45s), then 2.4s ZERO FIRE STILLNESS!
    for (let d = 0; d < 95; d++) {
      const emitT = 0.12 + (d / 95) * 0.90;
      const dt = t - emitT;
      if (dt > 0 && dt < 0.62) {
        const ep = emitT / 1.65;
        const emitX = P.lerp(-145, 195, ep);
        const emitY = P.lerp(22, 36, P.ss(0.60, 1.65, emitT));
        const emitZ = P.lerp(22, -26, ep);
        const px = emitX + dt * 28 + ((d * 17) % 9 - 4);
        const py = Math.max(4, emitY - dt * dt * 58 - dt * 14);
        const pz = emitZ + ((d * 23) % 9 - 4) * (0.4 + dt);
        P.seg([px - 1.4, py + 5.5, pz], [px, py, pz], 0.48, G_OIL, 0.0, 0.90);
      }
    }
    return;
  }

  // =========================================================================
  // 2. S38B: 1.2s DEAD STILLNESS -> 8-FRAME SUPERSONIC ROCKET -> INSTANT INFERNO!
  // =========================================================================
  if (key === 'S38B') {
    const rocketLaunch = 1.18;
    const hitT = 1.50; // exact 8 frames (0.32s) supersonic flight!
    const ignited = t >= hitT;
    const idt = ignited ? (t - hitT) : 0;

    const shakeX = ignited ? Math.exp(-idt * 3.8) * 5.2 * Math.sin(t * 115) : 0;
    const shakeY = ignited ? Math.exp(-idt * 3.8) * 3.8 * Math.cos(t * 98) : 0;

    const pull = P.ss(hitT, 3.8, t);
    const eye = [
      P.lerp(-62, -82, pull) + shakeX,
      P.lerp(19, 25, pull) + shakeY,
      P.lerp(102, 120, pull)
    ];
    const tgt = [
      P.lerp(12, 12, pull),
      P.lerp(11, 22, pull),
      -2
    ];
    P.beginFrame(eye, tgt, P.lerp(46, 52, pull), t * 1.4, 1600);

    // Oil-soaked Naginata Cruiser continuing smoothly from S38A!
    const shipX = 8.4 - t * 2.4;
    const burnAmt = ignited ? Math.min(1.0, idt * 2.8) : 0.0;
    const Mship = P.mul(P.T(shipX, 1.5, 0), P.mul(P.RY(Math.PI * 0.88), P.RX(Math.sin(t * 2.2) * 0.022)));
    drawNaginataOil(P, Mship, 1.0, burnAmt, t);

    // 8-FRAME SUPERSONIC IGNITION ROCKET streaking razor-straight from far left into deck!
    if (t >= rocketLaunch && t <= hitT + 0.06) {
      const rp = Math.min(1.0, (t - rocketLaunch) / (hitT - rocketLaunch));
      const pStart = [-175, 42, 26];
      const pEnd   = [shipX + 2, 7.5, 2];
      const rx = P.lerp(pStart[0], pEnd[0], rp);
      const ry = P.lerp(pStart[1], pEnd[1], rp);
      const rz = P.lerp(pStart[2], pEnd[2], rp);
      const tx = P.lerp(pStart[0], pEnd[0], Math.max(0, rp - 0.35));
      const ty = P.lerp(pStart[1], pEnd[1], Math.max(0, rp - 0.35));
      const tz = P.lerp(pStart[2], pEnd[2], Math.max(0, rp - 0.35));
      P.seg([tx, ty, tz], [rx, ry, rz], 1.5, G_SMOKE, 0.2, 0.80);
      P.seg([P.lerp(tx, rx, 0.72), P.lerp(ty, ry, 0.72), P.lerp(tz, rz, 0.72)], [rx, ry, rz], 1.35, G_FIRE, 1.0, 0.98);
      P.seg([P.lerp(tx, rx, 0.88), P.lerp(ty, ry, 0.88), P.lerp(tz, rz, 0.88)], [rx, ry, rz], 0.95, G_WHITE, 1.0, 1.0);
    }

    if (ignited) {
      if (idt < 0.32) {
        const flashR = 14 + idt * 145;
        sph(P, P.T(shipX + 2, 12, 2), flashR, G_WHITE, 1.0, Math.max(0, 1.0 - idt * 3.2));
      }
      const mainR = Math.min(58, 12 + idt * 58);
      P.drawExplosion(shipX + 2, 16 + idt * 12, 0, mainR, 0.94);
      if (idt > 0.14) {
        P.drawExplosion(shipX - 24, 12 + idt * 9, -6, Math.min(44, (idt - 0.14) * 48), 0.90);
        P.drawExplosion(shipX + 26, 13 + idt * 10, 8, Math.min(46, (idt - 0.14) * 52), 0.90);
      }
    }
    return;
  }

  // =========================================================================
  // 3. S23: HIGH-G MiG-31 DOGFIGHT — BLAZING KILLS #1 & #2 THROUGH FLAK!
  // =========================================================================
  if (key === 'S23') {
    const bankCurve = -0.65 * Math.sin(t * 1.9) + P.ss(1.1, 2.1, t) * 1.35 - P.ss(2.6, 3.6, t) * 0.95;
    const climbY = 480 + t * 28 - Math.sin(t * 1.4) * 24 + P.ss(2.65, 4.0, t) * 65;
    const migX = t * 140;
    const migZ = Math.sin(t * 1.65) * 42;

    const kill1T = 1.04;
    const kill2T = 2.58;
    const jolt1 = (t > kill1T && t < kill1T + 0.45) ? Math.exp(-(t - kill1T) * 7) * 3.5 * Math.sin(t * 110) : 0;
    const jolt2 = (t > kill2T && t < kill2T + 0.45) ? Math.exp(-(t - kill2T) * 7) * 3.8 * Math.cos(t * 105) : 0;

    // Slightly wider chase offset so MiG wings & twin tails stay 100% uncropped!
    const eye = [
      migX - 33 + jolt1,
      climbY + 5.5 + jolt2,
      migZ + 17 - Math.sin(bankCurve) * 6
    ];
    const tgt = [
      migX + 95,
      climbY + (t > 2.65 ? 36 : -4),
      migZ - Math.sin(bankCurve) * 18
    ];
    P.beginFrame(eye, tgt, 56, t * 2.5, 1900, 0.0, [0.09, 0.12, 0.16]);

    const pitchM = (t > 2.65) ? P.ss(2.65, 3.8, t) * 0.42 : -0.06;
    const Mmig = P.mul(P.T(migX, climbY, migZ), P.mul(P.RZ(pitchM), P.RX(bankCurve)));
    drawMiG31Clean(P, Mmig, 1.0);

    // Sleek speed streaks & bursting dark flak spheres (NO blocky grey cloud bricks!)
    for (let c = 0; c < 14; c++) {
      const cx = migX + 420 - ((t * 420 + c * 95) % 620);
      const cy = 435 + ((c * 37) % 145);
      const cz = migZ + ((c * 53) % 180) - 90;
      P.seg([cx - 28, cy, cz], [cx + 28, cy, cz], 0.55, G_CLOUD, 0.05, 0.35);
    }
    for (let f = 0; f < 10; f++) {
      const fx = migX + 360 - ((t * 310 + f * 125) % 480);
      const fy = climbY + ((f * 29) % 70) - 35;
      const fz = migZ + ((f * 41) % 80) - 40;
      P.drawFlak(fx, fy, fz, 10 + (f % 3) * 3.5, (f % 2 === 0 && (t * 8 + f) % 2 < 0.25) ? 0.9 : 0.0);
    }

    // TENGU #1 (Destroyed at t = 1.04s!)
    const t1x = migX + P.lerp(135, 68, Math.min(1, t / kill1T));
    const t1y = climbY - 6 + Math.sin(t * 4) * 5;
    const t1z = migZ - 14 + t * 8;
    if (t < kill1T) {
      drawJetTenguClean(P, P.mul(P.T(t1x, t1y, t1z), P.mul(P.RY(0.25), P.RX(0.55))));
      // Blazing air-to-air missile streaking from MiG to Tengu #1 (0.55 -> 1.04s)
      if (t > 0.52) {
        const mp = (t - 0.52) / (kill1T - 0.52);
        const mx = P.lerp(migX + 8, t1x, mp);
        const my = P.lerp(climbY - 1, t1y, mp);
        const mz = P.lerp(migZ, t1z, mp);
        P.seg([P.lerp(migX + 8, t1x, Math.max(0, mp - 0.3)), P.lerp(climbY - 1, t1y, Math.max(0, mp - 0.3)), P.lerp(migZ, t1z, Math.max(0, mp - 0.3))], [mx, my, mz], 1.1, G_WHITE, 1.0, 0.95);
        P.seg([mx - 8, my, mz], [mx, my, mz], 1.4, G_FIRE, 1.0, 0.98);
      }
    } else if (t < kill1T + 0.95) {
      const kdt = t - kill1T;
      P.drawExplosion(t1x - kdt * 120, t1y, t1z, 16 + kdt * 38, Math.max(0, 1.0 - kdt * 1.1));
    }

    // TENGU #2 (Cuts across from upper-right -> shredded by tracers & explodes at t = 2.58s!)
    if (t > 1.05 && t < kill2T + 0.95) {
      const t2p = Math.min(1.0, (t - 1.05) / (kill2T - 1.05));
      const t2x = migX + P.lerp(170, 74, t2p);
      const t2y = climbY + P.lerp(36, 4, t2p);
      const t2z = migZ + P.lerp(-55, -8, t2p);
      if (t < kill2T) {
        drawJetTenguClean(P, P.mul(P.T(t2x, t2y, t2z), P.mul(P.RY(-0.35), P.RX(-0.85))));
        // Blazing cannon tracer stream (t = 1.95 -> 2.58s)
        if (t > 1.92) {
          for (let b = 0; b < 5; b++) {
            const bp = ((t * 7.5 + b * 0.2) % 1.0);
            const bx1 = P.lerp(migX + 10, t2x, bp);
            const by1 = P.lerp(climbY, t2y, bp);
            const bz1 = P.lerp(migZ, t2z, bp);
            const bx2 = P.lerp(migX + 10, t2x, Math.min(1, bp + 0.14));
            const by2 = P.lerp(climbY, t2y, Math.min(1, bp + 0.14));
            const bz2 = P.lerp(migZ, t2z, Math.min(1, bp + 0.14));
            P.seg([bx1, by1, bz1], [bx2, by2, bz2], 0.95, G_FIRE2, 1.0, 0.96);
          }
        }
      } else {
        const kdt = t - kill2T;
        P.drawExplosion(t2x - kdt * 145, t2y - kdt * 28, t2z + kdt * 18, 18 + kdt * 42, Math.max(0, 1.0 - kdt * 1.1));
      }
    }

    // TENGU #3 climbing upper-right as next prey (t > 2.45s)
    if (t > 2.45) {
      const t3x = migX + 150;
      const t3y = climbY + 58;
      const t3z = migZ - 26;
      drawJetTenguClean(P, P.mul(P.T(t3x, t3y, t3z), P.mul(P.RZ(0.32), P.RX(0.4))));
    }
    return;
  }

  // =========================================================================
  // 4. S24: KILL #3 -> 0.7s BREATH -> GIGA-FORTRESS BEAM INSTANT VAPORIZATION!
  // =========================================================================
  if (key === 'S24') {
    const kill3T = 1.25;
    const beamStart = 2.12;
    const vaporT = 2.42; // Beam slices dead through MiG in 8 frames!
    const beamEnd = 3.05;

    const beamShake = (t >= beamStart && t <= beamEnd + 0.35)
      ? Math.exp(-Math.max(0, t - vaporT) * 2.8) * 5.5 * Math.sin(t * 130) : 0;

    // Camera holds wide enough to see MiG center-left, Tengu #3 center-right, and Giga Head far-right!
    const eye = [
      -95 + t * 8 + beamShake,
      545 + P.ss(0, 1.5, t) * 18 + beamShake * 0.6,
      118
    ];
    const tgt = [
      35,
      555,
      -10
    ];
    P.beginFrame(eye, tgt, 54, t * 2.2, 2400, 0.0, [0.09, 0.12, 0.16]);

    // Far-right background ominous 110m Airborne Giga-Fortress Head clearly framed in upper-right storm sky!
    const gigaCharge = P.ss(1.70, beamStart, t);
    P.drawGigaAir(P.T(215, 578, -68), gigaCharge);

    // Sleek speed wind streaks (NO blocky grey bricks!)
    for (let c = 0; c < 12; c++) {
      const cx = 320 - ((t * 240 + c * 95) % 640);
      const cy = 490 + ((c * 43) % 125);
      const cz = -90 + ((c * 57) % 160);
      P.seg([cx - 24, cy, cz], [cx + 24, cy, cz], 0.55, G_CLOUD, 0.05, 0.32);
    }

    // Hero MiG-31 flying fast left-to-right across center frame -> levels out at t=1.35..2.42 -> VAPORIZED at t=2.42!
    const migX = P.lerp(-85, 22, Math.min(1, t / vaporT));
    const migY = 538 + P.ss(0, 1.35, t) * 26;
    const migZ = P.lerp(18, -4, Math.min(1, t / vaporT));
    const migBank = (t < 1.35) ? Math.sin(t * 3.2) * 0.9 : 0.06 * Math.sin(t * 5);

    if (t < vaporT) {
      drawMiG31Clean(P, P.mul(P.T(migX, migY, migZ), P.RX(migBank)), 1.0);
      // Crisp white contrails
      P.seg([migX - 55, migY - 2, migZ + 6], [migX - 6, migY, migZ + 6], 0.45, G_WHITE, 0.3, 0.45);
      P.seg([migX - 55, migY - 2, migZ - 6], [migX - 6, migY, migZ - 6], 0.45, G_WHITE, 0.3, 0.45);
    }

    // TENGU #3 (Destroyed at t = 1.25s!)
    const t3x = P.lerp(65, 118, Math.min(1, t / kill3T));
    const t3y = 562 + Math.sin(t * 3) * 8;
    const t3z = -18;
    if (t < kill3T) {
      drawJetTenguClean(P, P.mul(P.T(t3x, t3y, t3z), P.RX(-0.6)));
      if (t > 0.65) {
        for (let b = 0; b < 4; b++) {
          const bp = ((t * 7 + b * 0.25) % 1.0);
          P.seg(
            [P.lerp(migX + 10, t3x, bp), P.lerp(migY, t3y, bp), P.lerp(migZ, t3z, bp)],
            [P.lerp(migX + 10, t3x, Math.min(1, bp + 0.16)), P.lerp(migY, t3y, Math.min(1, bp + 0.16)), P.lerp(migZ, t3z, Math.min(1, bp + 0.16))],
            1.1, G_FIRE2, 1.0, 0.96
          );
        }
      }
    } else if (t < kill3T + 0.95) {
      const kdt = t - kill3T;
      P.drawExplosion(t3x + kdt * 24, t3y - kdt * 12, t3z, 18 + kdt * 34, Math.max(0, 1.0 - kdt * 1.15));
    }

    // HYPERSONIC GIGA-FORTRESS THERMAL PLASMA BREATH sweeping horizontally right-to-left (2.12 -> 3.05s)!
    if (t >= beamStart && t <= beamEnd) {
      const bdt = t - beamStart;
      const sweep = Math.min(1.0, bdt / 0.36); // crosses entire sky in ~8.5 frames!
      const fade = (t > 2.72) ? Math.max(0, 1.0 - (t - 2.72) / (beamEnd - 2.72)) : 1.0;
      const p1 = [195, 562, -55];
      const pEndFull = [-280, 562, 16];
      const p2 = [
        P.lerp(p1[0], pEndFull[0], sweep),
        P.lerp(p1[1], pEndFull[1], sweep),
        P.lerp(p1[2], pEndFull[2], sweep)
      ];
      const rad = (16 + Math.sin(t * 140) * 2.5) * fade;
      P.seg(p1, p2, rad, G_BEAM, 1.0, 0.92 * fade);
      P.seg(p1, p2, rad * 0.48, G_WHITE, 1.0, 0.99 * fade);
    }

    // 4-FRAME INSTANT VAPORIZATION FLASH + MOLTEN SPARKS + GHOSTLY EMPTY SMOKE WISP!
    if (t >= vaporT) {
      const vdt = t - vaporT;
      if (vdt < 0.22) {
        // Blinding 5-frame vaporization flash
        sph(P, P.T(migX, migY, migZ), 14 + vdt * 130, G_WHITE, 1.0, 1.0 - vdt * 4.5);
      }
      // Scattered white-hot molten sparks dispersing quickly
      if (vdt < 0.85) {
        for (let s = 0; s < 24; s++) {
          const ang = s * 2.3999;
          const spd = 25 + (s % 5) * 14;
          const sx = migX + Math.cos(ang) * spd * vdt - vdt * 45;
          const sy = migY + Math.sin(ang) * spd * vdt - vdt * vdt * 18;
          const sz = migZ + ((s % 7) - 3) * 8 * vdt;
          sph(P, P.T(sx, sy, sz), 1.3 * (1.0 - vdt / 0.85), G_FIRE2, 1.0, 0.95 * (1.0 - vdt / 0.85));
        }
      }
      // Lonely thin pale vaporized smoke wisp drifting silently across empty sky (anti-war emptiness!)
      const drift = vdt * 14;
      P.seg([migX - 28 - drift, migY, migZ], [migX + 18 - drift, migY + 3, migZ], 2.2 + vdt * 1.4, G_LIGHT, 0.15, Math.max(0.18, 0.58 - vdt * 0.25));
    }
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9244;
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
    { key: 'S38A', name: 'clean_motion_S38A_oil_spill_4s',  dur: 4.0 },
    { key: 'S38B', name: 'clean_motion_S38B_oil_ignite_4s', dur: 4.0 },
    { key: 'S23',  name: 'clean_motion_S23_mig_dogfight_4s', dur: 4.0 },
    { key: 'S24',  name: 'clean_motion_S24_mig_vaporize_4s', dur: 4.0 },
  ];

  for (const job of JOBS) {
    const frames = Math.round(job.dur * FPS);
    const fdir = path.join(TMP_DIR, job.key);
    fs.rmSync(fdir, { recursive: true, force: true });
    fs.mkdirSync(fdir, { recursive: true });
    for (let f = 0; f < frames; f++) {
      const t = f / FPS;
      await cdp.send('Runtime.evaluate', { expression: `window.renderClean('${job.key}', ${t.toFixed(5)});` });
      const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
      fs.writeFileSync(path.join(fdir, `f_${String(f).padStart(4, '0')}.jpg`), Buffer.from(shot.data, 'base64'));
    }
    const outMp4 = path.join(OUT_DIR, `${job.name}.mp4`);
    execFileSync('ffmpeg', [
      '-y', '-framerate', String(FPS), '-i', path.join(fdir, 'f_%04d.jpg'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', outMp4,
    ], { stdio: 'ignore' });

    // Build 6-frame verification contact sheet (t = 0.2, 0.9, 1.5, 2.2, 2.9, 3.6s)
    const strip = path.join(OUT_DIR, `strip_${job.name}.jpg`);
    execFileSync('ffmpeg', [
      '-y', '-i', outMp4,
      '-vf', "select='eq(n,4)+eq(n,22)+eq(n,36)+eq(n,54)+eq(n,70)+eq(n,86)',scale=426:240,tile=3x2",
      '-frames:v', '1', '-q:v', '3', strip,
    ], { stdio: 'ignore' });
    console.log('Rendered:', outMp4, '| Strip:', strip);
  }
  cdp.close();
} finally {
  chrome.kill('SIGKILL');
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
