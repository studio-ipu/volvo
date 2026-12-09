#!/usr/bin/env python3
"""Static server + POST /api/gallery to save js/gallery-config.js"""
from __future__ import annotations

import json
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "js" / "gallery-config.js"
PORT = 8888


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_POST(self) -> None:
        if self.path != "/api/gallery":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            data = json.loads(body.decode("utf-8"))
            files = data["images"]
            if not isinstance(files, list) or not files:
                raise ValueError("images must be a non-empty list")
            for name in files:
                if not re.fullmatch(r"IMG_\d+\.jpeg", name, flags=re.I):
                    raise ValueError(f"invalid filename: {name}")
        except (json.JSONDecodeError, KeyError, ValueError) as exc:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": str(exc)}).encode())
            return

        lines = "\n".join(f'  "{f}",' for f in files)
        content = (
            "/**\n * Photos shown in the gallery.\n */\n"
            f"window.GALLERY_IMAGES = [\n{lines}\n];\n"
        )
        CONFIG.write_text(content, encoding="utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"ok": True, "count": len(files)}).encode())


def main() -> None:
    import os

    os.chdir(ROOT)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Serving {ROOT}")
    print(f"Open http://127.0.0.1:{PORT}/")
    print(f"Manage photos: http://127.0.0.1:{PORT}/manage-photos.html")
    server.serve_forever()


if __name__ == "__main__":
    main()