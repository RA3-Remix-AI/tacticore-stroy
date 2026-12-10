#!/usr/bin/env node
/**
 * Batch Render ALL 12 Epic Director Previs Scenes (PV-01 .. PV-12) in a SINGLE Chrome WebGL2 Session!
 * Outputs:
 *   - 12x individual 1920x1080 24fps 5.0s MP4s (pv01..pv12)
 *   - 1x 60-second Master Reel combining all 12 scenes (previs_master_reel_12scenes.mp4)
 *   - 3x 4K-crisp Director Keyframe Contact Sheets (PV01-04, PV05-08, PV09-12)
 */
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const TMP_DIR = path.join(OUT_DIR, '_batch_frames');
fs.mkdirSync(TMP_DIR, { recursive: true });

const HTML_PATH = path.join(OUT_DIR, '_host_12_previs.html');
const hostHtml = `<!doctype html>
<html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1920px; height:1080px; overflow:hidden; background:#0d131c; font-family:"DIN Alternate","PingFang SC",monospace; }
canvas { position:absolute; inset:0; width:1920px; height:1080px; }
#hud { position:absolute; inset:0; pointer-events:none; color:#dbe7f5; display:flex; flex-direction:column; justify-content:space-between; padding:20px 30px; }
.bar { display:flex; justify-content:space-between; align-items:center; background:rgba(8,14,22,0.74); border:1px solid rgba(148,163,184,0.32); padding:8px 16px; border-radius:3px; font-size:15px; letter-spacing:1.1px; }
.amber { color:#fbbf24; font-weight:700; }
.cyan { color:#38bdf8; font-weight:700; }
.red { color:#f87171; font-weight:700; }
.safe { position:absolute; left:96px; right:96px; top:72px; bottom:72px; border:1px dashed rgba(148,163,184,0.18); }
.cross { position:absolute; left:50%; top:50%; width:36px; height:36px; transform:translate(-50%,-50%); opacity:0.28; }
.cross:before,.cross:after { content:""; position:absolute; background:#94a3b8; }
.cross:before { left:17px; top:0; width:2px; height:36px; }
.cross:after { top:17px; left:0; height:2px; width:36px; }
</style></head><body>
<canvas id="gl" width="1920" height="1080"></canvas>
<div class="safe"></div><div class="cross"></div>
<div id="hud">
  <div class="bar">
    <div id="hdrTitle"><span class="amber">PREVIS</span> · LOADING</div>
    <div id="hdrPhase" class="cyan">PHASE</div>
  </div>
  <div class="bar">
    <div id="ftrCam">CAM</div>
    <div id="ftrPhys">PHYSICS</div>
    <div id="ftrTc">00:00.00 · F000/120 · 24fps</div>
  </div>
</div>
<script src="lib_previs_3d.js"></script>
<script src="scenes_12_director.js"></script>
<script>
Previs3D.init(document.getElementById('gl'));
window.renderScene = function(key, t, fIdx) {
  const sc = window.SCENES_12[key];
  const info = sc.render(window.Previs3D, t);
  document.getElementById('hdrTitle').innerHTML = '<span class="amber">' + sc.id + '</span> · ' + sc.act + ' · ' + sc.title;
  const pEl = document.getElementById('hdrPhase');
  pEl.textContent = info.phase;
  pEl.className = info.phase.startsWith('3/') || info.phase.includes('KILL') || info.phase.includes('HIT') || info.phase.includes('IMPACTS') ? 'red' : (info.phase.startsWith('2/') ? 'amber' : 'cyan');
  document.getElementById('ftrCam').textContent = info.cam;
  document.getElementById('ftrPhys').textContent = info.phys;
  document.getElementById('ftrTc').textContent = '00:0' + t.toFixed(2) + ' · F' + String(fIdx).padStart(3,'0') + '/120 · 24fps';
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

const KEYS = ['PV01','PV02','PV03','PV04','PV05','PV06','PV07','PV08','PV09','PV10','PV11','PV12'];
const NAMES = {
  PV01: 'pv01_dual_lane_armada',
  PV02: 'pv02_giga_ambush_salvo',
  PV03: 'pv03_iron_fortress_assault',
  PV04: 'pv04_mig31_midway_dive',
  PV05: 'pv05_pioneer_apoc_epic',
  PV06: 'pv06_iron_capsize_zeus',
  PV07: 'pv07_missouri_drift',
  PV08: 'pv08_v4_missile_pov',
  PV09: 'pv09_soviet_orbital_drop',
  PV10: 'pv10_reef_shatter_steel',
  PV11: 'pv11_cryo_harbinger_zeus',
  PV12: 'pv12_cryo_tanya_reef_gate',
};

const port = 9241;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', '--use-gl=angle', '--use-angle=metal', '--enable-webgl',
  '--ignore-gpu-blocklist', '--hide-scrollbars', '--window-size=1920,1080',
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

const keyPicks = {}; // key -> [early, mid, climax] jpg paths
const mp4List = [];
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
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `file://${HTML_PATH}` });
  await new Promise(r => setTimeout(r, 700));

  const FPS = 24, TOTAL = 120;
  for (const key of KEYS) {
    const sDir = path.join(TMP_DIR, key);
    fs.mkdirSync(sDir, { recursive: true });
    for (let f = 0; f < TOTAL; f++) {
      const t = f / FPS;
      const ev = await send('Runtime.evaluate', { expression: `window.renderScene('${key}', ${t.toFixed(4)}, ${f});` });
      if (ev.exceptionDetails) throw new Error(`${key} f=${f}: ` + JSON.stringify(ev.exceptionDetails));
      const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 90 });
      fs.writeFileSync(path.join(sDir, `f_${String(f).padStart(4,'0')}.jpg`), Buffer.from(data, 'base64'));
    }
    const mp4 = path.join(OUT_DIR, `${NAMES[key]}.mp4`);
    execFileSync('ffmpeg', [
      '-y', '-framerate', '24', '-i', path.join(sDir, 'f_%04d.jpg'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-movflags', '+faststart', mp4,
    ], { stdio: 'pipe' });
    mp4List.push(mp4);

    // Save 3 signature stills per scene (early/mid/climax) for director sheets
    const pickIdx = key === 'PV07' ? [18, 62, 102] : (key === 'PV10' ? [26, 56, 104] : [14, 62, 92]);
    keyPicks[key] = pickIdx.map((idx, j) => {
      const dst = path.join(TMP_DIR, `${key}_pick${j}.jpg`);
      fs.copyFileSync(path.join(sDir, `f_${String(idx).padStart(4,'0')}.jpg`), dst);
      return dst;
    });
    fs.rmSync(sDir, { recursive: true, force: true });
    console.log(`DONE ${key} -> ${path.basename(mp4)}`);
  }
} finally {
  try { ws?.close(); } catch {}
  chrome.kill('SIGTERM');
}

