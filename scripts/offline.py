"""Index public static files only. Profile previews are produced after this build."""
from hashlib import sha256
import json


def publish(out, version):
    groups = {key: [] for key in ("catalog", "guide", "images")}
    for file in sorted(out.rglob("*")):
        if not file.is_file():
            continue
        path = file.relative_to(out).as_posix()
        if path.startswith("guide/"):
            group = "guide"
        elif path.startswith(("assets/marks/", "assets/flags/", "assets/discovery/")):
            group = "images"
        elif path.startswith(("assets/", "downloads/")) or ("/" not in path and
                file.suffix in {".js", ".html", ".css", ".json", ".svg", ".webmanifest"}
                and path not in {"sw.js", "offline.json"}):
            group = "catalog"
        else:
            continue
        data = file.read_bytes()
        groups[group].append([path, len(data), sha256(data).hexdigest()])
    manifest = dict(schema=1, version=version, groups=groups)
    (out / "offline.json").write_text(json.dumps(manifest, separators=(",", ":")), encoding="utf8")
