#!/usr/bin/env node
// Full-Film 6-Act 3D White-Model Animatic Renderer (6 Parallel Headless Chrome Workers!)
// Renders all 93 shots (Acts I-VI) at 1280x720, 12fps (exported smooth 24fps H.264)
// + 6 per-Act MP4s + 6 per-Act 16-frame QA contact sheets + timeline JSON for audio synth!
import fs from 'fs';
import path from 'path';
import { spawn, execSync } from 'child_process';

const ROOT = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs';
const OUT  = path.join(ROOT, 'full_animatic');
const ACTS_DIR = path.join(OUT, 'acts');
const QA_DIR   = path.join(OUT, 'qa');
const TMP_DIR  = path.join(OUT, '_tmp_frames');
fs.mkdirSync(ACTS_DIR, { recursive: true });
fs.mkdirSync(QA_DIR, { recursive: true });
fs.mkdirSync(TMP_DIR, { recursive: true });

const LIB_SRC = fs.readFileSync(path.join(ROOT, 'lib_previs_3d.js'), 'utf8');
const P1_SRC  = fs.readFileSync(path.join(OUT, 'animatic_scenes_part1.js'), 'utf8');
const P2_SRC  = fs.readFileSync(path.join(OUT, 'animatic_scenes_part2.js'), 'utf8');

const HTML_PATH = path.join(OUT, '_host_full_animatic.html');
const hostHtml = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;overflow:hidden;background:#06080c}
#wrap{position:relative;width:1280px;height:720px}
canvas{position:absolute;left:0;top:0;width:1280px;height:720px;display:block}
</style></head><body>
<div id="wrap">
  <canvas id="gl" width="1280" height="720"></canvas>
  <canvas id="hud" width="1280" height="720"></canvas>
  <canvas id="comp" width="1280" height="720" style="display:none"></canvas>
</div>
<script>
${LIB_SRC}
Previs3D.init(document.getElementById('gl'));
${P1_SRC}
${P2_SRC}

const glC   = document.getElementById('gl');
const hudC  = document.getElementById('hud');
const compC = document.getElementById('comp');
const hudCtx  = hudC.getContext('2d');
const compCtx = compC.getContext('2d');

// Precompute cumulative start times & act groupings
let acc = 0;
window.SHOT_META = Animatic.SHOTS.map((s, idx) => {
  const start = acc;
  acc += s.dur;
  return { idx, id: s.id, act: s.act, title: s.title, dur: s.dur, start, end: acc, mode: s.mode, note: s.note };
});
window.TOTAL_DUR = acc;

