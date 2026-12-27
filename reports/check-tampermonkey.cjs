// Offline replay for the reviewed Firefox 5.5.1 package only.
// Run from the repository root with the original signed XPI as argument.
const assert = require('node:assert/strict');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');
const { createHash } = require('node:crypto');
const { readFileSync } = require('node:fs');
const { execFileSync } = require('node:child_process');

const archive = readFileSync(process.argv[2]);
const expected = require('./tampermonkey-sampling.json').builds.firefox;
const digest = bytes => createHash('sha256').update(bytes).digest('hex');
assert.equal(digest(archive), expected.sha256);
const file = execFileSync('python3', ['-c',
  'import io,sys,zipfile; sys.stdout.buffer.write(zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())).read("background.js"))'
], { input: archive, maxBuffer: 4 * 1024 * 1024 });
assert.equal(digest(file), expected.files['background.js']);
const source = file.toString();
const start = source.indexOf('$n=e=>Object.entries(e)');
const end = source.indexOf(',Tr=async', start);
assert.ok(start > 0 && end > start);
const day = 86_400_000;

function replay(t, sampled) {
  t.mock.timers.enable({ apis: ['setInterval', 'Date'], now: 1700000000000 });
  const storage = new Map();
  storage.set('wsr_6_50', JSON.stringify({ ts: Date.now(), w: sampled }));
  const events = [];
  // Isolate the tracker. Substitute an in-memory image sink for the browser DOM.
  const context = {
    Date, ae: setInterval, ee: clearInterval, se: encodeURIComponent,
    Se: { getItem: key => storage.get(key), setItem: (key, v) => storage.set(key, v) },
    k: () => ({ resolve() {} }), ie: { href: 'about:blank' }, ke: null,
    _e: {
      title: 'offline', createElement: () => ({}),
      body: { appendChild(image) {
        const url = new URL(image.src);
        assert.equal(url.origin + url.pathname, 'https://a.tampermonkey.net/matomo.php');
        assert.equal(url.searchParams.get('idsite'), '6');
        events.push(url.searchParams.get('ping') === '1' ? 'ping' : 'other');
      } }
    }
  };
  const consent = runInNewContext('const ' + source.slice(start, end) +
    '; yr=br.fire(); Ar=false; Gr', context, { timeout: 1000 });
  return { consent, events, storage, advance: ms => t.mock.timers.tick(ms) };
}

test('sampled, continuous background, no pending pageview', t => {
  const { consent, events, advance } = replay(t, true);
  advance(day);
  assert.deepEqual(events, []);
  consent(true);
  advance(day - 1);
  assert.deepEqual(events, []);
  advance(1);
  assert.deepEqual(events, ['ping']);
  advance(day);
  assert.deepEqual(events, ['ping', 'ping']);
});

test('withdrawal cancels the pending tick and a new grant starts a full interval', t => {
  const { consent, events, advance, storage } = replay(t, true);
  consent(true);
  advance(day);
  const before = storage.get('mtm_visitor');
  assert.ok(before);
  advance(day - 1);
  consent(false);
  advance(day + 1);
  assert.deepEqual(events, ['ping']);
  assert.equal(storage.get('mtm_visitor'), before);
  consent(true);
  advance(day - 1);
  assert.deepEqual(events, ['ping']);
  advance(1);
  assert.deepEqual(events, ['ping', 'ping']);
});

test('no default sample, no ping or visitor creation', t => {
  const { consent, events, advance, storage } = replay(t, false);
  consent(true);
  advance(day);
  advance(day);
  assert.deepEqual(events, []);
  assert.equal(storage.has('mtm_visitor'), false);
});
