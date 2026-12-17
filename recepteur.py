# Reçoit les fichiers envoyés par le navigateur intégré (fetch POST) et les écrit dans export/.
# Usage : python recepteur.py   (écoute 127.0.0.1:8765 seulement)
import base64, json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

RACINE = os.path.realpath(os.path.join(os.path.dirname(__file__), "export"))


def chemin_sur(rel):
    p = os.path.realpath(os.path.join(RACINE, rel))
    if not p.startswith(RACINE + os.sep):
        raise ValueError("chemin hors export/: " + rel)
    return p


RELAIS = """<!doctype html><meta charset=utf-8><title>relais</title><p id=n>0</p><script>
let n=0;addEventListener('message',async e=>{if(e.origin!=='https://intranet.hbtn.io')return;
const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(e.data.f)});
e.source.postMessage({id:e.data.id,ok:r.ok,msg:await r.text()},e.origin);document.getElementById('n').textContent=++n;});
if(opener)opener.postMessage({ready:1},'https://intranet.hbtn.io');</script>"""


class H(BaseHTTPRequestHandler):
    def cors(self):
        self.send_header("Access-Control-Allow-Origin", "https://intranet.hbtn.io")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204); self.cors(); self.end_headers()

    # Page relais : l'intranet (CSP connect-src https) lui envoie les fichiers par postMessage.
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(RELAIS.encode())

    def do_POST(self):
        try:
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            p = chemin_sur(d["path"])
            os.makedirs(os.path.dirname(p), exist_ok=True)
            data = base64.b64decode(d["b64"]) if "b64" in d else d["text"].encode("utf-8")
            with open(p, "wb") as f:
                f.write(data)
            self.send_response(200); self.cors(); self.end_headers(); self.wfile.write(b"ok")
        except Exception as e:
            self.send_response(400); self.cors(); self.end_headers(); self.wfile.write(str(e).encode())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    assert chemin_sur("a/b.txt").startswith(RACINE)
    try:
        chemin_sur("../x"); sys.exit("garde-fou chemin cassé")
    except ValueError:
        pass
    ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
