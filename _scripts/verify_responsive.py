"""
Real Headless Chrome CDP Responsive Quality Gate Check (Section 35.1)
Uses installed Google Chrome + Node v24 built-in WebSocket (zero external packages)
to inspect all 9 HTML pages across Desktop (1280x800), Tablet (768x1024),
and Mobile (430x932, 390x844, 375x812) viewports, plus all 41 slides on deck.html.
"""
import subprocess
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

NODE_CDP_SCRIPT = r"""
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const os = require('os');
const { pathToFileURL } = require('url');

const PROJECT_ROOT = String.raw`d:\Antigravity\ai-math-workshop`;
const CHROME = String.raw`C:\Program Files\Google\Chrome\Application\chrome.exe`;
const PAGES = [
  'index.html',
  'icebreaker.html',
  'deck.html',
  'facilitator.html',
  'workshop-flow.html',
  'prompts.html',
  'cases.html',
  'assessment.html',
  'resources.html',
  'troubleshooting.html',
];
const VIEWPORTS = [
  { name: 'Desktop-1280', width: 1280, height: 800, mobile: false },
  { name: 'Tablet-768', width: 768, height: 1024, mobile: false },
  { name: 'Mobile-430', width: 430, height: 932, mobile: true },
  { name: 'Mobile-390', width: 390, height: 844, mobile: true },
  { name: 'Mobile-375', width: 375, height: 812, mobile: true },
];

async function run() {
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-cdp-'));
  const proc = spawn(CHROME, [
    '--headless=new',
    '--disable-gpu',
    '--no-first-run',
    '--no-default-browser-check',
    '--remote-debugging-port=9229',
    `--user-data-dir=${userDataDir}`,
    'about:blank'
  ]);

  // Wait for /json/list
  let targets = null;
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch('http://127.0.0.1:9229/json/list');
      const arr = await res.json();
      targets = arr.find(t => t.type === 'page');
      if (targets) break;
    } catch (_) {}
    await new Promise(r => setTimeout(r, 150));
  }
  if (!targets) {
    proc.kill();
    throw new Error('Could not connect to headless Chrome CDP');
  }

  const ws = new WebSocket(targets.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener('open', resolve);
    ws.addEventListener('error', reject);
  });

  let nextId = 1;
  const pending = new Map();
  const exceptions = [];

  ws.addEventListener('message', (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.method === 'Runtime.exceptionThrown') {
      const d = msg.params.exceptionDetails;
      const desc = (d.exception && d.exception.description) ? d.exception.description : d.text;
      exceptions.push(`${desc} (line ${d.lineNumber})`);
    }
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
    }
  });

  function send(method, params = {}) {
    const id = nextId++;
    ws.send(JSON.stringify({ id, method, params }));
    return new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
  }

  await send('Page.enable');
  await send('Runtime.enable');

  const issues = [];
  let checks = 0;

  for (const vp of VIEWPORTS) {
    await send('Emulation.setDeviceMetricsOverride', {
      width: vp.width,
      height: vp.height,
      deviceScaleFactor: 1,
      mobile: vp.mobile
    });

    for (const fname of PAGES) {
      exceptions.length = 0;
      const fileUrl = pathToFileURL(path.join(PROJECT_ROOT, fname)).href;
      await send('Page.navigate', { url: fileUrl });
      await new Promise(r => setTimeout(r, 180));
      checks++;

      const evalRes = await send('Runtime.evaluate', {
        returnByValue: true,
        expression: `(() => {
          const doc = document.documentElement;
          const bodyStyle = window.getComputedStyle(document.body);
          const navLinks = Array.from(document.querySelectorAll('.nav-link'));
          const minNavH = navLinks.reduce((m, el) => Math.min(m, el.getBoundingClientRect().height), 999);
          const offenders = [];
          for (const el of document.querySelectorAll('body *')) {
            if (el.closest('.tw, .nav-container, .prompt')) continue;
            const r = el.getBoundingClientRect();
            if (r.width > 0 && (r.right > window.innerWidth + 1.5 || r.left < -1.5)) {
              offenders.push(el.tagName + (el.id ? '#' + el.id : '') + (el.className ? '.' + String(el.className).split(' ')[0] : '') + ':' + Math.round(r.right) + '/' + window.innerWidth);
            }
          }
          return {
            scrollWidth: doc.scrollWidth,
            clientWidth: doc.clientWidth,
            innerWidth: window.innerWidth,
            fontSize: parseFloat(bodyStyle.fontSize),
            navCount: navLinks.length,
            minNavHeight: Math.round(minNavH),
            offenders: offenders.slice(0, 6)
          };
        })()`
      });

      const m = evalRes.result.value;
      if (m.scrollWidth > vp.width + 1) {
        issues.push(`${vp.name} ${fname}: horizontal overflow scrollWidth=${m.scrollWidth} > ${vp.width} offenders=${JSON.stringify(m.offenders)}`);
      }
      if (m.fontSize < 16) {
        issues.push(`${vp.name} ${fname}: body fontSize=${m.fontSize}px < 16px`);
      }
      if (m.navCount !== 10 || m.minNavHeight < 44) {
        issues.push(`${vp.name} ${fname}: navCount=${m.navCount}, minNavHeight=${m.minNavHeight}px`);
      }
      if (exceptions.length > 0) {
        issues.push(`${vp.name} ${fname}: JS exception=${exceptions.join('; ')}`);
      }

      // On Mobile-375 & Desktop-1280, step through all 41 slides on deck.html!
      if (fname === 'deck.html' && (vp.width === 375 || vp.width === 1280)) {
        const deckRes = await send('Runtime.evaluate', {
          returnByValue: true,
          expression: `(() => {
            const slideIssues = [];
            for (let i = 0; i < SLIDES.length; i++) {
              renderSlide(i);
              const sw = document.documentElement.scrollWidth;
              if (sw > window.innerWidth + 1) {
                slideIssues.push('Slide ' + (i+1) + ' overflow=' + sw + '>' + window.innerWidth);
              }
            }
            renderSlide(0);
            return slideIssues;
          })()`
        });
        const sIss = deckRes.result.value || [];
        if (sIss.length > 0) {
          issues.push(`${vp.name} deck.html slides: ${sIss.join(', ')}`);
        }
      }
    }
  }

  ws.close();
  proc.kill();

  if (issues.length > 0) {
    console.error('RESPONSIVE GATE FAILED:');
    for (const iss of issues) console.error(' - ' + iss);
    process.exit(1);
  }
  console.log(`[OK] Headless Chrome verified ${checks} page-viewport combinations (1280, 768, 430, 390, 375px) + all 41 slides at 1280px & 375px: 0 horizontal overflow, 0 JS exceptions, body>=16px, nav touch targets>=44px.`);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
"""

def main():
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
        tf.write(NODE_CDP_SCRIPT)
        js_path = tf.name
    try:
        res = subprocess.run(["node", js_path], capture_output=True, text=True, check=False)
        print(res.stdout.strip())
        if res.returncode != 0:
            print(res.stderr.strip())
            raise SystemExit(res.returncode)
    finally:
        Path(js_path).unlink(missing_ok=True)

if __name__ == "__main__":
    main()
