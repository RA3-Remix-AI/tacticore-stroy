#!/usr/bin/env node
// Act I v3.1 3D White-Model Previs Renderer (1 unit = 1 meter, zero text in frame!)
// Strictly follows v3.0 §4.1 Scale Ladder, §4.2 T0 Allied-North / Soviet-South, §6.2 Grey-Scale Faction Luminance:
//   Allied = light grey [0.74,0.77,0.80], Soviet = mid grey [0.46,0.48,0.50], Empire = near white [0.92,0.94,0.96],
//   Reef/Sea = dark grey [0.22,0.24,0.27], 1.8m human markers = bright silhouette [0.85,0.85,0.85].
import fs from 'fs';
import path from 'path';
import { spawn, execSync } from 'child_process';

const ROOT = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const OUT_DIR = path.join(ROOT, 'act1_v31');
fs.mkdirSync(OUT_DIR, { recursive: true });

const LIB_SRC = fs.readFileSync(path.join(ROOT, 'lib_previs_3d.js'), 'utf8');
const HTML_PATH = path.join(OUT_DIR, '_host_act1_v31.html');

const hostHtml = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;overflow:hidden;background:#1a1e22}
canvas{display:block;width:1280px;height:720px}
</style></head><body><canvas id="c" width="1280" height="720"></canvas><script>
${LIB_SRC}

Previs3D.init(document.getElementById('c'));
const P = Previs3D;

// v3.0 §6.2 Neutral Greyscale Faction Luminance
const C_ALLIED = [0.74, 0.77, 0.80];
const C_SOVIET = [0.44, 0.46, 0.48];
const C_EMPIRE = [0.92, 0.93, 0.95];
const C_DARK   = [0.20, 0.22, 0.25];
const C_HUMAN  = [0.88, 0.88, 0.90];
const C_FOG    = [0.78, 0.81, 0.84];
const C_GLOW   = [1.00, 1.00, 1.00];

function box(M, sx, sy, sz, c, e=0, a=1) { P.draw(P.BOX, P.mul(M, P.S(sx, sy, sz)), c, e, a); }
function sph(M, r, c, e=0, a=1) { P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, e, a); }
function cyl(M, rx, ry, rz, c, e=0, a=1) { P.draw(P.CYL || P.BOX, P.mul(M, P.S(rx, ry, rz)), c, e, a); }
function xpt(M, p) { return [M[0]*p[0]+M[4]*p[1]+M[8]*p[2]+M[12], M[1]*p[0]+M[5]*p[1]+M[9]*p[2]+M[13], M[2]*p[0]+M[6]*p[1]+M[10]*p[2]+M[14]]; }

function drawHuman(x, y, z, kneeling=false) {
  const h = kneeling ? 1.15 : 1.8;
  box(P.T(x, y + h*0.5, z), 0.55, h, 0.45, C_HUMAN, 0.1);
  sph(P.T(x, y + h + 0.18, z), 0.22, C_HUMAN, 0.1);
}

// 195m Zeus Flying Battleship (RA3 Twin-Prow Faceted Hull + 4 Lift Nacelles!)
function drawZeus195(x, y, z) {
  const M = P.T(x, y, z);
  // Twin forward prongs (L->R, bow at +X)
  box(P.mul(M, P.T(45, 0, -24)), 105, 22, 26, C_ALLIED);
  box(P.mul(M, P.T(45, 0,  24)), 105, 22, 26, C_ALLIED);
  // Main central rear fuselage
  box(P.mul(M, P.T(-32, 4, 0)), 115, 28, 72, C_ALLIED);
  // Tall conning bridge on top
  box(P.mul(M, P.T(-15, 32, 0)), 42, 34, 24, C_ALLIED);
  // 4 huge glowing blue-white lift engine nacelles underneath/outriggers
  for (const [nx, nz] of [[25, -44], [25, 44], [-58, -50], [-58, 50]]) {
    box(P.mul(M, P.T(nx, -4, nz)), 28, 22, 16, C_DARK);
    sph(P.mul(M, P.T(nx, -16, nz)), 9, C_GLOW, 0.95);
  }
}

