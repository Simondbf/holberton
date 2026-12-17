# Export de l'intranet Holberton — notes de reprise

But : sauvegarder en local tout ce que Simon peut voir sur https://intranet.hbtn.io (projets, concepts, quiz, relevé, rapports…).

## Comment ça marche
- Simon est connecté à l'intranet dans le **navigateur intégré de l'appli Claude** (connexion Google, faite par lui).
- L'extraction tourne dans la page (fetch même origine, lecture seule) et produit **un seul paquet** `hbtn-donnees.json` téléchargé par le navigateur : Simon doit valider la fenêtre d'enregistrement (le mettre dans ce dossier).
- `python deballer.py hbtn-donnees.json` → écrit tout dans `export/` et télécharge les images de cours S3 depuis le PC.
- `recepteur.py` : essai d'envoi direct page → PC, **ne marche pas** (CSP `connect-src https:` du site, iframe localhost bloquée). Gardé pour mémoire.

## Ce qui est exclu volontairement
- `/corrections/N/correct` (corriger le travail d'autres élèves), `/projects/N/unlock_optionals`, `/tasks/N/github_connect`, `/auth/*`, `/user_working_statuses/new` : ce sont des actions, pas des lectures.
- Photos de profil des camarades (S3, refusées).
- Doc API étudiant `/api_docs/swagger_student.yaml` : 403.

## À savoir
- Changer d'onglet de parcours (`/curriculums/C/observe/U`) change le parcours affiché par défaut côté serveur ; on remet « Holberton Tools » (ucs 117649) à la fin.
- Charger un script externe (html2canvas) dans la page pour faire des captures a été bloqué par le mode auto : captures à faire en local à partir des HTML sauvegardés.
- Contenu au 2026-12-17 : 57 projets sur 5 parcours, 15 concepts, 7 corrections de quiz, relevé PDF.
