# Déballe hbtn-donnees.json (fait dans le navigateur intégré) dans export/, télécharge les images de cours
# et réécrit les pages HTML pour qu'elles les affichent en local. Usage : python deballer.py chemin/hbtn-donnees.json
import base64, hashlib, html, json, os, re, sys, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.realpath(os.path.join(ICI, "export"))


def ecrire(rel, data):
    p = os.path.realpath(os.path.join(EXPORT, rel))
    assert p.startswith(EXPORT + os.sep), rel  # le paquet ne doit pas écrire hors export/
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(data)


def main(paquet):
    fichiers = json.load(open(paquet, encoding="utf-8"))
    for rel, f in fichiers.items():
        ecrire(rel, base64.b64decode(f["b64"]) if "b64" in f else f["text"].encode("utf-8"))

    # images de cours (S3 refuse la lecture depuis la page, pas depuis le PC)
    locales = {}
    for url in fichiers.get("images-a-telecharger.txt", {"text": ""})["text"].split():
        ext = os.path.splitext(url.split("?")[0])[1][:5] or ".img"
        rel = "images-cours/" + hashlib.sha1(url.encode()).hexdigest()[:16] + ext
        try:
            ecrire(rel, urllib.request.urlopen(url, timeout=30).read())
            locales[url] = rel
        except Exception as e:
            print("image ratée", url[:100], e)

    # pages HTML : images de cours en local
    for rel in fichiers:
        if not rel.endswith(".html"):
            continue
        p = os.path.join(EXPORT, rel)
        t = open(p, encoding="utf-8").read()
        for url, img in locales.items():
            # chemin absolu : les pages ont <base href="https://intranet.hbtn.io/"> (pour CSS/JS du site)
            loc = "file:///" + os.path.join(EXPORT, img).replace("\\", "/")
            t = t.replace(html.escape(url, quote=True), loc).replace(url, loc)
        open(p, "w", encoding="utf-8").write(t)

    print(len(fichiers), "fichiers,", len(locales), "images de cours")


if __name__ == "__main__":
    main(sys.argv[1])