// 280m True-Scale Allied Aircraft Carrier (RA3 Aft Stealth Island + Angled Deck!)
function drawCarrier280(x, y, z) {
  const M = P.T(x, y, z);
  // Massive 280m hull + flight deck (Y=18m above sea)
  box(P.mul(M, P.T(0, 8, 0)), 280, 16, 56, C_ALLIED);
  box(P.mul(M, P.T(5, 17, -4)), 276, 2.5, 68, C_ALLIED); // angled deck overhang
  // Aft faceted stealth island on starboard/far side (Z=-22)
  box(P.mul(M, P.T(-65, 32, -22)), 42, 28, 16, C_ALLIED);
  box(P.mul(M, P.T(-62, 52, -22)), 14, 18, 10, C_ALLIED);
  // Tiny parked 16m Hurricane jets on aft deck for true scale
  for (let i = 0; i < 4; i++) {
    drawHurricane16(x - 110 + i * 24, y + 19.5, z - 20, 0, 0);
  }
}

// 16m Allied Hurricane Recon Jet (pointing +X)
function drawHurricane16(x, y, z, pitch=0, burner=0) {
  const M = P.mul(P.T(x, y, z), P.RZ(pitch));
  box(M, 16, 2.2, 3.6, C_ALLIED);
  box(P.mul(M, P.T(-1.5, 0, 0)), 5.5, 0.6, 13.5, C_ALLIED);
  box(P.mul(M, P.T(-6, 2.0, 2.0)), 3.0, 2.8, 0.4, C_DARK);
  box(P.mul(M, P.T(-6, 2.0, -2.0)), 3.0, 2.8, 0.4, C_DARK);
  if (burner > 0.1) {
    P.seg(xpt(M, [-8.2, 0, 0]), xpt(M, [-8.2 - 14*burner, 0, 0]), 0.9, C_GLOW, 1.0, 0.95);
  }
}

// 65m Allied Stealth Assault Destroyer (pointing +X)
function drawDestroyer65(x, y, z) {
  const M = P.T(x, y, z);
  box(P.mul(M, P.T(0, 3.5, 0)), 65, 7, 13, C_ALLIED);
  box(P.mul(M, P.T(28, 4.5, 0)), 14, 6, 8, C_ALLIED); // wave-piercing bow
  box(P.mul(M, P.T(-6, 12, 0)), 18, 12, 9, C_ALLIED); // pyramid superstructure
  box(P.mul(M, P.T(14, 9, 0)), 7, 4, 5, C_DARK); // bow gun turret
  P.seg([x+17, y+9.5, z], [x+28, y+10.2, z], 0.55, C_DARK);
}

// 115m Soviet Dreadnought (pointing +X)
function drawDreadnought115(x, y, z) {
  const M = P.T(x, y, z);
  box(P.mul(M, P.T(0, 5, 0)), 115, 10, 22, C_SOVIET);
  box(P.mul(M, P.T(-25, 18, 0)), 32, 20, 16, C_SOVIET);
  // 3 canted V4 missile rails pointing +X upward
  for (let i = 0; i < 3; i++) {
    const rx = 5 + i * 16;
    P.seg([x+rx-6, y+11, z], [x+rx+10, y+25, z], 2.2, C_LIGHT_TIP(C_SOVIET));
  }
}
function C_LIGHT_TIP(c) { return [c[0]+0.15, c[1]+0.15, c[2]+0.15]; }

