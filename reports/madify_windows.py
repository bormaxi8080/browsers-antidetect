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
        if self.path in {"/favicon.ico", "/"}:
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
        key = r"Software\Microsoft\Windows\CurrentVersion\Internet Settings"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key, 0, winreg.KEY_ALL_ACCESS) as settings:
            saved = {}
            try:
                for name, value, typ in [("ProxyServer", endpoint, winreg.REG_SZ),
                                         ("ProxyEnable", 1, winreg.REG_DWORD)]:
                    try:
                        saved[name] = winreg.QueryValueEx(settings, name)
                    except FileNotFoundError:
                        saved[name] = None
                    winreg.SetValueEx(settings, name, 0, typ, value)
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
    {"download": download, "observe": observe}[sys.argv[1]](Path(os.environ["RUNNER_TEMP"]))
