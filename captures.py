# Captures d'écran pleine page (PNG) de chaque page HTML sauvegardée dans export/ -> export/captures/<même chemin>.png
# JS désactivé : les scripts du site, rejoués hors connexion, renverraient vers la page de login.
import os, sys
from playwright.sync_api import sync_playwright

# Usage : python captures.py [dossier] [morceau-de-nom ...]  (par défaut export/ et toutes les pages)
EXPORT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "export")
FILTRE = sys.argv[2:]

pages = [os.path.join(r, f) for r, _, fs in os.walk(EXPORT) for f in fs
         if f.endswith(".html") and os.sep + "captures" + os.sep not in r
         and (not FILTRE or any(x in f for x in FILTRE))]
with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(viewport={"width": 1280, "height": 900})
    # JS actif (il affiche le Markdown), mais hors connexion : seuls les fichiers statiques du site passent
    ctx.route("https://intranet.hbtn.io/**", lambda r: r.continue_() if "/assets/" in r.request.url or "/packs/" in r.request.url else r.abort())
    pg = ctx.new_page()
    for i, f in enumerate(sorted(pages)):
        sortie = os.path.join(EXPORT, "captures", os.path.relpath(f, EXPORT))[:-5] + ".png"
        os.makedirs(os.path.dirname(sortie), exist_ok=True)
        try:
            pg.set_viewport_size({"width": 1280, "height": 900})
            pg.goto("file:///" + f.replace("\\", "/"), wait_until="load", timeout=60000)
            pg.wait_for_timeout(1500)
            # le site défile dans un conteneur interne : on agrandit la fenêtre à la hauteur du plus grand contenu
            h = pg.evaluate("Math.max(...[...document.querySelectorAll('*')].map(e=>e.scrollHeight))")
            pg.set_viewport_size({"width": 1280, "height": min(max(h, 900), 30000)})
            pg.wait_for_timeout(300)
            pg.screenshot(path=sortie, full_page=True)
        except Exception as e:
            print("raté", f, e)
        print(i + 1, "/", len(pages), end="\r")
    nav.close()
print("\nfini")
