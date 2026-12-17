# Remplace les liens /rltoken/… (qui ne marchent que connecté) par leur vraie destination dans export/,
# télécharge les documents hébergés par l'intranet (S3) dans export/ressources-intranet/,
# et écrit export/liens-ressources.md. Source : liens-ressources-resolus.json + liens-externes.tsv.
import hashlib, json, os, re, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(ICI, "export")

m = json.load(open(os.path.join(ICI, "liens-ressources-resolus.json"), encoding="utf-8"))
for l in open(os.path.join(ICI, "liens-externes.tsv"), encoding="utf-8"):
    k, v = l.rstrip("\n").split("\t")
    m.setdefault(k, v)
json.dump(m, open(os.path.join(ICI, "liens-ressources-resolus.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# documents de l'intranet : l'adresse sans signature marche (vérifié le 2026-12-17)
local = {}
for tok, url in m.items():
    if "amazonaws.com/hbtn.intranet/" in url:
        propre = url.split("?")[0]
        nom = hashlib.sha1(propre.encode()).hexdigest()[:12] + os.path.splitext(propre)[1]
        p = os.path.join(E, "ressources-intranet", nom)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        try:
            if not os.path.exists(p):
                open(p, "wb").write(urllib.request.urlopen(propre, timeout=60).read())
            local[tok] = "ressources-intranet/" + nom
            m[tok] = propre
        except Exception as e:
            print("raté", propre, e)

n = 0
for r, _, fs in os.walk(E):
    for f in fs:
        if not f.endswith((".md", ".html")) or os.sep + "captures" in r:
            continue
        fp = os.path.join(r, f)
        t = open(fp, encoding="utf-8").read()

        def rempl(mo):
            tok = mo.group(1)
            if tok in local:
                if f.endswith(".md"):
                    return os.path.relpath(os.path.join(E, local[tok]), r).replace("\\", "/")
                return "file:///" + os.path.join(E, local[tok]).replace("\\", "/")
            return m.get(tok, mo.group(0).replace("/rltoken", "https://intranet.hbtn.io/rltoken", 1)
                         if mo.group(0).startswith("/") else mo.group(0))

        t2 = re.sub(r"(?:https://intranet\.hbtn\.io)?/rltoken/([A-Za-z0-9_-]+)", rempl, t)
        if t2 != t:
            open(fp, "w", encoding="utf-8").write(t2)
            n += 1

lignes = ["# Liens des ressources", "", "Destination réelle des liens `/rltoken/…` de l'intranet.", "",
          "| Jeton | Destination |", "|---|---|"]
lignes += [f"| `{k}` | {('[fichier local](' + local[k] + ') · ') if k in local else ''}{v} |" for k, v in sorted(m.items(), key=lambda x: x[1])]
open(os.path.join(E, "liens-ressources.md"), "w", encoding="utf-8").write("\n".join(lignes) + "\n")
reste = sum(len(re.findall(r"/rltoken/", open(os.path.join(r, f), encoding="utf-8").read()))
            for r, _, fs in os.walk(E) for f in fs if f.endswith(".md") and "captures" not in r)
print(len(m), "liens connus,", len(local), "documents téléchargés,", n, "fichiers réécrits,", reste, "rltoken restants dans les .md")
