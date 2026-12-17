# Fait une copie de export/ à partager entre étudiants, dans D:\AI\intranet-holberton-partage, en retirant seulement :
# contact d'urgence + coordonnées perso (adresse, e-mail perso, téléphone), liste des camarades, clé API.
import os, re, shutil, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "export")
DST = os.path.join(os.path.dirname(ICI), "intranet-holberton-partage")
CHAMPS = r"emergency_contact_name|emergency_contact_relation|emergency_contact_phone_number|address_street|address_city|address_zipcode|address_state|personal_email|phone_number"

# valeurs à traquer partout, lues dans la source (jamais affichées)
profil = open(os.path.join(SRC, "pages", "users-my-profile.html"), encoding="utf-8").read()
secrets = [v for v in re.findall(r'<input[^>]*name="user\[(?:%s)\]"[^>]*>' % CHAMPS, profil)]
secrets = [re.search(r'value="([^"]*)"', s).group(1) for s in secrets if re.search(r'value="([^"]+)"', s)]
cle = re.search(r"[A-Za-z0-9]{30,}", open(os.path.join(SRC, "pages", "dashboards-my-tools.md"), encoding="utf-8").read().split("API Key")[-1]).group(0)
secrets.append(cle)
secrets = [s for s in secrets if len(s) >= 4]

if os.path.exists(DST):
    shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns("users-peers*"))  # liste des camarades : pages, textes et captures
shutil.copy(os.path.join(ICI, "captures.py"), DST)
# le README pointe vers export/… ; ici les fichiers sont à la racine
readme = open(os.path.join(ICI, "README.md"), encoding="utf-8").read().replace("](export/", "](")
open(os.path.join(DST, "README.md"), "w", encoding="utf-8").write(readme)

# profil : vider les champs perso (attribut value), où qu'il soit dans la balise
p = os.path.join(DST, "pages", "users-my-profile.html")
t = re.sub(r'<input[^>]*name="user\[(?:%s)\]"[^>]*>' % CHAMPS,
           lambda m: re.sub(r'value="[^"]*"', 'value=""', m.group(0)), profil)
open(p, "w", encoding="utf-8").write(t)

# clé API et restes éventuels : remplacés partout dans les fichiers texte
for r, _, fs in os.walk(DST):
    for f in fs:
        if f.endswith((".html", ".md", ".txt", ".json")):
            fp = os.path.join(r, f)
            s = open(fp, encoding="utf-8").read()
            n = s
            for v in secrets:
                n = n.replace(v, "[retiré]")
            if n != s:
                open(fp, "w", encoding="utf-8").write(n)

# vérification : plus aucune valeur retirée, plus de page camarades
reste = []
for r, _, fs in os.walk(DST):
    for f in fs:
        b = open(os.path.join(r, f), "rb").read()
        reste += [f for v in secrets if v.encode() in b]
        if f.startswith("users-peers"):
            reste.append(f)
print(len(secrets), "valeurs retirées ; restes :", reste or "aucun")
sys.exit(1 if reste else 0)
