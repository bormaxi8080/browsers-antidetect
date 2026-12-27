"""Disposable Madify profile tests. No access to existing browser data."""
import ctypes
import json
import os
from pathlib import Path
import secrets
import subprocess
import tempfile
import time

FIELDS = ("url", "title", "cookie", "local", "session", "indexed", "cache", "resource")
PAGE = b"""<!doctype html><title>PageTitle</title><p>Local fixture</p><script>
(async()=>{
 const write=location.pathname.startsWith('/seed/');
 const tag=MARKERS;
 const get = request=>new Promise((resolve,reject)=>{
   request.onsuccess=()=>resolve(request.result);
   request.onerror=()=>reject(request.error);
 });
 const open=indexedDB.open("residue",1);
 open.onupgradeneeded=()=>open.result.createObjectStore("data");
 const db=await get(open);
 const cache=await caches.open('residue');
 if(write){
   document.cookie='fixture='+tag.cookie+'; Max-Age=3600; Path=/; SameSite=Strict';
   localStorage.setItem('test',tag.local);
   sessionStorage.setItem('test',tag.session);
   await get(db.transaction('data','readwrite').objectStore('data').put(tag.indexed,'item'));
   await cache.put('/saved',new Response(tag.cache));
   await (await fetch('/resource')).text();
 }
 const read=await get(db.transaction('data').objectStore('data').get('item'));
 db.close();
 const saved=await cache.match('/saved');
 const values=[document.cookie.split('fixture=')[1],localStorage.getItem('test'),
   sessionStorage.getItem('test'),read,saved?await saved.text():''];
 const keys=['cookie','local','session','indexed','cache'];
 const bits=values.map((v,i)=>Number(write?v===tag[keys[i]]:!!v)).join('');
 await fetch('/bits/'+bits);
 if(location.pathname==='/watch'){
   setTimeout(async()=>{
     const again=await get(indexedDB.open("residue",1));
     const item=await get(again.transaction('data').objectStore('data').get('item'));
     const entry=await cache.match('/saved');
     await fetch('/later/'+[!!document.cookie,!!localStorage.getItem('test'),
        !!sessionStorage.getItem('test'),!!item,!!entry].map(Number).join(''));
     again.close();
   },41000);
 }
 setInterval(()=>fetch(write?'/writer':'/reader'),4000);
})().catch(()=>fetch('/failed'));
</script>"""


def serve(handler):
    """Serve seed material only to the writer. Check pages contain no marker values."""
    path = handler.path
    tags = handler.server.tags
    kind = "text/html"
    if path == "/seed/" + tags["url"]:
        handler.server.counts["/seed-request"] += 1
        values = {k: tags[k] for k in FIELDS[2:7]}
        body = PAGE.replace(b"PageTitle", tags["title"].encode()).replace(b"MARKERS", json.dumps(values).encode())
    elif path in ("/check-data", "/watch"):
        body = PAGE.replace(b"MARKERS", b"{}")
    elif path == "/resource":
        body = tags["resource"].encode()
        kind = "text/plain"
    elif path.startswith(("/bits/", "/later/")) or path in ("/writer", "/reader", "/failed"):
        handler.server.counts[path] += 1
        handler.send_response(204)
        handler.end_headers()
        return
    else:
        handler.send_error(404)
        return
    handler.send_response(200)
    handler.send_header("Content-Type", kind)
    handler.send_header("Cache-Control", "public, max-age=3600" if path == "/resource" else "no-store")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def scan(folder, tags):
    needles = {k: (v.encode(), v.encode("utf-16le")) for k, v in tags.items()}
    result = {"files": 0, "unreadable": 0, "bytes": 0, "matches": {}}
    for file in folder.rglob("*"):
        if not file.is_file() or file.is_symlink():
            continue
        try:
            found = set()
            with file.open("rb") as handle:
                tail = b""
                while chunk := handle.read(1024 * 1024):
                    result["bytes"] += len(chunk)
                    block = tail + chunk
                    for key, forms in needles.items():
                        if any(v in block for v in forms):
                            found.add(key)
                    tail = block[-128:]
            result["files"] += 1
            if found:
                name = file.relative_to(folder).as_posix()
                for tag in tags.values():
                    name = name.replace(tag, "<marker>")
                result["matches"][name] = sorted(found)
        except OSError:
            result["unreadable"] += 1
    return result


