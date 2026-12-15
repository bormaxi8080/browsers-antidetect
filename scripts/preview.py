"""Serve the built site under its real project prefix for local browser tests."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PREFIX = "/browsers-antidetect/"


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if not self.path.startswith(PREFIX):
            self.send_error(404)
            return
        self.path = self.path[len(PREFIX) - 1:]
        super().do_GET()

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    import os

    os.chdir(Path(__file__).resolve().parents[1] / "dist")
    ThreadingHTTPServer(("127.0.0.1", 4173), Handler).serve_forever()
