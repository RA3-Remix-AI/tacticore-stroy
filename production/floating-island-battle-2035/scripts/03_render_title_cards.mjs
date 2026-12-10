#!/usr/bin/env node
/**
 * Renders crisp 4K (3840x2160) transparent PNG military title/geo overlay cards via Headless Chrome
 * so AI video clips stay 100% text-free and all typography matches theatrical IMAX quality.
 */
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const OUT_DIR = '/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/cards_4k';
fs.mkdirSync(OUT_DIR, { recursive: true });

const CARDS = [
  {
    file: 'card_01_opening_geo.png',
    mode: 'lower_third',
    kicker: 'OPERATION REEF // PACIFIC THEATER',
    zh: '2035 · 距升阳浮岛 120 公里',
    en: '2035 · 120 KM OFF EMPIRE FLOATING ISLAND',
    accent: '#38bdf8'
  },
  {
    file: 'card_02_act3_holdfire.png',
    mode: 'lower_third',
    kicker: 'PRIORITY ZERO // ENCRYPTED DIRECTIVE',
    zh: '第三幕 · 静默死令',
    en: 'ACT III · ORDER OF SILENCE',
    accent: '#ef4444'
  },
  {
    file: 'card_03_epilogue_main.png',
    mode: 'center_title',
    kicker: 'TACTICORE // REMIX-AI CHRONICLE',
    zh: '钢礁之下',
    en: 'BENEATH THE IRON REEF',
    accent: '#f59e0b'
  }
];

function buildHtml(card) {
  const isCenter = card.mode === 'center_title';
  return `<!doctype html><html><head><meta charset="utf-8"><style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body { width: 3840px; height: 2160px; background: transparent; overflow: hidden;
      font-family: -apple-system, "PingFang SC", "Noto Sans SC", "Helvetica Neue", sans-serif; }
    .wrap { width: 3840px; height: 2160px; display: flex; flex-direction: column;
      ${isCenter ? 'align-items: center; justify-content: center; text-align: center;' : 'justify-content: flex-end; align-items: flex-start; padding: 0 0 220px 220px;'} }
    .box { ${isCenter ? '' : `border-left: 8px solid ${card.accent}; padding: 18px 46px 20px 38px; background: linear-gradient(90deg, rgba(6,11,18,0.72), rgba(6,11,18,0.0));`} }
    .kicker { font-size: ${isCenter ? 34 : 28}px; letter-spacing: 0.34em; color: ${card.accent}; font-weight: 700;
      text-shadow: 0 4px 18px rgba(0,0,0,0.95); margin-bottom: ${isCenter ? 28 : 14}px; }
    .zh { font-size: ${isCenter ? 148 : 76}px; font-weight: 800; letter-spacing: ${isCenter ? '0.26em' : '0.14em'};
      color: #f8fafc; text-shadow: 0 8px 36px rgba(0,0,0,0.98); line-height: 1.12; }
    .en { font-size: ${isCenter ? 38 : 30}px; font-weight: 500; letter-spacing: 0.28em; color: #cbd5e1;
      text-shadow: 0 4px 20px rgba(0,0,0,0.98); margin-top: ${isCenter ? 26 : 14}px; }
  </style></head><body><div class="wrap"><div class="box">
    <div class="kicker">${card.kicker}</div>
    <div class="zh">${card.zh}</div>
    <div class="en">${card.en}</div>
  </div></div></body></html>`;
}

async function main() {
  const port = 9444;
  const userData = '/tmp/chrome_cards_4k_' + Date.now();
  const proc = spawn(CHROME, [
    '--headless=new', '--disable-gpu', '--hide-scrollbars',
    `--remote-debugging-port=${port}`, `--user-data-dir=${userData}`,
    '--window-size=3840,2160', 'about:blank'
  ], { stdio: 'ignore' });
  try {
    let wsUrl = null;
    for (let i = 0; i < 40; i++) {
      await new Promise(r => setTimeout(r, 150));
      try {
        const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
        const page = list.find(t => t.type === 'page');
        if (page?.webSocketDebuggerUrl) { wsUrl = page.webSocketDebuggerUrl; break; }
      } catch {}
    }
    if (!wsUrl) throw new Error('Chrome CDP failed');
    const ws = new WebSocket(wsUrl);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    let mid = 1;
    const pending = new Map();
    ws.onmessage = (e) => {
      const m = JSON.parse(e.data);
      if (m.id && pending.has(m.id)) {
        const { res, rej } = pending.get(m.id);
        pending.delete(m.id);
        m.error ? rej(new Error(m.error.message)) : res(m.result);
      }
    };
    const send = (method, params = {}) => new Promise((res, rej) => {
      const id = mid++;
      pending.set(id, { res, rej });
      ws.send(JSON.stringify({ id, method, params }));
    });
    await send('Emulation.setDeviceMetricsOverride', { width: 3840, height: 2160, deviceScaleFactor: 1, mobile: false });
    await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
    for (const card of CARDS) {
      const htmlPath = path.join(OUT_DIR, `_${card.file}.html`);
      fs.writeFileSync(htmlPath, buildHtml(card));
      await send('Page.navigate', { url: 'file://' + htmlPath });
      await new Promise(r => setTimeout(r, 250));
      const { data } = await send('Page.captureScreenshot', { format: 'png', omitBackground: true });
      fs.writeFileSync(path.join(OUT_DIR, card.file), Buffer.from(data, 'base64'));
      fs.unlinkSync(htmlPath);
      console.log('RENDERED 4K CARD:', card.file);
    }
    ws.close();
  } finally {
    proc.kill('SIGKILL');
    fs.rmSync(userData, { recursive: true, force: true });
  }
}

main().catch(e => { console.error(e); process.exit(1); });