// 155m 6-Legged Soviet Iron Fortress (pointing +X, with 3 giant hexagonal main guns & 1.8m deck crew!)
function drawIronFortress155(x, y, z, includeCrew=true) {
  const M = P.T(x, y, z);
  // Broad low-slung riveted hull (Y=18..40)
  box(P.mul(M, P.T(0, 26, 0)), 118, 22, 62, C_SOVIET);
  // Upper citadel + rooftop twin rocket launcher box
  box(P.mul(M, P.T(-15, 44, 0)), 54, 18, 36, C_SOVIET);
  box(P.mul(M, P.T(-28, 56, 0)), 22, 12, 26, C_DARK);
  // 3 colossal hexagonal main gun barrels pointing STRICTLY RIGHT (+X, reaching +105m!)
  for (const gz of [-9, 0, 9]) {
    P.seg([x+22, y+35, z+gz], [x+102, y+38, z+gz], 3.2, C_SOVIET);
  }
  // 6 massive jointed hydraulic spider legs standing in sea!
  for (const lx of [-42, 0, 42]) {
    for (const side of [-1, 1]) {
      const knee = [x+lx, y+34, z+side*46];
      const foot = [x+lx+side*4, y-4, z+side*58];
      P.seg([x+lx, y+24, z+side*28], knee, 5.2, C_DARK);
      P.seg(knee, foot, 5.8, C_DARK);
    }
  }
  if (includeCrew) {
    // Tiny 1.8m sailors on port & forward railings!
    drawHuman(x + 42, y + 37, z + 28);
    drawHuman(x + 36, y + 37, z + 28);
    drawHuman(x + 10, y + 37, z + 28);
    drawHuman(x - 18, y + 37, z + 28);
  }
}

// 240m Sea Giga-Fortress (facing -X toward viewer!)
function drawGigaSea240(x, y, z) {
  const M = P.T(x, y, z);
  // Broad stepped horseshoe-crab shell tiers
  box(P.mul(M, P.T(0, 14, 0)), 180, 28, 240, C_EMPIRE);
  box(P.mul(M, P.T(15, 38, 0)), 135, 24, 175, C_EMPIRE);
  box(P.mul(M, P.T(28, 64, 0)), 95, 28, 120, C_EMPIRE);
  // Towering sculpted samurai/temple prow rising to 130m+
  box(P.mul(M, P.T(20, 105, 0)), 52, 56, 66, C_EMPIRE);
  // Giant recessed cold-white reactor core eye facing -X!
  sph(P.mul(M, P.T(-82, 34, 0)), 18, C_GLOW, 1.0);
}

// 80m Naginata Cruiser (facing -X)
function drawNaginata80(x, y, z) {
  const M = P.T(x, y, z);
  box(P.mul(M, P.T(0, 4, 0)), 80, 8, 16, C_EMPIRE);
  box(P.mul(M, P.T(10, 12, 0)), 22, 10, 10, C_EMPIRE);
}

// 600m Volcanic Reef + Smooth Continuous 1500m Fog Wall Plane (NO spherical balls!)
function drawReefAndFog(reefX, fogX, glowFog=0.18) {
  // 600m wide, 90m tall dark jagged basalt reef
  box(P.T(reefX, 28, -30), 190, 56, 480, C_DARK);
  box(P.T(reefX - 25, 58, -10), 95, 62, 220, C_DARK);
  box(P.T(reefX + 20, 46, -125), 115, 52, 160, C_DARK);
  box(P.T(reefX - 10, 74, -40), 55, 42, 95, C_DARK);
  // Smooth continuous sea-to-cloud fog wall plane!
  box(P.T(fogX, 420, 0), 30, 860, 4200, C_FOG, glowFog, 0.92);
}

