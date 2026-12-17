# Génère README.md (sommaire de l'export) à partir de export/parcours.json et des fichiers présents.
import glob, json, os, urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(ICI, "export")


def lien(rel):
    return urllib.parse.quote(rel.replace("\\", "/"))


def premiere_ligne(f):
    return open(f, encoding="utf-8").readline().strip()


L = ["# Holberton — export de l'intranet", "",
     "Sauvegarde de ce que l'intranet https://intranet.hbtn.io me montre (état au 2026-12-17) : "
     "énoncés des projets (tâches avancées comprises), concepts, corrections de quiz, fiches de QA review, "
     "avec une capture d'écran de chaque page.", "",
     "Les liens de ressources pointent vers leur vraie destination (table complète : [liens-ressources](export/liens-ressources.md)) ; "
     "les documents hébergés par l'intranet sont dans `export/ressources-intranet/`.", ""]

parcours = json.load(open(os.path.join(E, "parcours.json"), encoding="utf-8"))
for nom, projets in parcours.items():
    L += [f"## {nom}", "", "| # | Projet | Avancement | Texte | Capture |", "|---|---|---|---|---|"]
    for p in projets:
        md = glob.glob(os.path.join(E, "projets", "*", f"{p['id']}-*.md"))
        rel = os.path.relpath(md[0], ICI) if md else ""
        cap = rel.replace("export" + os.sep, "export" + os.sep + "captures" + os.sep)[:-3] + ".png" if rel else ""
        L.append(f"| {p['id']} | {p['name'].strip()} | {p['completion']:g} % | "
                 + (f"[md]({lien(rel)})" if rel else "") + " | "
                 + (f"[png]({lien(cap)})" if cap and os.path.exists(os.path.join(ICI, cap)) else "") + " |")
    L.append("")

for titre, dossier in (("Concepts", "concepts"), ("Corrections de quiz", "quiz"), ("Fiches de QA review (projets d'autres élèves)", "corrections-qa")):
    L += [f"## {titre}", ""]
    for f in sorted(glob.glob(os.path.join(E, dossier, "*.md"))):
        rel = os.path.relpath(f, ICI)
        cap = os.path.join("export", "captures", dossier, os.path.basename(f)[:-3] + ".png")
        nom = premiere_ligne(f)
        if dossier == "quiz":  # le titre de page est générique, le nom du quiz est plus bas
            nom = next((l.split("Evaluation Quiz:")[1].strip() for l in open(f, encoding="utf-8") if "Evaluation Quiz:" in l), nom)
        L.append(f"- [{nom}]({lien(rel)}) · [capture]({lien(cap)})")
    L.append("")

open(os.path.join(ICI, "README.md"), "w", encoding="utf-8").write("\n".join(L))
print("README.md :", len(L), "lignes")
