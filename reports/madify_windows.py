"""Pinned Madify 1.2.3 observation on a disposable Windows hosted runner only."""
import collections
import hashlib
import http.server
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import zipfile

BASE = "https://github.com/madriztra/Madify/releases/download/v1.2.3/"
HASHES = {
    "Madify-Setup.exe": "280b14387c9566b81b6a938b583ca5c6b5afd462b01bb5bece475a720e9e710f",
    "Madify-Portable.zip": "d22552e14e2802d9577ce20091eab0fa5fed7a0d9152602d177fe258f54081b0",
    "Madify.exe": "df89cf895165c1a5ff26e9e4e966e3086a39cb1e41f9ce67df6f726848642a77",
}


def check(name, blob):
    if hashlib.sha256(blob).hexdigest() != HASHES[name]:
        raise ValueError("Unexpected release file " + name)


def download(root):
    for name in ("Madify-Setup.exe", "Madify-Portable.zip"):
        with urllib.request.urlopen(BASE + name, timeout=60) as response:
            data = response.read()
        check(name, data)
        (root / name).write_bytes(data)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        exe = archive.read("Madify/Madify.exe")
    check("Madify.exe", exe)
    (root / "Madify.exe").write_bytes(exe)
    subprocess.run(["pwsh", "-NoProfile", "-Command",
                    "Get-AuthenticodeSignature -FilePath Madify-Setup.exe,Madify.exe | "
                    "Select-Object Path,Status,SignatureType | Format-List"], cwd=root, check=True)