window.renderShot = function(key, t, dur) {
  // =========================================================================
  // L02a (6.0s): Burst out under 195m Zeus Belly Overhead -> T0 Allied-North / Soviet-South Armada -> Squall
  // =========================================================================
  if (key === 'L02a') {
    const p = P.ss(0.0, 5.6, t);
    const adv = t * 14;
    // Start directly beneath Zeus twin-prow belly (Y=305) looking forward-right so Zeus fills TOP 45% & fleet is below!
    const eye = [
      P.lerp(-220, -35, p),
      P.lerp(285, 48, Math.pow(p, 0.92)),
      P.lerp(135, 195, p)
    ];
    const tgt = [
      P.lerp(-40, 120, p),
      P.lerp(292, 20, P.ss(1.0, 3.8, t)),
      P.lerp(20, -20, p)
    ];
    P.beginFrame(eye, tgt, 60, t * 1.5, 3600, 0.0, [0.22, 0.25, 0.28]);

    // 195m Zeus Flying Battleship directly overhead filling TOP 45% in seconds 0..2!
    drawZeus195(-105 + adv * 1.35, 315, 72);

    // T0 ALLIED NORTH (FAR) COLUMN: Z = -180 (Carrier 280m + 3x 65m Destroyers, bows RIGHT)
    drawCarrier280(-180 + adv, 0, -190);
    drawDestroyer65(55 + adv, 0, -170);
    drawDestroyer65(165 + adv, 0, -160);
    drawDestroyer65(275 + adv, 0, -150);

    // T0 SOVIET SOUTH (NEAR) COLUMN: Z = +20 (2x 115m Dreadnoughts + 155m 6-Legged Iron Fortress, bows RIGHT)
    drawDreadnought115(-220 + adv, 0, 20);
    drawDreadnought115(-85 + adv, 0, 35);
    drawIronFortress155(85 + adv, 0, 18, true);

    drawReefAndFog(920, 1180);

    // Subtle haze fade in final 0.5s for squall transition
    if (t > 5.3) {
      const sq = P.ss(5.3, 6.0, t);
      box(P.T(eye[0] + 22, eye[1] - 4, eye[2] - 28), 80, 50, 4, C_FOG, 0.35, 0.85 * sq);
    }
    return;
  }

  // =========================================================================
  // L02b_A (Static): 30m above sea beside 155m Iron Fortress port flank (left 60%, top cropped!) + 3 destroyers right
  // =========================================================================
  if (key === 'L02b_A') {
    P.beginFrame([-155, 34, 182], [60, 22, -25], 54, 1.0, 3200, 0.0, [0.24, 0.27, 0.30]);
    drawIronFortress155(-55, 0, 24, true);
    drawDestroyer65(185, 0, -55);
    drawDestroyer65(305, 0, -75);
    drawDestroyer65(425, 0, -90);
    drawReefAndFog(950, 1220);
    return;
  }

  // =========================================================================
  // L02b_B (Static): 2m WATERLINE just off bow of 65m Allied Destroyer L->R (lower-left), 600m Reef + 1500m Fog Wall right!
  // =========================================================================
  if (key === 'L02b_B') {
    P.beginFrame([82, 3.0, 52], [225, 16, -22], 60, 2.0, 3400, 0.0, [0.25, 0.28, 0.31]);
    drawDestroyer65(106, 0, 28);
    drawReefAndFog(640, 880);
    return;
  }

  // =========================================================================
  // L04_A (Static): 1.5m deck-level on 280m Carrier! Compact 16m Hurricane left pointing RIGHT + kneeling shooter + 3 crew!
  // =========================================================================
  if (key === 'L04_A') {
    P.beginFrame([-52, 20.0, 24], [58, 22, -8], 52, 0.5, 3200, 0.0, [0.24, 0.27, 0.30]);
    drawCarrier280(-40, 0, 0);
    drawHurricane16(-8, 19.6, 5, 0, 0.55);
    drawHuman(-19, 18.3, 14, true);
    drawHuman(-28, 18.3, 16, true);
    drawHuman(-34, 18.3, 12, false);
    drawHuman(-4,  18.3, -9, true);
    drawDestroyer65(220, 0, -140);
    drawIronFortress155(260, 0, 190, false);
    drawReefAndFog(1150, 1380);
    return;
  }

  // =========================================================================
  // L04_B (Static): Same 280m deck panned RIGHT -> empty steam catapult lower-left, smooth 1500m Fog Wall right, TINY jet spark!
  // =========================================================================
  if (key === 'L04_B') {
    P.beginFrame([-52, 20.0, 24], [250, 54, -22], 52, 6.0, 3200, 0.0, [0.26, 0.29, 0.32]);
    drawCarrier280(-40, 0, 0);
    // Low steam ribbon along empty catapult slot
    P.seg([-15, 19.2, 5], [95, 20.0, 5], 1.6, C_FOG, 0.2, 0.55);
    // Tiny 16m jet far away at X=520 shrinking to a bright spark against the 1500m fog wall!
    drawHurricane16(510, 108, -28, 0.18, 1.8);
    drawReefAndFog(1050, 780, 0.28);
    return;
  }

  // =========================================================================
  // L05_B (Static): 18mm Cockpit POV -> 240m Sea Giga-Fortress FILLING ENTIRE WINDSCREEN + tiny 80m Naginata Cruiser!
  // =========================================================================
  if (key === 'L05_B') {
    P.beginFrame([-205, 36, 0], [0, 42, 0], 74, 3.0, 2000, 0.0, [0.28, 0.31, 0.34]);
    box(P.T(-203.2, 35.1, 0), 0.6, 0.55, 1.4, C_DARK);
    P.seg([-204.1, 35.3, -0.58], [-203.0, 36.65, -0.32], 0.045, C_DARK);
    P.seg([-204.1, 35.3,  0.58], [-203.0, 36.65,  0.32], 0.045, C_DARK);
    // Colossal 240m Giga-Fortress filling windscreen (top cropped out of frame!)
    drawGigaSea240(5, 0, 0);
    // 80m Naginata Cruiser right beside its flank looking like a small boat!
    drawNaginata80(-82, 0, 68);
    return;
  }

  // =========================================================================
  // X1 (Static): Forward deck of 155m Iron Fortress -> 1.8m Soviet Sailor dwarfed beside colossal hexagonal gun barrel base!
  // =========================================================================
  if (key === 'X1') {
    P.beginFrame([-11.5, 39.2, 19.5], [18, 39.0, 6], 48, 1.0, 1800, 0.0, [0.34, 0.37, 0.40]);
    drawIronFortress155(-22, 0, -2, false);
    drawHuman(-3.5, 37.0, 14.5, false);
    box(P.T(190, 90, 0), 15, 280, 900, C_GLOW, 0.72, 0.90);
    return;
  }

  // =========================================================================
  // L07_A (Static): Fixed 3m Waterline behind port quarter of 155m Iron Fortress (LEFT 60%, TOP CROPPED, 3 guns RIGHT, tiny crew!)
  // =========================================================================
  if (key === 'L07_A') {
    P.beginFrame([-168, 6.5, 192], [52, 32, -8], 54, 1.0, 3200, 0.0, [0.22, 0.25, 0.28]);
    drawIronFortress155(-72, 0, 18, true);
    box(P.T(360, 180, -30), 20, 420, 1800, C_GLOW, 0.55, 0.85);
    return;
  }

  // =========================================================================
  // L07_B (Static): Same Fixed 3m Camera -> Destroyer-Wide White Beam R->L + 100m Steam Column + Boiling Sea Trench!
  // =========================================================================
  if (key === 'L07_B') {
    P.beginFrame([-168, 6.5, 192], [52, 32, -8], 54, 4.5, 3200, 0.0, [0.26, 0.28, 0.30]);
    drawIronFortress155(-72, 0, 18, true);
    box(P.T(360, 180, -30), 20, 420, 1800, C_GLOW, 0.65, 0.85);
    // Destroyer-wide white beam lancing strictly R -> L into frontal armor!
    P.seg([355, 36, -22], [-18, 32, 16], 11.5, C_GLOW, 1.0, 0.96);
    // Boiling sea steam trench directly beneath the beam path
    P.seg([355, 3, -22], [-12, 4, 16], 7.5, C_FOG, 0.35, 0.75);
    // 100m tall steam & fire column erupting skyward at impact
    P.seg([-18, 22, 16], [-26, 138, 16], 20, C_GLOW, 0.55, 0.88);
    return;
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9256;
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
      send(method, params={}) {
        const cid = ++id;
        ws.send(JSON.stringify({ id: cid, method, params }));
        return new Promise((res, rej) => pending.set(cid, { res, rej }));
      },
      close: () => ws.close(),
    });
    ws.onerror = reject;
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) {
        const { res, rej } = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) rej(new Error(msg.error.message)); else res(msg.result);
      }
    };
  });
}

