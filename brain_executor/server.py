"""Local pages, 3D brain and AI assistant: http://127.0.0.1:8000. This computer only.

The page talks to this server and the server talks to Groq, so the key stays out of the
browser. A public site would need its own server with a visitor limit; do not expose this one.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import atlas, surface
from .assistant import ROOT, AssistantError, ask
from .params import load_scenario

PAGE = Path(__file__).parent / "page.html"
BRAIN = Path(__file__).parent / "brain.html"
MISSING = ("Faltam os dados do 3D. Rode: python -m brain_executor fetch, depois python -m brain_executor run. / "
           "3D data missing. Run the two commands above.")
REPORTS = ("run.html", "sweep.html")
MAX_BODY = 20_000


def region_data(folder=ROOT / "output"):
    """Results per region of the last `run`, with names, texts and the receptor map."""
    data = json.loads((folder / "regions.json").read_text(encoding="utf-8"))
    for name, values in data["scenarios"].items():
        s = load_scenario(name)
        values.update({k: getattr(s, k) for k in ("title_pt", "title_en", "caveat_pt", "caveat_en")})
    return data | {"names": surface.region_names(), "a4b2": atlas.a4b2_z().round(3).tolist()}


class Handler(BaseHTTPRequestHandler):
    timeout = 30

    def reply(self, code, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", kind if kind == "application/octet-stream" else f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        """Refuse other sites: the Host and Origin must be this server."""
        port = self.server.server_address[1]
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        origin = self.headers.get("Origin")
        if self.headers.get("Host") in hosts and (origin is None or origin.removeprefix("http://") in hosts):
            return True
        self.reply(403, {"error": "Acesso recusado. / Refused."})
        return False

    def do_GET(self):
        if not self.local():
            return
        name = self.path.split("?")[0].lstrip("/")
        if name == "":
            self.reply(200, PAGE.read_bytes(), "text/html")
        elif name == "brain":
            self.reply(200, BRAIN.read_bytes(), "text/html")
        elif name in ("mesh", "regions"):
            try:
                if name == "mesh":
                    self.reply(200, surface.mesh_bytes(), "application/octet-stream")
                else:
                    self.reply(200, region_data())
            except (FileNotFoundError, ValueError, KeyError):
                self.reply(404, {"error": MISSING})
        elif name == "status":
            self.reply(200, {"key": bool(os.environ.get("GROQ_API_KEY", "").strip()),
                             "reports": [r for r in REPORTS if (ROOT / "output" / r).exists()]})
        elif name in REPORTS and (ROOT / "output" / name).exists():
            self.reply(200, (ROOT / "output" / name).read_bytes(), "text/html")
        else:
            self.reply(404, {"error": "Não encontrado. / Not found."})

    def do_POST(self):
        if not self.local():
            return
        try:
            size = int(self.headers.get("Content-Length", 0))
            if self.path != "/ask" or not 0 < size <= MAX_BODY or self.headers.get_content_type() != "application/json":
                raise ValueError
            data = json.loads(self.rfile.read(size))
            question, lang = data["question"], data.get("lang", "pt")
            if not isinstance(question, str) or not isinstance(lang, str):
                raise ValueError
        except (ValueError, KeyError, TypeError, RecursionError):
            self.close_connection = True
            return self.reply(400, {"error": "Pedido inválido. / Invalid request."})
        try:
            self.reply(200, ask(question, lang))
        except AssistantError as error:
            self.reply(502, {"error": str(error)})

    def log_message(self, *args):
        pass  # questions are not logged


class Server(ThreadingHTTPServer):
    # On Windows, address reuse would let two servers answer on the same port.
    allow_reuse_address = os.name != "nt"


def serve(port=8000):
    with Server(("127.0.0.1", port), Handler) as server:
        print(f"Abra / open: http://127.0.0.1:{server.server_address[1]}  (Ctrl+C encerra / stops)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