class Sink(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def owner(self):
        import psutil
        # Map only the client side of this loopback connection. No command lines or packet data.
        for row in psutil.net_connections(kind="tcp4"):
            if row.laddr == self.client_address and row.raddr == self.server.server_address and row.pid:
                try:
                    proc = psutil.Process(row.pid)
                    name = proc.name().lower()
                    if proc.pid == self.server.browser:
                        return "Madify"
                    if name == "msedgewebview2.exe" and self.server.browser in [p.pid for p in proc.parents()]:
                        return "WebView2"
                    return "unrelated"
                except psutil.Error:
                    break
        return "unknown"

    def do_CONNECT(self):
        host = self.path.split(":")[0].lower()
        group = host if host in {"api.github.com", "madify-login.madriztra.workers.dev",
                                 "translate.googleapis.com", "www.googleapis.com",
                                 "accounts.google.com", "oauth2.googleapis.com"} else "other"
        owner = self.owner()
        if owner in {"Madify", "WebView2"} and host.endswith((
            ".microsoft.com", ".msedge.net", ".windows.com", ".bing.com", ".googleapis.com",
            ".microsoftonline.com", ".windows.net", ".google.com", ".github.com", ".live.com", ".youtube.com"
        )):
            group = host
        self.server.counts[owner + "/" + group] += 1
        self.send_error(403)

    def do_GET(self):
        if hasattr(self.server, "tags"):
            from madify_residue import serve
            return serve(self)
        if self.path in {"/MadiLab763", "/check", "/watch", "/dynamic"}:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(FIXTURE)
        elif self.path in {"/selected", "/pulse", "/added", "/watch-pulse"} or self.path.startswith("/state/"):
            self.server.counts[self.path] += 1
            self.send_response(204)
            self.end_headers()
        elif self.path in {"/favicon.ico", "/"}:
            self.server.counts[self.owner() + self.path] += 1
            self.send_error(404)
        elif "/never-opened" in self.path or "synthetic-marker" in self.path:
            self.server.counts[self.owner() + "/bookmark-path-or-query"] += 1
            self.send_error(404)
        elif self.path == "/fixture":
            self.server.counts[self.owner() + "/fixture"] += 1
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<title>Local audit</title><p>Synthetic page</p>")
        else:
            self.send_error(403)



# Fixed local fixture. Return only booleans about test-owned markers.
FIXTURE = b"""<!doctype html><meta charset=utf-8><title>Local example</title>
<p id=message>Bonjour, ceci est un texte de demonstration.</p>
<script>
const first = location.pathname.endsWith("MadiLab763");
if(first){
 document.cookie="lab=Cookie763; Max-Age=3600; Path=/; SameSite=Strict";
 localStorage.setItem("lab","Local763");sessionStorage.setItem("lab","Session763");
}
const flags=()=>[document.cookie.includes("lab=Cookie763"),
                 localStorage.getItem("lab")==="Local763",
                 sessionStorage.getItem("lab")==="Session763"].map(Number).join("");
fetch("/state/"+(first?"seed":"check")+"/"+flags());
// Check durable browser APIs separately from cookie and DOM storage.
async function cacheFlag(){
 const cache=await caches.open("fixture");
 if(first)await cache.put("/mark",new Response("Synthetic"));
 const item=await cache.match("/mark");
 return Number(!!item && await item.text()==="Synthetic");
}
function idbFlag(){
 return new Promise((resolve,reject)=>{
  const request=indexedDB.open("fixture",1);
  request.onupgradeneeded=()=>request.result.createObjectStore("store");
  request.onerror=reject;
  request.onsuccess=()=>{
   const db=request.result;
   const tx=db.transaction("store",first?"readwrite":"readonly");
   const store=tx.objectStore("store");
   if(first)store.put("Synthetic","mark");
   const read=store.get("mark");
   tx.oncomplete=()=>{db.close();resolve(Number(read.result==="Synthetic"));};
   tx.onabort=reject;
  };
 });
}
Promise.all([idbFlag().catch(()=>"X"),cacheFlag().catch(()=>"X")])
 .then(result=>fetch("/state/durable/"+result.join("")));
const watching = location.pathname==="/watch";
setInterval(()=>fetch(watching?"/watch-pulse":"/pulse"),5000);
if (watching) setTimeout(()=>fetch("/state/later/"+flags()),40000);
if (location.pathname==="/dynamic") {
 for(const delay of [28000,56000]) setTimeout(()=>{
  const p=document.createElement("p");
  p.textContent="Autre paragraphe de demonstration "+delay;
  document.body.appendChild(p);fetch("/added");
 },delay);
}
setTimeout(()=>{const s=getSelection();s.selectAllChildren(document.getElementById("message"));
 document.dispatchEvent(new MouseEvent("mouseup",{bubbles:true}));fetch("/selected")},4000);
</script>"""


def app_window(process):
    import ctypes as c
    user = c.windll.user32
    for _ in range(100):
        hwnd = user.FindWindowW("MadifyJendela", None)
        pid = c.c_ulong()
        user.GetWindowThreadProcessId(hwnd, c.byref(pid))
        if hwnd and pid.value == process.pid:
            return hwnd
        time.sleep(.1)
    raise RuntimeError("No Madify window")


def key(hwnd, code):
    import ctypes as c
    if not c.windll.user32.PostMessageW(hwnd, 0x100, code, 1):
        raise RuntimeError("Shortcut failed")
    time.sleep(.5)


def navigate(hwnd, url):
    import ctypes as c
    user = c.windll.user32
    key(hwnd, 0x75)  # F6, focus location
    edit = user.GetDlgItem(hwnd, 1)
    if not edit or not user.SendMessageW(edit, 12, 0, c.c_wchar_p(url)):
        raise RuntimeError("Could not set the fixture URL")
    time.sleep(.5)
    key(edit, 13)


def inspect_profile(folder):
    # Only inspect the disposable app's own JSON and synthetic markers.
    files = [p for p in folder.iterdir() if p.name in {"riwayat.json", "sesi.json"}]
    print("App records", {p.name: b"MadiLab763" in p.read_bytes() for p in files}, flush=True)


def duration_trial(root, exe, sink, endpoint, mode):
    import ctypes as c
    base = "http://" + endpoint
    storage = mode.startswith("storage-")
    mode = mode.removeprefix("storage-")
    ember = mode in ("ember", "overlap")
    with tempfile.TemporaryDirectory(dir=root, ignore_cleanup_errors=True) as tmp:
        folder = Path(tmp)
        (folder / "bookmark.json").write_text("[]")
        (folder / "pengaturan.json").write_text(json.dumps({
            "welcomed": True, "restore": False, "tr_quick": True, "tr_lang": "en", "burn_min": 1,
            "keys": [["translate", 119], ["ember", 120]]}))
        env = {k: v for k, v in os.environ.items() if k.upper() in {
            "SYSTEMROOT", "WINDIR", "USERPROFILE", "LOCALAPPDATA", "APPDATA",
            "PROGRAMFILES", "PROGRAMFILES(X86)", "TEMP", "TMP", "PATH"}}
        env["MADIFY_DATA"] = tmp
        env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--proxy-server=http://" + endpoint
        for stage in ("seed", "check"):
            sink.counts.clear()
            url = base + ("/MadiLab763" if stage == "seed" else "/check")
            if mode == "mutations" and stage == "seed":
                url = base + "/dynamic"
            args = [str(exe)] + (["--private"] if mode == "private" else [])
            process = subprocess.Popen(args if ember else args + [url], env=env, cwd=tmp)
            sink.browser = process.pid
            try:
                hwnd = app_window(process)
                start = time.monotonic()

                def snapshot(phase):
                    print("Sample", mode, stage, phase, round(time.monotonic() - start, 1),
                          dict(sink.counts), flush=True)
                    sink.counts.clear()
                    if process.poll() is not None:
                        raise RuntimeError("Early exit")

                if ember:
                    time.sleep(3)
                    key(hwnd, 120)
                    navigate(hwnd, url)
                if stage == "check":
                    time.sleep(12)
                    snapshot("reopened")
                elif storage and not ember:
                    time.sleep(20)
                    snapshot("storage")
                elif mode == "overlap":
                    time.sleep(32)
                    snapshot("seed-only")
                    key(hwnd, 120)
                    navigate(hwnd, base + "/watch")
                    time.sleep(12)
                    snapshot("both")
                    time.sleep(24)
                    snapshot("first-timer-elapsed")
                    time.sleep(13)
                    snapshot("second-only")
                    time.sleep(28)
                    snapshot("both-timers-elapsed")
                    key(hwnd, 120)
                    navigate(hwnd, base + "/check")
                    time.sleep(9)
                    snapshot("third-ember")
                elif mode == "mutations":
                    time.sleep(14)
                    snapshot("selection-only")
                    key(hwnd, 119)
                    time.sleep(10)
                    snapshot("translate")
                    time.sleep(17)
                    snapshot("first-addition")
                    key(hwnd, 119)
                    time.sleep(10)
                    snapshot("toggle")
                    time.sleep(18)
                    snapshot("second-addition")
                elif ember:
                    time.sleep(16)
                    snapshot("loaded")
                    time.sleep(65)
                    snapshot("expiry")
                    time.sleep(15)
                    snapshot("after-expiry")
                    key(hwnd, 120)
                    navigate(hwnd, base + "/check")
                    time.sleep(10)
                    snapshot("second-ember")
                else:
                    for delay in (30, 90, 180, 180):
                        time.sleep(delay)
                        snapshot("before-translation")
                    key(hwnd, 119)
                    time.sleep(30)
                    snapshot("translation")
                    time.sleep(90)
                    snapshot("late")
                c.windll.user32.PostMessageW(hwnd, 0x10, 0, 0)  # WM_CLOSE
                print("Close", mode, stage, process.wait(timeout=20), flush=True)
                time.sleep(5)
                inspect_profile(folder)
            finally:
                if process.poll() is None:
                    subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], check=False)

