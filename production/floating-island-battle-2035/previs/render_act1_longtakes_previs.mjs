#!/usr/bin/env node
// Renders 4 clean 24fps 3D White-Model Long-Take Motion Guides for Act I (L01, L02, L04, L07):
//   L01 (10s): Orbital Soviet Solar Satellite glide -> continuous accelerating vertical plunge into Pacific cyclone eye
//   L02 (10s): Cloud descent -> Left->Right sweep over joint Soviet-Allied armada -> 2m sea-skimming pass by right-facing Destroyer bow & 600m Reef
//   L04 (9s):  Storm fleet hold -> wet carrier flight deck explosive steam catapult -> Hurricane jet exponential L->R launch into right fog wall
//   L07 (8s):  1.8s tense storm hold -> white-gold core ignites inside right fog -> blinding R->L thermal plasma beam slams right-facing 155m Iron Fortress -> 100m steam shockwave
import fs from 'fs';
import path from 'path';
import { spawn, execSync } from 'child_process';

const ROOT = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const OUT_DIR = path.join(ROOT, 'clean_motion');
fs.mkdirSync(OUT_DIR, { recursive: true });

const LIB_SRC = fs.readFileSync(path.join(ROOT, 'lib_previs_3d.js'), 'utf8');
const HTML_PATH = path.join(OUT_DIR, '_host_act1_longtakes.html');

const hostHtml = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;overflow:hidden;background:#0a0f14}
canvas{display:block;width:1280px;height:720px}
</style></head><body><canvas id="c" width="1280" height="720"></canvas><script>
${LIB_SRC}

Previs3D.init(document.getElementById('c'));
const P = Previs3D;
const G_STEEL = [0.46, 0.50, 0.54];
const G_DARK  = [0.22, 0.25, 0.29];
const G_LIGHT = [0.76, 0.80, 0.84];
const G_RED   = [0.68, 0.24, 0.20];
const G_GOLD  = [0.85, 0.72, 0.38];
const G_BEAM  = [1.00, 0.94, 0.72];
const G_WHITE = [0.97, 0.98, 1.00];
const G_FIRE  = [1.00, 0.52, 0.14];
const G_FOG   = [0.62, 0.67, 0.71];

function box(P, M, sx, sy, sz, c, e=0, a=1) { P.draw(P.BOX, P.mul(M, P.S(sx, sy, sz)), c, e, a); }
function sph(P, M, r, c, e=0, a=1) { P.draw(P.SPHERE, P.mul(M, P.S(r, r, r)), c, e, a); }
function xpt(M, p) { return [M[0]*p[0]+M[4]*p[1]+M[8]*p[2]+M[12], M[1]*p[0]+M[5]*p[1]+M[9]*p[2]+M[13], M[2]*p[0]+M[6]*p[1]+M[10]*p[2]+M[14]]; }

function drawHurricane(P, M, burner=1.0) {
  box(P, M, 14, 2.2, 4.2, G_STEEL);
  box(P, P.mul(M, P.T(7.5, -0.2, 0)), 4.5, 1.4, 2.0, G_LIGHT);
  box(P, P.mul(M, P.T(-1.5, 0, 0)), 5.5, 0.6, 13.5, G_STEEL);
  box(P, P.mul(M, P.T(-5.5, 2.2, 2.2)), 3.2, 3.0, 0.45, G_DARK);
  box(P, P.mul(M, P.T(-5.5, 2.2, -2.2)), 3.2, 3.0, 0.45, G_DARK);
  if (burner > 0.1) {
    P.seg(xpt(M, [-7.2, 0, 1.0]), xpt(M, [-7.2 - 11*burner, 0, 1.0]), 0.85, G_FIRE, 1.0, 0.92);
    P.seg(xpt(M, [-7.2, 0, -1.0]), xpt(M, [-7.2 - 11*burner, 0, -1.0]), 0.85, G_FIRE, 1.0, 0.92);
  }
}

