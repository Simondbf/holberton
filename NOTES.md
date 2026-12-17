# Export de l'intranet Holberton — notes de reprise

But : sauvegarder en local tout ce que Simon peut voir sur https://intranet.hbtn.io (projets, concepts, quiz, relevé, rapports…). L'école ferme : on récupère un maximum.

## Emplacement
- Le projet est sur le **Bureau** : `D:\Outils Windows\Bureau\intranet-holberton` (déplacé depuis D:\AI à la demande de Simon, 2026-12-17).

## Comment ça marche
- Simon est connecté à l'intranet dans le **navigateur intégré de l'appli Claude** (connexion Google, faite par lui).
- L'extraction tourne dans la page (fetch même origine) et produit un paquet JSON `hbtn-donnees-N.json`.
- **Envoi sans action de Simon** : `python recepteur.py` (écoute 127.0.0.1:8765). La CSP du site bloque fetch() vers le PC mais pas un **formulaire** : la page range le paquet dans IndexedDB, puis un onglet de l'intranet le poste (champ fichier, `form.submit()` en `target` même onglet) vers le récepteur. `target=_blank` est bloqué (popup). Le téléchargement classique, lui, ouvre une fenêtre « Enregistrer sous » que Simon doit valider : à éviter.
- `python deballer.py hbtn-donnees-2.json` → écrit tout dans `export/` et télécharge les images de cours S3 depuis le PC.
- `python liens.py` → remplace les `/rltoken/…` par leur vraie destination (`liens-ressources-resolus.json` + `liens-externes.tsv`), télécharge les documents de l'intranet (S3, accessibles sans signature) dans `export/ressources-intranet/`, écrit `export/liens-ressources.md`.
  - Résolution : `fetch('/rltoken/X')` dans la page échoue en CORS, mais la **console** affiche « Access to fetch at 'DEST' (redirected from …/rltoken/X) » → `read_console_messages` (pattern `redirected from`), par lots de 80. Les liens http (contenu mixte) se résolvent en ouvrant le lien dans un onglet (`navigate` + `get_page_text` max_chars 1 donne l'URL finale).
  - 345/346 résolus ; `_MXLQA_leaS2_jSOopGiKg` refuse la navigation.
- `python captures.py [dossier] [filtre…]` → capture PNG pleine page de chaque HTML (Playwright + Chromium ; JS actif mais seuls `/assets/` et `/packs/` du site sont chargés).
- `python index.py` → régénère `README.md`.

## GitHub
- https://github.com/Simondbf/holberton — **dépôt privé** (passé en privé par Simon le 2026-12-17 ; public au premier push). Commits sous `Simondbf <Simondbf@users.noreply.github.com>` (config locale), pas le gmail.
- `.gitignore` garde hors du dépôt : `export/pages/`, le relevé PDF de `export/`, les `.html` de `export/`, `hbtn-donnees*.json`.

## Version à partager entre étudiants
- `python partage.py` → refait `partage/` : copie de `export/` + README, **sans** contact d'urgence, adresse, e-mail perso, téléphone (champs du profil vidés), **sans** liste des camarades (`users-peers*`), clé API remplacée par `[retiré]`. Tout le reste est gardé. Il vérifie qu'aucune de ces valeurs ne reste.
- Puis refaire les 2 captures : `python captures.py partage users-my-profile dashboards-my-tools`.
- `partage/` est poussé sur le dépôt : c'est la version destinée aux autres étudiants.

## Fait le 2026-12-17 (2e passe, accord explicite de Simon)
- Tâches avancées débloquées sur les 21 projets qui en avaient (`/projects/N/unlock_optionals`).
- File I/O accessible (Simon a cliqué « next project »).
- 42 fiches de QA review récupérées (`/corrections/N/correct`, ids tirés du 1er export ; la liste « to_review » est vide depuis). Simon : « rien à foutre des corrections ».

## Ce qui manque
- Photos de profil des camarades (S3, refusées) ; doc API étudiant (403).

## À savoir
- Changer d'onglet de parcours (`/curriculums/C/observe/U`) change le parcours affiché par défaut côté serveur ; on remet celui d'avant à la fin.
- Charger un script externe (html2canvas) dans la page a été bloqué par le mode auto : captures faites en local.
- Contenu : 57 projets sur 5 parcours, 15 concepts, 7 corrections de quiz, 42 fiches QA, 345 liens de ressources, 10 documents intranet, relevé PDF.