def observe(root):
    import winreg
    exe = root / "Madify.exe"
    check(exe.name, exe.read_bytes())
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Sink) as sink:
        sink.browser = None
        sink.counts = collections.Counter()
        threading.Thread(target=sink.serve_forever, daemon=True).start()
        endpoint = "127.0.0.1:" + str(sink.server_port)
        # WinHTTP uses the disposable user's proxy preferences. Do not alter the machine proxy.
        proxy_key = r"Software\Microsoft\Windows\CurrentVersion\Internet Settings"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, proxy_key, 0, winreg.KEY_ALL_ACCESS) as settings:
            saved = {}
            try:
                for name, value, typ in [("ProxyServer", endpoint, winreg.REG_SZ),
                                         ("ProxyEnable", 1, winreg.REG_DWORD)]:
                    try:
                        saved[name] = winreg.QueryValueEx(settings, name)
                    except FileNotFoundError:
                        saved[name] = None
                    winreg.SetValueEx(settings, name, 0, typ, value)
                if sys.argv[1].startswith("disk-"):
                    from madify_residue import trial
                    return trial(root, exe, sink, endpoint, sys.argv[1][5:], app_window, key, navigate)
                if sys.argv[1] != "observe":
                    return duration_trial(root, exe, sink, endpoint, sys.argv[1])
                for mode in ("baseline", "fresh", "updates-off", "private", "page", "private-page",
                             "empty", "bookmark", "private-bookmark"):
                    sink.browser = None
                    sink.counts.clear()
                    with tempfile.TemporaryDirectory(dir=root, ignore_cleanup_errors=True) as folder:
                        process = None
                        if mode != "baseline":
                            env = {k: v for k, v in os.environ.items()
                                   if k.upper() in {"SYSTEMROOT", "WINDIR", "USERPROFILE", "LOCALAPPDATA",
                                                    "APPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)", "TEMP", "TMP", "PATH"}}
                            env["MADIFY_DATA"] = folder
                            env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--proxy-server=http://" + endpoint
                            if mode != "fresh":
                                (Path(folder) / "pengaturan.json").write_text(json.dumps(
                                    {"welcomed": True, "updates": mode not in {
                                        "updates-off", "empty", "bookmark", "private-bookmark"}}))
                            if mode == "empty" or mode.endswith("bookmark"):
                                marks = [] if mode == "empty" else [{
                                    "url": "http://" + endpoint + "/never-opened?q=synthetic-marker",
                                    "title": "Synthetic bookmark"}]
                                (Path(folder) / "bookmark.json").write_text(json.dumps(marks))
                            args = [str(exe)]
                            if mode.startswith("private"):
                                args.append("--private")
                            if mode.endswith("page"):
                                args.append("http://" + endpoint + "/fixture")
                            process = subprocess.Popen(args, env=env, cwd=folder)
                            sink.browser = process.pid
                        try:
                            time.sleep(12)
                            print("Observation", mode, "alive", process is not None and process.poll() is None,
                                  dict(sink.counts), flush=True)
                        finally:
                            if process and process.poll() is None:
                                subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                               stdout=subprocess.DEVNULL, check=False)
            finally:
                for name, old in saved.items():
                    if old is None:
                        winreg.DeleteValue(settings, name)
                    else:
                        winreg.SetValueEx(settings, name, 0, old[1], old[0])
                sink.shutdown()


if __name__ == "__main__":
    if sys.platform != "win32" or os.getenv("RUNNER_ENVIRONMENT") != "github-hosted":
        sys.exit("Requires a disposable GitHub-hosted Windows runner")
    # No credentials or user profiles are needed for these tests.
    if sys.argv[1] == "download":
        download(Path(os.environ["RUNNER_TEMP"]))
    elif sys.argv[1] in {"observe", "normal", "private", "ember", "overlap", "mutations",
                         "storage-normal", "storage-private", "storage-ember",
                         "disk-normal", "disk-private", "disk-ember", "disk-overlap", "disk-restore"}:
        observe(Path(os.environ["RUNNER_TEMP"]))
    else:
        sys.exit("Unknown test scenario")
