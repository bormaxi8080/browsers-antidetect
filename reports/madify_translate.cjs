// Run separately from CI using the exact Madify 1.2.3 portable ZIP.
// No network requests to translation services. Only synthetic fixture data.
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { chromium } = require('playwright');

const source = execFileSync(process.env.PYTHON || 'python3', ['-B', '-c', [
  'import io, sys, zipfile',
  'sys.path.insert(0, "reports")',
  'from madify_windows import check',
  'data = open(sys.argv[1], "rb").read()',
  'check("Madify-Portable.zip", data)',
  'sys.stdout.buffer.write(zipfile.ZipFile(io.BytesIO(data)).read("Madify/source/src/translate.rs"))'
].join('\n'), process.argv[2]], {encoding:'utf8'}).replaceAll('\r\n', '\n');

function between(start, end) {
  const i = source.indexOf(start);
  const j = source.indexOf(end, i + start.length);
  assert.ok(i >= 0 && j > i);
  return source.slice(i, j);
}

const bridge = between('const BRIDGE_JS: &str = r###"', '"###;')
  .slice('const BRIDGE_JS: &str = r###"'.length)
  .replace('__MADIFY_TR_CFG__', JSON.stringify({tl:'en', quick:true, dark:false, langs:[]}));

function requestBuilder(tmp) {
  const rust = [
    'use serde_json::{json, Value}; use serde::Serialize;',
    'use std::sync::atomic::{AtomicUsize, Ordering};',
    'fn code() -> &\'static str { "en" }',
    'fn windows_target() -> &\'static str { "en" }',
    'fn http(method: &str, url: &str, _: &str, data: &[u8]) -> Result<Vec<u8>,String> {',
    '  println!("{}",json!([method,url,String::from_utf8_lossy(data)]));',
    '  Err("offline".into())',
    '}',
    between('pub const TARGETS:', '/// The language of the Windows region'),
    between('#[derive(Debug, Clone, PartialEq, Serialize)]', 'pub fn init_js('),
    'fn main() { let _ = handle_req(&std::env::args().nth(1).unwrap()); }'
  ].join('\n');
  fs.mkdirSync(path.join(tmp,'src'));
  fs.writeFileSync(path.join(tmp,'src/main.rs'),rust);
  fs.writeFileSync(path.join(tmp,'Cargo.toml'),[
    '[package]', 'name="madify-request"', 'version="0.1.0"', 'edition="2021"',
    '[dependencies]', 'serde_json="=1.0.157"', 'serde={version="=1.0.230",features=["derive"]}'
  ].join('\n'));
  execFileSync('cargo',['build','--quiet','--offline'],{cwd:tmp,stdio:'inherit'});
  return msg => {
    const binary = path.join(tmp,'target/debug/madify-request' + (process.platform === 'win32' ? '.exe' : ''));
    const [method, url, body] = JSON.parse(execFileSync(binary,[JSON.stringify(msg)],{encoding:'utf8'}));
    assert.equal(method, 'POST');
    const target = new URL(url);
    assert.equal(target.origin, 'https://translate.googleapis.com');
    assert.equal(target.pathname, msg.kind === 'quick' ? '/translate_a/single' : '/translate_a/t');
    return new URLSearchParams(body).getAll('q');
  };
}

async function test(browser, build) {
  const page = await browser.newPage();
  await page.route('**/*', route => route.request().url() === 'http://fixture.invalid/' ?
    route.fulfill({contentType:'text/html',body:
      '<title>FixtureTitle</title><p id="pick">SelectedWord</p><p>VisibleText</p>' +
      '<div hidden>HiddenText</div><div style="display:none">DisplayNone</div>' +
      '<div style="position:absolute;top:3000px">BelowFold</div>' +
      '<input value="FieldText"><textarea>TextArea</textarea><div contenteditable>Editable</div>' +
      '<code>CodeText</code><div translate="no">Excluded</div><div class="notranslate">NoTranslate</div>'
    }) : route.abort());
  await page.goto('http://fixture.invalid/');
  await page.evaluate(() => {
    window.messages = [];
    window.chrome.webview = {
      addEventListener(type,fn) { window.issue = data => fn({data:{__madify_tr:true,...data}}); },
      postMessage(m) {
        if (m.kind === 'state') return;
        messages.push(m);
        if (m.kind === 'batch') queueMicrotask(() => issue({...m,items:m.texts}));
      }
    };
  });
  await page.addScriptTag({content:bridge});
  const point = await page.evaluate(() => {
    const sel = getSelection();
    sel.selectAllChildren(document.querySelector('#pick'));
    document.dispatchEvent(new MouseEvent('mouseup',{bubbles:true}));
    const rect = sel.getRangeAt(0).getBoundingClientRect();
    return [rect.right+18,rect.bottom+20];
  });
  await page.waitForFunction(() => !!document.getElementById('__madify_tr_host__'));
  const messages = () => page.evaluate(() => window.messages);
  assert.deepEqual(await messages(),[]);
  await page.mouse.click(...point);
  await page.waitForFunction(() => messages.length === 1);
  assert.deepEqual(build((await messages())[0]),['SelectedWord']);
  await page.evaluate(() => issue({cmd:'translate',tl:'en'}));
  await page.waitForFunction(() => messages.length === 2);
  assert.deepEqual(build((await messages())[1]).sort(),
    ['FixtureTitle','SelectedWord','VisibleText','HiddenText','DisplayNone','BelowFold'].sort());
  await page.evaluate(() => document.body.insertAdjacentHTML('beforeend','<p>AddedLater</p>'));
  await page.waitForFunction(() => messages.length === 3);
  assert.deepEqual(build((await messages())[2]),['AddedLater']);
  await page.evaluate(() => {
    issue({cmd:'restore'});
    document.body.insertAdjacentHTML('beforeend','<p>AfterRestore</p>');
  });
  await page.waitForTimeout(1000);
  assert.equal((await messages()).length,3);
  console.log('PASS: selection, quick click, page inclusion and exclusions, mutation and restore');
}

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(),'madify-translate-'));
  try {
    const build = requestBuilder(tmp);
    const browser = await chromium.launch({channel:'chromium'});
    try { await test(browser,build); } finally { await browser.close(); }
  } finally { fs.rmSync(tmp,{recursive:true,force:true}); }
})().catch(err => { console.error(err); process.exitCode = 1; });