window.renderAnimaticFrame = function(shotIdx, localT, globalT) {
  const shot = Animatic.SHOTS[shotIdx];
  shot.render(localT, shot.dur);
  Animatic.drawHUD(hudCtx, 1280, 720, shot, localT, globalT, window.TOTAL_DUR);

  // Special S86 minimalist cinema end title card
  if (shot.id === 'S86') {
    const a = Math.min(1, localT / 1.2);
    hudCtx.save();
    hudCtx.textAlign = 'center';
    hudCtx.textBaseline = 'middle';
    hudCtx.fillStyle = \`rgba(242, 246, 250, \${a.toFixed(3)})\`;
    hudCtx.font = 'bold 46px "PingFang SC", sans-serif';
    hudCtx.fillText('2035 · 浮岛海战', 640, 328);
    hudCtx.fillStyle = \`rgba(195, 210, 224, \${Math.max(0, (localT-0.7)/1.1).toFixed(3)})\`;
    hudCtx.font = '26px "PingFang SC", sans-serif';
    hudCtx.fillText('风停了，海晴了。没有赢家。', 640, 396);
    hudCtx.restore();
  }

  // Synchronously composite WebGL + 2D HUD onto compC and return base64 JPEG!
  compCtx.drawImage(glC, 0, 0);
  compCtx.drawImage(hudC, 0, 0);
  return compC.toDataURL('image/jpeg', 0.85).slice(23);
};
</script></body></html>`;
fs.writeFileSync(HTML_PATH, hostHtml, 'utf8');

async function waitCDP(port) {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (r.ok) {
        const list = await r.json();
        const page = list.find(t => t.type === 'page');
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await new Promise(r => setTimeout(r, 200));
  }
  throw new Error('CDP timeout on port ' + port);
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

function launchChrome(port) {
  return spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
    '--headless=new', '--use-gl=angle', '--use-angle=metal', '--enable-webgl',
    '--ignore-gpu-blocklist', '--hide-scrollbars', '--window-size=1280,720',
    `--remote-debugging-port=${port}`, 'about:blank',
  ], { stdio: 'ignore' });
}

const FPS = 12;

async function renderActWorker(actNum, actPrefix, shots, port) {
  const chrome = launchChrome(port);
  const fdir = path.join(TMP_DIR, `act${actNum}`);
  fs.rmSync(fdir, { recursive: true, force: true });
  fs.mkdirSync(fdir, { recursive: true });
  try {
    const wsUrl = await waitCDP(port);
    const cdp = await connectWS(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
    await new Promise(r => setTimeout(r, 700));

    let fIdx = 0;
    for (const s of shots) {
      const nFrames = Math.max(1, Math.round(s.dur * FPS));
      for (let i = 0; i < nFrames; i++) {
        const localT = i / FPS;
        const globalT = s.start + localT;
        const res = await cdp.send('Runtime.evaluate', {
          expression: `window.renderAnimaticFrame(${s.idx}, ${localT.toFixed(4)}, ${globalT.toFixed(4)})`,
          returnByValue: true,
        });
        if (res.exceptionDetails) {
          throw new Error(`JS error in ${s.id}: ${res.exceptionDetails.text} ${res.exceptionDetails.exception?.description||''}`);
        }
        const b64 = res.result.value;
        fs.writeFileSync(path.join(fdir, `f_${String(fIdx++).padStart(5, '0')}.jpg`), Buffer.from(b64, 'base64'));
      }
    }
    cdp.close();

    const actMp4 = path.join(ACTS_DIR, `Act${actNum}_Animatic.mp4`);
    execSync(`ffmpeg -y -framerate ${FPS} -i "${fdir}/f_%05d.jpg" -vf "fps=24" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -movflags +faststart "${actMp4}" 2>/dev/null`);
    // Build 16-frame 4x4 QA sheet for this Act!
    const actDur = shots.reduce((a, b) => a + b.dur, 0);
    const qaJpg = path.join(QA_DIR, `QA_Act${actNum}.jpg`);
    execSync(`ffmpeg -y -i "${actMp4}" -vf "fps=${(16.0/actDur).toFixed(5)},scale=480:-1,tile=4x4" -frames:v 1 "${qaJpg}" 2>/dev/null`);
    console.log(`[ACT ${actNum}] DONE: ${shots.length} shots, ${actDur.toFixed(1)}s (${fIdx} frames) -> ${actMp4}`);
    return { actNum, actMp4, qaJpg, actDur, shotCount: shots.length };
  } finally {
    chrome.kill('SIGKILL');
    fs.rmSync(fdir, { recursive: true, force: true });
  }
}

(async () => {
  // First probe shot metadata using a quick single Chrome instance
  const probeChrome = launchChrome(9260);
  let meta = [], totalDur = 0;
  try {
    const wsUrl = await waitCDP(9260);
    const cdp = await connectWS(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Page.navigate', { url: 'file://' + HTML_PATH });
    await new Promise(r => setTimeout(r, 700));
    const r = await cdp.send('Runtime.evaluate', { expression: 'JSON.stringify({meta: window.SHOT_META, totalDur: window.TOTAL_DUR})', returnByValue: true });
    const parsed = JSON.parse(r.result.value);
    meta = parsed.meta;
    totalDur = parsed.totalDur;
    cdp.close();
  } finally {
    probeChrome.kill('SIGKILL');
  }

  fs.writeFileSync(path.join(OUT, 'timeline_meta.json'), JSON.stringify({ totalDur, shotCount: meta.length, shots: meta }, null, 2));
  console.log(`Loaded ${meta.length} shots across 6 Acts, total duration = ${totalDur.toFixed(1)}s (${(totalDur/60).toFixed(2)} min). Launching 6 parallel workers...`);

  const actPrefixes = ['ACT I ', 'ACT II ', 'ACT III ', 'ACT IV ', 'ACT V ', 'ACT VI '];
  const jobs = actPrefixes.map((pref, i) => {
    const actShots = meta.filter(s => s.act.startsWith(pref));
    return renderActWorker(i + 1, pref, actShots, 9261 + i);
  });

  const results = await Promise.all(jobs);
  console.log('ALL 6 ACTS RENDERED SUCCESSFULLY!', results.map(r => `Act${r.actNum}:${r.actDur.toFixed(1)}s`).join(' | '));
})();