const STATICS = ['L02b_A', 'L02b_B', 'L04_A', 'L04_B', 'L05_B', 'X1', 'L07_A', 'L07_B'];
const TMP_DIR = path.join(OUT_DIR, '_tmp');
fs.mkdirSync(TMP_DIR, { recursive: true });

(async () => {
  try {
    const wsUrl = await waitCDP();
    const cdp = await connectWS(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
    await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
    await new Promise(r => setTimeout(r, 900));

    // 1. Render L02a 6.0s 24fps dynamic white-model video + L02a_wbA.jpg
    const fps = 24, dur = 6.0, total = Math.round(dur * fps);
    const fdir = path.join(TMP_DIR, 'L02a');
    fs.rmSync(fdir, { recursive: true, force: true });
    fs.mkdirSync(fdir, { recursive: true });
    for (let i = 0; i < total; i++) {
      const t = i / fps;
      await cdp.send('Runtime.evaluate', { expression: `window.renderShot('L02a', ${t.toFixed(4)}, ${dur})` });
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 90 });
      const buf = Buffer.from(data, 'base64');
      fs.writeFileSync(path.join(fdir, `f_${String(i).padStart(4, '0')}.jpg`), buf);
      if (i === 12) fs.writeFileSync(path.join(OUT_DIR, 'L02a_wbA.jpg'), buf); // 0.5s hero still under Zeus belly!
    }
    const vidOut = path.join(OUT_DIR, 'L02a_wb_6s.mp4');
    execSync(`ffmpeg -y -framerate ${fps} -i "${fdir}/f_%04d.jpg" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -movflags +faststart "${vidOut}" 2>/dev/null`);
    execSync(`ffmpeg -y -i "${vidOut}" -vf "fps=1,scale=320:180,tile=3x2" -frames:v 1 "${path.join(OUT_DIR, 'strip_L02a_wb.jpg')}" 2>/dev/null`);
    console.log('Rendered dynamic white-model:', vidOut);

    // 2. Render all 8 static white-model frames
    for (const k of STATICS) {
      await cdp.send('Runtime.evaluate', { expression: `window.renderShot('${k}', 0, 1)` });
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92 });
      const outJpg = path.join(OUT_DIR, `${k}_wb.jpg`);
      fs.writeFileSync(outJpg, Buffer.from(data, 'base64'));
      console.log('Rendered static white-model:', outJpg);
    }

    // 3. Build a 3x3 overview contact sheet of all 9 Act I v3.1 white-model stills for visual QA!
    execSync(`ffmpeg -y \
      -i "${OUT_DIR}/L02a_wbA.jpg" -i "${OUT_DIR}/L02b_A_wb.jpg" -i "${OUT_DIR}/L02b_B_wb.jpg" \
      -i "${OUT_DIR}/L04_A_wb.jpg" -i "${OUT_DIR}/L04_B_wb.jpg" -i "${OUT_DIR}/L05_B_wb.jpg" \
      -i "${OUT_DIR}/X1_wb.jpg" -i "${OUT_DIR}/L07_A_wb.jpg" -i "${OUT_DIR}/L07_B_wb.jpg" \
      -filter_complex "xstack=inputs=9:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0|0_h0+h3|w0_h0+h3|w0+w1_h0+h3,scale=1920:-1" \
      "${OUT_DIR}/overview_act1_v31_white_models.jpg" 2>/dev/null`);
    console.log('Overview created:', path.join(OUT_DIR, 'overview_act1_v31_white_models.jpg'));
    cdp.close();
  } finally {
    chrome.kill('SIGKILL');
    fs.rmSync(TMP_DIR, { recursive: true, force: true });
  }
})();
