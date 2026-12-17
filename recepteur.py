# Reçoit le paquet envoyé par le navigateur intégré, sans fenêtre « Enregistrer sous ».
# L'intranet interdit fetch() vers le PC (CSP connect-src https:) mais pas l'envoi de formulaire :
# la page poste le paquet (champ fichier) sur http://127.0.0.1:8765/ et on l'écrit dans ce dossier.
# Usage : python recepteur.py   (écoute 127.0.0.1 seulement)
import os
from email.parser import BytesParser
from email.policy import HTTP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ICI = os.path.dirname(os.path.abspath(__file__))
NOMS_OK = {"hbtn-donnees-2.json", "hbtn-donnees-3.json"}  # liste fermée : rien d'autre ne peut être écrit


class H(BaseHTTPRequestHandler):
    def do_POST(self):
        corps = self.rfile.read(int(self.headers["Content-Length"]))
        msg = BytesParser(policy=HTTP).parsebytes(
            b"Content-Type: " + self.headers["Content-Type"].encode() + b"\r\n\r\n" + corps)
        ecrits = []
        for part in msg.iter_parts():
            nom = os.path.basename(part.get_filename() or "")
            if nom in NOMS_OK:
                data = part.get_payload(decode=True)
                open(os.path.join(ICI, nom), "wb").write(data)
                ecrits.append(f"{nom} {len(data)} octets")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(("recu : " + (", ".join(ecrits) or "rien")).encode())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
