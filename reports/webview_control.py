"""Standalone WinForms host for the same synthetic page and rejecting proxy as Madify."""
import collections
import http.server
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time

from madify_windows import Sink

PROJECT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net8.0-windows</TargetFramework>
    <UseWindowsForms>true</UseWindowsForms>
    <OutputType>Exe</OutputType>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.Web.WebView2" Version="1.0.3537.50"/>
  </ItemGroup>
</Project>"""

APP = """
using System;
using System.Windows.Forms;
using Microsoft.Web.WebView2.WinForms;

class ControlHost {
    [STAThread]
    static void Main(string[] args) {
        using var host = new Form();
        using var web = new WebView2 { Dock = DockStyle.Fill };
        host.Controls.Add(web);
        using var timer = new System.Windows.Forms.Timer { Interval = 610000 };
        timer.Tick += (s, e) => host.Close();
        host.Shown += async (s, e) => {
            await web.EnsureCoreWebView2Async();
            Console.WriteLine("Runtime " + web.CoreWebView2.Environment.BrowserVersionString);
            web.Source = new Uri(args[0]);
            timer.Start();
        };
        Application.Run(host);
    }
}
"""


def run():
    if sys.platform != "win32" or os.getenv("RUNNER_ENVIRONMENT") != "github-hosted":
        sys.exit("Requires a disposable GitHub-hosted Windows runner")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        root = Path(tmp)
        (root / "ControlHost.csproj").write_text(PROJECT)
        (root / "Program.cs").write_text(APP)
        subprocess.run(["dotnet", "build", "-o", "out"], cwd=root, check=True)
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Sink) as sink:
            sink.counts = collections.Counter()
            sink.browser = None
            endpoint = "127.0.0.1:" + str(sink.server_port)
            threading.Thread(target=sink.serve_forever, daemon=True).start()
            env = dict(os.environ, WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS="--proxy-server=http://" + endpoint)
            with subprocess.Popen([root / "out/ControlHost.exe", "http://" + endpoint + "/MadiLab763"],
                                  env=env, cwd=root) as process:
                sink.browser = process.pid
                start = time.monotonic()
                try:
                    for delay in (30, 90, 180, 180, 30, 90):
                        time.sleep(delay)
                        print("Control", round(time.monotonic() - start), dict(sink.counts), flush=True)
                        if not sink.counts["/pulse"] or process.poll() is not None:
                            raise RuntimeError("Missing fixture heartbeat or early exit")
                        sink.counts.clear()
                    if process.wait(timeout=60) != 0:
                        raise RuntimeError("Host failed to close")
                finally:
                    if process.poll() is None:
                        process.terminate()
                    sink.shutdown()


if __name__ == "__main__":
    run()
