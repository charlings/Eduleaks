"""Preview dashboard/index.html on localhost.

    python scripts/preview/serve.py            # http://localhost:8000
    python scripts/preview/serve.py --port 9000

The page runs on a small stand-in for the claude.ai dashboard runtime
(runtime.js) and reads data from data/processed/. It reloads itself when
index.html or a data file changes. Close to the live dashboard, not identical.
"""
import argparse
import http.server
import socketserver
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PAGE = ROOT / "dashboard" / "index.html"
DATA = ROOT / "data" / "processed"
D3 = "https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EduLeaks (local preview)</title>
<link rel="stylesheet" href="/__preview/theme.css">
<script src="{d3}"></script>
<script src="/__preview/runtime.js"></script>
</head>
<body>
<div class="preview-bar">
  <span>Local preview of dashboard/index.html. Close to the live dashboard, not identical.</span>
  <button type="button" onclick="var r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'">Light / dark</button>
</div>
{page}
</body>
</html>
"""


def stamp() -> str:
    files = [PAGE, HERE / "runtime.js", HERE / "theme.css", *DATA.iterdir()]
    return str(max(f.stat().st_mtime_ns for f in files if f.is_file()))


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, body: bytes, ctype: str, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        if path in ("/", "/index.html"):
            html = SHELL.replace("{d3}", D3).replace("{page}", PAGE.read_text(encoding="utf-8"))
            return self.send(html.encode("utf-8"), "text/html; charset=utf-8")
        if path == "/favicon.ico":
            return self.send(b"", "image/x-icon", 204)
        if path == "/__stamp":
            return self.send(stamp().encode(), "text/plain")
        if path in ("/__preview/runtime.js", "/__preview/theme.css"):
            f = HERE / path.rsplit("/", 1)[1]
            ctype = "text/javascript" if f.suffix == ".js" else "text/css"
            return self.send(f.read_bytes(), ctype + "; charset=utf-8")
        if path.startswith("/data/"):
            name = path[len("/data/"):]
            f = DATA / name
            # only plain file names inside data/processed
            if "/" not in name and "\\" not in name and f.is_file():
                ctype = "application/json" if f.suffix == ".json" else "text/csv"
                return self.send(f.read_bytes(), ctype + "; charset=utf-8")
        self.send(b"Not found", "text/plain", 404)

    def log_message(self, fmt, *args) -> None:
        if "/__stamp" not in (args[0] if args else ""):
            super().log_message(fmt, *args)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--no-open", action="store_true", help="don't open a browser tab")
    args = ap.parse_args()
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", args.port), Handler) as httpd:
        url = f"http://localhost:{args.port}"
        print(f"Previewing dashboard/index.html at {url}  (Ctrl+C to stop)")
        if not args.no_open:
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
