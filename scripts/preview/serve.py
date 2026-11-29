"""Preview dashboard/index.html on localhost, or build a static copy of it.

    python scripts/preview/serve.py                       # http://localhost:8000
    python scripts/preview/serve.py --port 9000
    python scripts/preview/serve.py --build site/dashboard
    python scripts/preview/serve.py --build site/v2 --page dashboard/v2/index.html --no-bar

The page runs on a small dashboard runtime (runtime.js) and reads data from data/processed/. The local preview reloads
itself when index.html or a data file changes. --build writes a static copy
(page, runtime, theme and data) that any web host can serve; the Pages
workflow publishes it so anyone can open the dashboard without signing in.
"""
import argparse
import http.server
import shutil
import socketserver
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PAGE = ROOT / "dashboard" / "index.html"
DATA = ROOT / "data" / "processed"
D3 = "https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"
ASSETS = ("runtime.js", "theme.css", "favicon.svg")
# data files the page reads (see FILES in runtime.js)
DATA_FILES = (
    "countries.json", "oos_regions.json", "history.json", "lays_income.json",
    "gender_regions.json", "map.json", "sensitivity.csv", "nigeria_spotlight.json",
)
NOTE_LOCAL = "Local preview of dashboard/index.html. Close to the live dashboard, not identical."
NOTE_STATIC = (
    "Public copy of the EduLeaks dashboard, built from "
    '<a href="https://github.com/charlings/Eduleaks/blob/main/dashboard/index.html">dashboard/index.html</a>, '
    'and rebuilt on every change.'
)

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
{live}<link rel="stylesheet" href="assets/theme.css">
<script src="{d3}"></script>
<script src="assets/runtime.js"></script>
</head>
<body>
{bar}{page}
</body>
</html>
"""


BAR = """<div class="preview-bar">
  <span>{note}</span>
  <button type="button" onclick="var r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'">Light / dark</button>
</div>
"""


def render(title: str, note: str, live: bool = False, page: Path = PAGE, bar: bool = True) -> str:
    # live: the local server's auto-reload; never in the static build
    # bar: the note and light/dark toggle above the page (off for pages with their own header, like v2)
    meta = '<meta name="preview-live">\n' if live else ""
    return (SHELL.replace("{title}", title).replace("{live}", meta).replace("{d3}", D3)
            .replace("{bar}", BAR.replace("{note}", note) if bar else "")
            .replace("{page}", page.read_text(encoding="utf-8")))


def build(out: Path, page: Path = PAGE, bar: bool = True) -> None:
    (out / "assets").mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(exist_ok=True)
    (out / "index.html").write_text(render("EduLeaks dashboard", NOTE_STATIC, page=page, bar=bar), encoding="utf-8")
    for name in ASSETS:
        shutil.copy2(HERE / name, out / "assets" / name)
    for name in DATA_FILES:
        shutil.copy2(DATA / name, out / "data" / name)
    print(f"Built static dashboard in {out}")


def stamp() -> str:
    files = [SERVE_PAGE, *(HERE / a for a in ASSETS), *DATA.iterdir()]
    return str(max(f.stat().st_mtime_ns for f in files if f.is_file()))


SERVE_PAGE, SERVE_BAR = PAGE, True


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
            html = render("EduLeaks (local preview)", NOTE_LOCAL, live=True, page=SERVE_PAGE, bar=SERVE_BAR)
            return self.send(html.encode("utf-8"), "text/html; charset=utf-8")
        if path == "/favicon.ico":
            return self.send((HERE / "favicon.svg").read_bytes(), "image/svg+xml")
        if path == "/__stamp":
            return self.send(stamp().encode(), "text/plain")
        if path.startswith("/assets/") and path[len("/assets/"):] in ASSETS:
            f = HERE / path[len("/assets/"):]
            ctype = {".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml"}[f.suffix]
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
    ap.add_argument("--build", metavar="DIR", type=Path, help="write a static copy to DIR and exit")
    ap.add_argument("--page", type=Path, default=PAGE, help="page to serve or build (default: dashboard/index.html)")
    ap.add_argument("--no-bar", action="store_true", help="leave out the preview note and light/dark toggle")
    args = ap.parse_args()
    global SERVE_PAGE, SERVE_BAR
    SERVE_PAGE, SERVE_BAR = args.page.resolve(), not args.no_bar
    if args.build:
        return build(args.build, SERVE_PAGE, SERVE_BAR)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", args.port), Handler) as httpd:
        url = f"http://localhost:{args.port}"
        print(f"Previewing {SERVE_PAGE.relative_to(ROOT)} at {url}  (Ctrl+C to stop)")
        if not args.no_open:
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
