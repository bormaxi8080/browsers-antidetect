// Run separately from CI. See extension-network.md for the scope and dependencies.
const { chromium } = require('playwright');
const { execFileSync } = require('node:child_process');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const os = require('node:os');
const path = require('node:path');
const { once } = require('node:events');

const id = 'dhdgffkkebhmkfjojejmpbldmpobfkfo';
const url = 'chrome-extension://' + id + '/options.html';
const day = 86400000;

function prepare(dir) {
  execFileSync(process.env.PYTHON || 'python3', ['-c', `
import base64, io, json, sys, zipfile
from pathlib import Path
from reports.verify_extensions import check, chrome, digest, fields

data = Path(sys.argv[1]).read_bytes()
check(digest(data) == json.loads(Path('reports/tampermonkey-sampling.json').read_text())['builds']['chrome']['sha256'], 'Wrong archive')
chrome(data, sys.argv[3])
header = fields(data[12:12 + int.from_bytes(data[8:12], 'little')])
identifier, = fields(header[10000][0])[1]
key, = [key for kind in (2, 3) for proof in header.get(kind, [])
        for key in fields(proof)[1] if digest(key).startswith(identifier.hex())]
zipfile.ZipFile(io.BytesIO(data)).extractall(sys.argv[2])
manifest = Path(sys.argv[2], 'manifest.json')
manifest.write_text(json.dumps(dict(json.loads(manifest.read_text()), key=base64.b64encode(key).decode())))
`, process.argv[2], dir, id]);
}

const labels = { Anonymous_statistics: [], Novice: [] };
function loadLabels(dir) {
  for (const locale of fs.readdirSync(dir)) {
    const messages = JSON.parse(fs.readFileSync(path.join(dir, locale, 'messages.json'), 'utf8'));
    for (const name of Object.keys(labels)) {
      if (messages[name]?.message) labels[name].push(messages[name].message);
    }
  }
}

async function checkbox(page) {
  const key = await page.locator('input[type=checkbox]').evaluateAll((nodes, texts) =>
    nodes.find(n => texts.some(t => n.parentNode.innerText.includes(t)))?.id, labels.Anonymous_statistics);
  assert.ok(key);
  return page.locator('#' + key);
}

async function trial(root, proxy, sampled) {
  let baseline, phase;
  const signals = [];
  function watch(page) {
    page.on('request', request => {
      const u = new URL(request.url());
      if (u.hostname !== 'a.tampermonkey.net') return;
      const q = u.searchParams;
      if (u.pathname !== '/matomo.php' || q.get('ping') !== '1') return;
      const visitor = q.get('_id');
      if (!baseline) baseline = visitor;
      signals.push({ phase, matches: !!visitor && visitor === baseline, site: q.get('idsite') });
    });
  }
  for (const restart of [false, true]) {
    const ctx = await chromium.launchPersistentContext(path.join(root, String(sampled)), {
      channel: 'chromium', headless: true, locale: 'en-US',
      proxy: { server: 'http://127.0.0.1:' + proxy.address().port },
      args: ['--disable-extensions-except=' + root + '/addon', '--load-extension=' + root + '/addon']
    });
    try {
      const worker = ctx.serviceWorkers()[0] || await ctx.waitForEvent('serviceworker');
      assert.equal(new URL(worker.url()).host, id);
      console.log(ctx.browser().version(), { sampled, restart });
      const page = await ctx.newPage();
      watch(page);
      await page.clock.install();
      await page.goto(url);
      await page.waitForTimeout(1800);
      async function verify(enabled) {
        await page.waitForTimeout(1200);
        assert.equal(await (await checkbox(page)).isChecked(), enabled);
        const record = await page.evaluate(() => localStorage.getItem('mtm_visitor'));
        if (sampled) assert.ok(baseline && record && record.split('.')[0] === baseline);
        else assert.ok(!record);
      }
      async function tick(label, ms = day) {
        phase = label;
        await page.clock.fastForward(ms);
        await page.waitForTimeout(1000);
      }
      if (!restart) {
        const mode = await page.locator('select').evaluateAll((nodes, texts) =>
          nodes.findIndex(n => Array.from(n.options).some(o => texts.includes(o.text.trim()))), labels.Novice);
        assert.ok(mode >= 0);
        await page.locator('select').nth(mode).selectOption({ index: 2 });
        await page.waitForTimeout(1500);
        assert.ok(await (await checkbox(page)).isChecked());
        assert.ok(!await page.evaluate(() => localStorage.getItem('mtm_visitor')));
        // Set only the sampler decision. The extension creates any visitor record itself.
        await page.evaluate(w => localStorage.setItem('wsr_3_1', JSON.stringify({ ts: Date.now(), w })), sampled);
        await page.reload();
        await page.waitForTimeout(2000);
        await tick('before', day - 100000);
        assert.equal(signals.length, 0);
        await tick('first', 100000);
        await verify(true);
        await tick('second');
        await (await checkbox(page)).click();
        await verify(false);
        const other = await ctx.newPage();
        watch(other);
        await other.goto(url);
        await other.waitForTimeout(2200);
        assert.equal(await (await checkbox(other)).isChecked(), false);
        await other.close();
        await tick('still open');
        await verify(false);
        await page.reload();
        await verify(false);
        await tick('reloaded');
        await verify(false);
      } else {
        await verify(false);
        await tick('restarted');
        await verify(false);
        await (await checkbox(page)).click();
        await verify(true);
        await page.reload();
        await verify(true);
        await tick('enabled again');
        await verify(true);
      }
    } finally {
      await ctx.close();
    }
  }
  console.log(signals);
  assert.deepEqual(signals.map(s => s.phase), sampled ? ['first', 'second', 'still open', 'enabled again'] : []);
  assert.ok(signals.every(s => s.matches && s.site === '3'));
}

async function main() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'tm-consent-'));
  const proxy = http.createServer((req, res) => { res.writeHead(403); res.end(); });
  proxy.on('connect', (req, socket) => socket.end('HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n'));
  try {
    prepare(path.join(root, 'addon'));
    loadLabels(path.join(root, 'addon', '_locales'));
    proxy.listen(0, '127.0.0.1');
    await once(proxy, 'listening');
    for (const sampled of [true, false]) await trial(root, proxy, sampled);
  } finally {
    proxy.close();
    fs.rmSync(root, { recursive: true, force: true });
  }
}
main().catch(error => { console.error(error.name, error.code || 'test failed', error.stack.split('\n').find(line => line.includes('check-chrome.cjs:'))); process.exitCode = 1; });