// Assemble 60s Master Reel combining all 12 Previs scenes seamlessly!
const concatTxt = path.join(TMP_DIR, 'concat.txt');
fs.writeFileSync(concatTxt, mp4List.map(p => `file '${p}'`).join('\n') + '\n');
const masterReel = path.join(OUT_DIR, 'previs_master_reel_12scenes.mp4');
execFileSync('ffmpeg', [
  '-y', '-f', 'concat', '-safe', '0', '-i', concatTxt,
  '-c', 'copy', '-movflags', '+faststart', masterReel,
], { stdio: 'pipe' });

// Build 3 High-Res Director Review Sheets (4 scenes x 3 beats = 12 frames per sheet: 3 cols x 4 rows!)
function buildSheet(keys4, outFile) {
  const inputs = [], filters = [];
  let idx = 0;
  for (const k of keys4) {
    for (const p of keyPicks[k]) {
      inputs.push('-i', p);
      filters.push(`[${idx}:v]scale=640:360[v${idx}]`);
      idx++;
    }
  }
  const layout = [];
  for (let r=0;r<4;r++) for (let c=0;c<3;c++) layout.push(`${c*640}_${r*360}`);
  const vs = Array.from({length: 12}, (_,i)=>`[v${i}]`).join('');
  filters.push(`${vs}xstack=inputs=12:layout=${layout.join('|')}[out]`);
  execFileSync('ffmpeg', [
    '-y', ...inputs, '-filter_complex', filters.join(';'),
    '-map', '[out]', '-q:v', '2', '-frames:v', '1', outFile,
  ], { stdio: 'pipe' });
  console.log('BUILT SHEET:', path.basename(outFile));
}

buildSheet(['PV01','PV02','PV03','PV04'], path.join(OUT_DIR, 'previs_review_part1_PV01_04.jpg'));
buildSheet(['PV05','PV06','PV07','PV08'], path.join(OUT_DIR, 'previs_review_part2_PV05_08.jpg'));
buildSheet(['PV09','PV10','PV11','PV12'], path.join(OUT_DIR, 'previs_review_part3_PV09_12.jpg'));
fs.rmSync(TMP_DIR, { recursive: true, force: true });
console.log('ALL 12 EPIC PREVIS + 60s MASTER REEL + 3 DIRECTOR SHEETS COMPLETE!');