window.renderShot = function(key, t, dur) {
  // =========================================================================
  // L01 (10.0s): Orbital Soviet Solar Satellite -> Continuous Plunge into Cyclone Eye
  // =========================================================================
  if (key === 'L01') {
    const plunge = P.ss(3.2, 9.6, t);
    const accel = Math.pow(plunge, 2.3);
    // Start in orbit at Y=620 looking slightly down-right past satellite truss toward cyclone eye at (0,0,0)
    const eye = [
      P.lerp(-85, 0, P.ss(0, 6.0, t)),
      P.lerp(560, 26, accel),
      P.lerp(135, 12, P.ss(0, 8.5, t))
    ];
    const tgt = [
      P.lerp(18, 0, P.ss(2.0, 6.5, t)),
      P.lerp(310, -40, P.ss(2.2, 9.0, t)),
      P.lerp(-15, 0, P.ss(2.0, 7.0, t))
    ];
    const fov = P.lerp(48, 76, P.ss(3.5, 9.5, t));
    const sky = [P.lerp(0.01, 0.13, P.ss(6.0, 9.8, t)), P.lerp(0.015, 0.16, P.ss(6.0, 9.8, t)), P.lerp(0.025, 0.20, P.ss(6.0, 9.8, t))];
    P.beginFrame(eye, tgt, fov, t, 2800, 0.0, sky);

    // Brutalist Soviet orbital satellite truss passing overhead (Y=515)
    const satX = -30 + t * 14;
    const Msat = P.mul(P.T(satX, 518, 45), P.RY(0.28));
    box(P, Msat, 120, 9, 10, G_STEEL);
    box(P, P.mul(Msat, P.T(-15, 0, 0)), 22, 16, 16, G_DARK);
    box(P, P.mul(Msat, P.T(32, 0, 0)), 18, 14, 14, G_RED);
    // Huge solar wing panels
    box(P, P.mul(Msat, P.T(-10, 2, -46)), 28, 1.2, 68, G_GOLD, 0.15);
    box(P, P.mul(Msat, P.T(-10, 2, 46)), 28, 1.2, 68, G_GOLD, 0.15);
    box(P, P.mul(Msat, P.T(38, 2, -42)), 24, 1.2, 58, G_GOLD, 0.15);
    box(P, P.mul(Msat, P.T(38, 2, 42)), 24, 1.2, 58, G_GOLD, 0.15);
    // Hair-thin laser relay beam locking downward into cyclone eye (1.2s - 4.2s)
    if (t > 1.0 && t < 4.5) {
      P.seg([satX + 20, 512, 45], [0, 35, 0], 0.55, G_WHITE, 1.0, 0.85);
    }

    // Giant swirling cyclone cloud rings descending from Y=260 down to Y=15!
    for (let ring = 0; ring < 26; ring++) {
      const ang = ring * 0.68 - t * 0.45;
      const rad = 32 + ring * 13;
      const cy = 12 + ring * 6.5;
      const cx = Math.cos(ang) * rad;
      const cz = Math.sin(ang) * rad;
      sph(P, P.T(cx, cy, cz), 22 + (ring % 4) * 8, G_FOG, 0.0, 0.78);
    }
    return;
  }

  // =========================================================================
  // L02 (10.0s): Cloud Descent -> L->R Armada Sweep -> 2m Wet-Lens Destroyer Bow + 600m Reef
  // =========================================================================
  if (key === 'L02') {
    const desc = P.ss(0.0, 5.8, t);
    const skim = P.ss(5.2, 10.0, t);
    // Start high (Y=135) looking across Left->Right armada, swoop smoothly down to 2m sea-skimming level beside Destroyer bow!
    const eye = [
      P.lerp(-220, 125, P.ss(0.0, 9.6, t)),
      P.lerp(135, 6.5, desc) + Math.sin(t * 9.0) * 0.4 * skim,
      P.lerp(245, 72, desc)
    ];
    const tgt = [
      P.lerp(45, 290, P.ss(0.0, 9.8, t)),
      P.lerp(18, 24, skim),
      P.lerp(-20, -15, desc)
    ];
    P.beginFrame(eye, tgt, P.lerp(50, 62, skim), t * 2.0, 2600, 0.0, [0.11, 0.14, 0.18]);

    // Fleet advancing steadily LEFT -> RIGHT!
    const adv = t * 14;
    // Upper sky: 195m Zeus Warship flying L->R
    P.drawZeus(P.T(-95 + adv * 1.4, 88, -110));
    // Upper sea lane: 155m Soviet Iron Fortress + Dreadnought facing RIGHT
    P.drawIronFortressSea(P.T(-70 + adv, 0, -55), 0);
    P.drawDreadnought(P.T(-155 + adv, 0, -70));
    // Mid/lower sea lane: Allied Aircraft Carrier + Assault Destroyer facing RIGHT
    P.drawCarrier(P.T(-15 + adv, 0, 18));
    P.drawAssaultDestroyer(P.T(75 + adv * 1.15, 0, 42));
    // Distant right: colossal 600m jagged Reef + dense fog wall on far right
    P.drawReef(P.T(390, 0, -45), 0.0);
    for (let f = 0; f < 10; f++) {
      sph(P, P.T(460, 25 + (f % 3) * 35, -180 + f * 40), 75, G_FOG, 0.0, 0.55);
    }
    return;
  }

  // =========================================================================
  // L04 (9.0s): Storm Fleet Hold -> Wet Carrier Catapult -> Hurricane Exponential L->R into Right Fog
  // =========================================================================
  if (key === 'L04') {
    const launchT = 2.4;
    const post = Math.max(0, t - launchT);
    // Low deck-edge camera OUTSIDE port side (Z=+58, Y=24) looking slightly forward-right along full flight deck & right fog!
    const pan = P.ss(launchT, 8.2, t);
    const vib = (t > launchT - 0.4 && t < launchT + 2.5) ? Math.sin(t * 110) * 0.35 : 0;
    const eye = [-72, 26 + vib, 58];
    const tgt = [P.lerp(18, 225, pan), P.lerp(18, 56, pan), P.lerp(0, -18, pan)];
    P.beginFrame(eye, tgt, P.lerp(54, 48, pan), t * 2.2, 2200, 0.0, [0.13, 0.16, 0.20]);

    // Foreground Carrier flight deck facing RIGHT
    P.drawCarrier(P.T(-18, 0, 0));
    // Background left-mid sea: Soviet Iron Fortress holding station facing RIGHT
    P.drawIronFortressSea(P.T(-120, 0, -145), 0);

    // Catapult steam clouds erupting along deck (1.2s -> 5.5s)
    if (t > 0.8) {
      for (let s = 0; s < 10; s++) {
        const sx = -20 + s * 8 + (t - 0.8) * 6;
        const sy = 16.5 + Math.sin(t * 3 + s) * 1.2 + Math.min(8, (t - 0.8) * 1.8);
        sph(P, P.T(sx, sy, (s % 3 - 1) * 4), 4.5 + (s % 3) * 1.5, G_WHITE, 0.0, 0.45);
      }
    }

    // Hurricane Recon Jet: poised on bow rail (0 -> 2.6s), then EXPONENTIAL catapult acceleration L->R climbing into right fog wall!
    const jx = (t < launchT) ? (-12 + t * 1.5) : (-8.1 + post * 22 + post * post * 38);
    const jy = (t < launchT) ? 17.5 : (17.5 + Math.max(0, post - 1.1) * Math.max(0, post - 1.1) * 14);
    const pitch = (t < launchT + 1.0) ? 0.0 : Math.min(0.28, (post - 1.0) * 0.14);
    drawHurricane(P, P.mul(P.T(jx, jy, 0), P.RZ(pitch)), t > 1.8 ? 1.2 : 0.35);

    // Dense milky-grey fog wall sealing the RIGHT edge!
    for (let f = 0; f < 10; f++) {
      sph(P, P.T(260, 25 + (f % 3) * 32, -110 + f * 26), 68, G_FOG, 0.0, 0.72);
    }
    return;
  }

  // =========================================================================
  // L07 (8.0s): 1.8s Tense Hold -> Right Fog Core Ignites -> R->L Thermal Plasma Beam Slams Right-Facing 155m Iron Fortress!
  // =========================================================================
  if (key === 'L07') {
    const chargeT = 1.1;
    const beamT = 1.85;
    const hitT = 2.15;
    const shake = (t >= hitT) ? Math.exp(-(t - hitT) * 0.55) * 4.5 * Math.sin(t * 115) : 0;

    // Wide low storm-sea camera watching right-facing Iron Fortress on left-center vs ghostly Giga-Fortress in right fog!
    const eye = [shake, 26 + shake * 0.6, 210];
    const tgt = [15, 34, -20];
    P.beginFrame(eye, tgt, 52, t * 2.0, 2400, 0.0, [0.11, 0.14, 0.18]);

    // Left-center: 155m Soviet Iron Fortress facing STRICTLY RIGHT! Rocks back violently on impact!
    const recoil = (t >= hitT) ? Math.min(0.14, (t - hitT) * 0.18) * Math.exp(-(t - hitT) * 0.35) : 0;
    const rShift = (t >= hitT) ? -Math.min(18, (t - hitT) * 10) : 0;
    P.drawIronFortressSea(P.mul(P.T(-75 + rShift, 0, -10), P.RZ(recoil)), t >= hitT ? 0.5 : 0);

    // Far right inside mist: 240m Sea Giga-Fortress silhouette clearly visible on right third!
    const charge = P.ss(chargeT, beamT, t);
    P.drawGigaSea(P.T(148, 0, -55), charge);
    // Dense mist partially concealing right Giga-Fortress
    for (let f = 0; f < 6; f++) {
      sph(P, P.T(135, 22 + (f % 3) * 24, -18 + (f - 3) * 24), 42, G_FOG, 0.0, 0.32);
    }

    // Blinding RIGHT -> LEFT thermal plasma beam erupting at t=1.85s -> slams Iron Fortress at t=2.15s!
    if (t >= beamT && t < 5.6) {
      const sweep = Math.min(1.0, (t - beamT) / (hitT - beamT));
      const fade = (t > 4.6) ? Math.max(0, 1.0 - (t - 4.6)) : 1.0;
      const p1 = [132, 62, -48];
      const pHit = [-32 + rShift, 34, -8];
      const p2 = [P.lerp(p1[0], pHit[0], sweep), P.lerp(p1[1], pHit[1], sweep), P.lerp(p1[2], pHit[2], sweep)];
      const rad = (11 + Math.sin(t * 140) * 1.8) * fade;
      P.seg(p1, p2, rad, G_BEAM, 1.0, 0.94 * fade);
      P.seg(p1, p2, rad * 0.45, G_WHITE, 1.0, 0.99 * fade);
    }

    // Catastrophic 100m steam + molten fire explosion erupting skyward from hit point (2.15s -> 8.0s)!
    if (t >= hitT) {
      const kdt = t - hitT;
      const hx = -32 + rShift;
      P.drawExplosion(hx, 38 + kdt * 12, -6, 22 + Math.min(58, kdt * 28), Math.max(0.2, 1.0 - kdt * 0.14));
      // Tall white steam pillar rising skyward
      for (let c = 0; c < 6; c++) {
        sph(P, P.T(hx - c * 4, 48 + c * 18 + kdt * 14, -6), 16 + c * 4 + kdt * 3, G_WHITE, 0.15, Math.max(0.15, 0.72 - kdt * 0.08));
      }
    }
  }
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const port = 9253;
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

const SCENES = [
  { key: 'L04', dur: 9.0,  out: 'clean_motion_L04_carrier_catapult_9s.mp4' },
  { key: 'L07', dur: 8.0,  out: 'clean_motion_L07_ambush_beam_8s.mp4' },
];

const TMP_DIR = path.join(OUT_DIR, '_tmp_act1_lt');
fs.mkdirSync(TMP_DIR, { recursive: true });
(async () => {
  try {
    const wsUrl = await waitCDP();
    const cdp = await connectWS(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
    await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
    await new Promise(r => setTimeout(r, 900));

    for (const sc of SCENES) {
      const fps = 24;
      const total = Math.round(sc.dur * fps);
      const outPath = path.join(OUT_DIR, sc.out);
      const fdir = path.join(TMP_DIR, sc.key);
      fs.rmSync(fdir, { recursive: true, force: true });
      fs.mkdirSync(fdir, { recursive: true });

      for (let i = 0; i < total; i++) {
        const t = i / fps;
        await cdp.send('Runtime.evaluate', { expression: `window.renderShot('${sc.key}', ${t.toFixed(4)}, ${sc.dur})` });
        const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 88 });
        fs.writeFileSync(path.join(fdir, `f_${String(i).padStart(4, '0')}.jpg`), Buffer.from(data, 'base64'));
      }
      execSync(`ffmpeg -y -framerate ${fps} -i "${fdir}/f_%04d.jpg" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -movflags +faststart "${outPath}" 2>/dev/null`);

      const stripPath = path.join(OUT_DIR, `strip_${sc.out.replace('.mp4', '.jpg')}`);
      const sampleFps = (6.0 / sc.dur).toFixed(4);
      execSync(`ffmpeg -y -i "${outPath}" -vf "fps=${sampleFps},scale=320:180,drawtext=text='${sc.key} %{pts\\:hms}':x=4:y=4:fontsize=15:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=3x2" -frames:v 1 "${stripPath}" 2>/dev/null`);
      console.log(`Rendered: ${outPath} | Strip: ${stripPath}`);
    }
    cdp.close();
  } finally {
    chrome.kill('SIGKILL');
    fs.rmSync(TMP_DIR, { recursive: true, force: true });
  }
})();