def trial(root, exe, sink, endpoint, mode, app_window, key, navigate):
    if mode == "restore":
        for source in ("normal", "private", "ember"):
            trial(root, exe, sink, endpoint, "restore-" + source, app_window, key, navigate)
        return
    restore = mode.startswith("restore-")
    mode = mode.removeprefix("restore-")
    if restore:
        cases = ("restore",)
    elif mode == "overlap":
        cases = ("overlap",)
    else:
        cases = ("close", "host", "tree")
    for case in cases:
        with tempfile.TemporaryDirectory(dir=root, ignore_cleanup_errors=True) as tmp:
            folder = Path(tmp)
            sink.tags = {name: secrets.token_hex(12) for name in FIELDS}
            base = "http://" + endpoint
            (folder / "bookmark.json").write_text("[]")
            (folder / "pengaturan.json").write_text(json.dumps({
                "welcomed": True, "restore": restore, "updates": False,
                "burn_min": 1, "keys": [["ember", 120], ["new-tab", 119]]}))
            env = {k: v for k, v in os.environ.items() if k.upper() in {
                "SYSTEMROOT", "WINDIR", "USERPROFILE", "LOCALAPPDATA", "APPDATA",
                "PROGRAMFILES", "PROGRAMFILES(X86)", "TEMP", "TMP", "PATH"}}
            env["MADIFY_DATA"] = tmp
            env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--proxy-server=http://" + endpoint
            ember = mode in ("ember", "overlap")
            for stage in ("seed", "check"):
                sink.counts.clear()
                url = base + ("/seed/" + sink.tags["url"] if stage == "seed" else "/check-data")
                automatic = restore and stage == "check"
                args = [str(exe)] + (["--private"] if mode == "private" and not automatic else [])
                process = subprocess.Popen(args if ember or automatic else args + [url], env=env, cwd=tmp)
                sink.browser = process.pid
                try:
                    hwnd = app_window(process)
                    start = time.monotonic()

                    def record(label, **extra):
                        print("Residue", json.dumps(dict(mode=mode, case=case, stage=stage, step=label,
                              seconds=round(time.monotonic()-start, 1), **extra)), flush=True)

                    def read(label):
                        events = {k: v for k, v in sink.counts.copy().items() if k.startswith("/")}
                        record(label, events=events)
                        if "/failed" in events or process.poll() is not None:
                            raise RuntimeError("Fixture or browser failed")
                        sink.counts.clear()
                        return events

                    if ember and not automatic:
                        time.sleep(3)
                        key(hwnd, 120)
                        navigate(hwnd, url)
                    time.sleep(18 if stage == "seed" else 12)
                    seen = read("loaded")
                    if stage == "seed" and "/bits/11111" not in seen:
                        raise RuntimeError("Missing seed")
                    if not automatic and not any(k.startswith("/bits/") for k in seen):
                        raise RuntimeError("Missing readback")
                    if stage == "seed" and case == "overlap":
                        # Compare an ordinary tab, then a second Ember tab using the same origin.
                        key(hwnd, 119)
                        navigate(hwnd, base + "/check-data")
                        time.sleep(8)
                        read("normal-tab")
                        key(hwnd, 120)
                        navigate(hwnd, base + "/watch")
                        time.sleep(10)
                        read("both-ember")
                        time.sleep(36)
                        read("second-only")
                        time.sleep(30)
                        read("timers-elapsed")
                        key(hwnd, 120)
                        navigate(hwnd, base + "/check-data")
                        time.sleep(10)
                        read("new-ember")
                    if stage == "seed" and case == "close" and ember:
                        time.sleep(56)
                        read("expired")
                        time.sleep(10)
                        read("after-expiry")
                    if stage == "seed" and case in ("tree", "restore"):
                        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                       stdout=subprocess.DEVNULL, check=True)
                    elif stage == "seed" and case == "host":
                        process.kill()
                    else:
                        ctypes.windll.user32.PostMessageW(hwnd, 0x10, 0, 0)
                    status = process.wait(timeout=20)
                    time.sleep(7)
                    record("disk", exit=status, **scan(folder, sink.tags))
                    if stage == "check" and status != 0:
                        raise RuntimeError("Restart did not close normally")
                finally:
                    if process.poll() is None:
                        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], check=False)
