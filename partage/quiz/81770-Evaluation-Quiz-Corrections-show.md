Evaluation Quiz Corrections - show
https://intranet.hbtn.io/evaluation_quiz_corrections/81770

Evaluation quiz correction

    Evaluation Quiz: VCFR - Evaluation 3 - Shell fondamentaux- (FR - Kevin)

  Date: 2026-10-23

  Status: Done

  Duration:
    40 minutes

  Score:  62.12%

  # "I don't know": 3

# Success: 19

# Fail: 11

Responses

      0. Que se passe-t-il exactement au moment précis où vous tapez la commande ls -l *.txt et que vous appuyez sur Entrée dans votre terminal ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                La commande ls démarre, fouille le dossier, cherche le caractère * et filtre elle-même les fichiers texte.

                C'est le Shell (Bash) qui, avant de lancer la commande ls, analyse la ligne, repère le caractère spécial * et le remplace par la liste de tous les fichiers se terminant par .txt présents dans le dossier. C'est ce qu'on appelle l'expansion.

                Le Shell crée un alias temporaire nommé *.txt puis exécute la commande en tâche de fond.

                Rien, le symbole * provoque une erreur de syntaxe si on ne met pas de guillemets.

              I don't know

      1. La commande id renvoie deux informations distinctes : le uid (User ID) et le euid (Effective User ID). À quel moment ces deux identifiants deviennent-ils temporairement différents ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                Chaque fois qu'on utilise un joker (*) dans une commande.

                Lorsqu'un utilisateur standard exécute un programme qui s'exécute temporairement avec les privilèges d'un autre utilisateur ou du root .

                Uniquement lorsque le terminal subit une coupure réseau.

                Jamais, Linux garantit que le uid et le euid restent strictement identiques en permanence.

              I don't know

      2. Le fichier /etc/passwd utilise le caractère : comme séparateur de champs. Quelle commande permet d'extraire et d'afficher uniquement la toute première colonne (les noms d'utilisateurs) de ce fichier ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                cut -d ':' -f 1 /etc/passwd

                cut -c 1 /etc/passwd

                grep -d ':' -f 1 /etc/passwd

                tr -d ':' -f 1 /etc/passwd

              I don't know

      3. Si un fichier a pour permissions 000, qui sur le système Linux garde malgré tout le droit absolu de le lire, de le modifier et de l'exécuter sans changer ses permissions au préalable ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Le propriétaire d'origine du fichier.

                N'importe quel utilisateur appartenant au groupe du fichier.

                Le superutilisateur root.

                Personne, le fichier est définitivement verrouillé et corrompu.

              I don't know

      4. La commande type cd renvoie : cd is a shell builtin. Qu'est-ce que cela signifie concrètement ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                cd est un alias créé par l'utilisateur.

                cd est un programme indépendant installé dans le dossier /bin/cd.

                cd fait directement partie du code source du Shell, il n'a pas besoin de charger un fichier externe pour s'exécuter.

                cd est une commande obsolète qui ne fonctionne plus sur Ubuntu 22.04.

              I don't know

      5. Quelle est la différence fondamentale entre un lien symbolique (symbolic link) et un lien physique (hard link) sous Linux ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Si on supprime le fichier d'origine, le lien symbolique reste valide alors que le lien physique est brisé.

                Si on supprime le fichier d'origine, les données restent accessibles via le lien physique. Le lien symbolique, lui, devient cassé.

                Un lien symbolique ne fonctionne que pour les dossiers, tandis qu'un lien physique ne fonctionne que pour les fichiers.

                Il n'y a aucune différence technique, c'est uniquement une question de droits d'écriture.

              I don't know

      6. Vous possédez une variable d'environnement $ECOLE. Vous voulez afficher textuellement à l'écran la chaîne de caractères $ECOLE (avec le symbole dollar visible) et non son contenu. Quelle commande devez-vous utiliser ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                echo "$ECOLE"

                echo '$ECOLE'

                echo /$ECOLE

                echo  $ECOLE

              I don't know

      7. Vous cherchez un fichier dont vous avez oublié l'emplacement exact, mais vous savez que son nom contient le mot "invoice" et qu'il se trouve quelque part dans votre dossier personnel. Quelle est la commande la plus adaptée ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                which *invoice*

                find ~ -name "*invoice*"

                file /home/*invoice*

                grep -r "invoice" /

              I don't know

      8. Quelle est la différence de comportement technique sous Ubuntu entre la commande de bas niveau useradd et la commande interactive adduser ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                useradd est une commande factice qui renvoie une erreur, il faut toujours utiliser adduser.

                useradd crée l'utilisateur de manière brute sans créer de dossier /home ni de mot de passe par défaut, tandis que adduser est un script plus convivial qui guide l'étape par étape (création du dossier personnel, assignation du mot de passe, etc.).

                adduser permet de créer plusieurs utilisateurs en même temps, contrairement à useradd.

                useradd supprime un utilisateur alors que adduser l'ajoute.

              I don't know

      9. Vous tapez les lignes suivantes dans votre terminal actuel :

BEST="School"
echo $BEST

Juste après, vous exécutez un script exécutable standard de manière classique en tapant ./mon_script.sh. À l'intérieur de ce script, il y a la commande echo $BEST. Qu'affiche le script à l'écran ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                School

                Rien (une ligne vide).

                $BEST textuellement.

                Une erreur de type "Variable non définie".

              I don't know

      10. Vous voulez afficher instantanément la liste de tous les groupes d'utilisateurs auxquels votre compte actuel appartient, séparés par des espaces. Quelle est la commande la plus directe ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                whoami

                groups

                chgrp

                id -u

              I don't know

      11. Un étudiant affirme que le terminal et le Shell sont exactement la même chose. Quelle réponse décrit le mieux la réalité ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                C'est vrai, ce sont deux synonymes pour désigner l'invite de commande.

                C'est faux : le terminal est l'interface graphique (la fenêtre) qui affiche du texte, tandis que le Shell est le programme invisible qui interprète et exécute les commandes.

                C'est faux : le terminal est le langage de programmation utilisé pour écrire les scripts, tandis que le Shell est le système d'exploitation (comme Ubuntu).

                C'est vrai sous Windows, mais faux sous Linux.

              I don't know

      12. Vous êtes actuellement dans le dossier /home/john/documents/workspace. Vous tapez la commande suivante : cd ../...  Où vous trouvez-vous juste après ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Dans le dossier /home

                Dans le dossier /home/john

                Dans le dossier racine /

                La commande renvoie une erreur car on ne peut pas cumuler les ..

              I don't know

      13. Vrai ou Faux : Les mots de passe chiffrés des utilisateurs du système Linux se trouvent lisibles par tout le monde dans la deuxième colonne du fichier /etc/passwd.

        Score: 1.0

      Sélectionnez la bonne réponse.

                Vrai : c'est le rôle historique de ce fichier de stocker les mots de passe.

                Faux : pour des raisons de sécurité, ils sont stockés dans le fichier /etc/shadow, accessible uniquement par l'administrateur, tandis que /etc/passwd ne contient qu'un x de substitution.

              I don't know

      14. Vous êtes dans un dossier contenant les fichiers suivants : data.txt, config.json, .secret_pass et script.sh. Vous tapez la commande : ls *. Qu'affiche le terminal ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                Tous les fichiers sans exception.

                Uniquement data.txt, config.json et script.sh.

                Uniquement .secret_pass.

                La commande échoue car * ne peut pas être utilisé seul avec ls.

              I don't know

      15. Un fichier appartient à l'utilisateur kevin et au groupe devteam. Ses permissions sont 750. Un utilisateur nommé alex, qui fait partie du groupe devteam mais n'est pas kevin, tente de modifier le contenu du fichier. Que se passe-t-il ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Il peut le modifier car le groupe possède le droit de lecture et d'écriture.

                Il ne peut pas le modifier car le groupe possède les droits Lecture + Exécution , mais pas le droit d'écriture.

                Le fichier s'autodétruit par sécurité.

                Il peut le modifier uniquement s'il renomme le fichier d'abord.

              I don't know

      16. Un fichier commandes.txt contient la liste suivante : apple, apple, banane, apple. Vous tapez la commande : uniq commandes.txt. Qu'affiche le terminal ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                apple, banane, apple

                apple, banane

                banane

                La commande renvoie une erreur car le fichier n'est pas trié au préalable.

              I don't know

      17. Vous exécutez la commande suivante : echo "Holberton" | tr 'a-z' 'A-Z'. Quelle sera la sortie exacte sur le terminal ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                holberton

                HOLBERTON

                Holberton

                HOLBERToN

              I don't know

      18. Quelle est la différence fondamentale entre les commandes su (utilisée seule) et sudo ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                su demande le mot de passe de l'utilisateur actuel, tandis que sudo demande le mot de passe de l'administrateur root.

                su permet de devenir le superutilisateur en ouvrant une nouvelle session globale (nécessitant le mot de passe root), tandis que ̀sudo` exécute une seule commande ponctuelle avec les privilèges administratifs en demandant le mot de passe de l'utilisateur actuel.

                su ne fonctionne que sur les dossiers, tandis que sudo ne fonctionne que sur les fichiers.

                sudo est une commande obsolète remplacée par su sur Ubuntu 22.04.

              I don't know

      19. Pourquoi un utilisateur standard (non-root), même s'il est le propriétaire absolu d'un fichier, n'a pas le droit d'utiliser la commande chown pour donner la propriété de son fichier à un autre utilisateur ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                C'est un bug historique de Linux qui n'a jamais été corrigé.

                Pour éviter qu'un utilisateur malveillant ne donne un fichier dangereux ou un virus à quelqu'un d'autre en usurpant son espace disque.

                Pour empêcher les utilisateurs de contourner les quotas d'espace disque en "refilant" la propriété de leurs gros fichiers à des collègues à leur insu.

                Parce que la commande chown supprime automatiquement le fichier d'origine.

              I don't know

      20. Vous voulez calculer le résultat de l'opération (15 X 3) et l'afficher dans votre terminal. Quelle syntaxe utiliser ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                echo 15 * 3

                echo $((15 * 3))

                echo expr 15 * 3

                echo $[15 * 3]

              I don't know

      21. Vous cherchez des informations sur la configuration du fichier /etc/passwd. Vous tapez man passwd mais vous tombez sur la documentation de la commande pour changer de mot de passe. Comment forcer le manuel à vous montrer la section dédiée aux fichiers de configuration ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                man 1 passwd

                man 5 passwd

                man 2 passwd

                help passwd

              I don't know

      22. On cherche à comprendre le comportement des flux d'erreur. Vous tapez la commande suivante : ls dossier_inexistant > sortie.txt. Qu'affiche le terminal et que contient le fichier ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Le terminal n'affiche rien, et le fichier sortie.txt contient le message d'erreur.

                Le message d'erreur s'affiche sur le terminal, et le fichier sortie.txt reste désespérément vide.

                Le terminal affiche un code d'erreur numérique, et le fichier contient "0".

                Le terminal et le fichier reçoivent tous les deux le message d'erreur en simultané.

              I don't know

      23. Vrai ou Faux : Le dossier personnel de l'utilisateur standard (ex: /home/john) et le dossier personnel de l'administrateur suprême (root) se trouvent exactement au même endroit dans l'arborescence du système.

        Score: 1.0

      Sélectionnez la bonne réponse.

                Vrai

                Faux

              I don't know

      24. Vrai ou Faux : Si on utilise la commande chgrp pour changer le groupe propriétaire d'un fichier, l'utilisateur créateur du fichier perd automatiquement tous ses droits d'écriture personnels.

        Score: 1.0

      Sélectionnez la bonne réponse.

                Vrai

                Faux

              I don't know

      25. En inspectant le fichier /etc/passwd, vous repérez une ligne qui commence par root:x:0:0:.... Que signifie exactement ce premier chiffre 0 ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                C'est le nombre de fois que l'utilisateur s'est connecté aujourd'hui.

                C'est l'identifiant unique de l'utilisateur (User ID ou UID), prouvant qu'il s'agit du superutilisateur.

                C'est le nombre de privilèges restants avant l'expiration du compte.

                C'est l'indicateur que le compte est actuellement bloqué.

              I don't know

      26. Vous êtes dans un dossier contenant les fichiers suivants : image1.png, image2.png, image10.png, text1.txt et archive.tar. Vous tapez la commande : ls image?.png. Quels fichiers vont s'afficher ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                image1.png, image2.png et image10.png

                image1.png et image2.png uniquement

                image10.png uniquement

                Tous les fichiers commençant par "image", peu importe leur extension.

              I don't know

      27. Quelle commande permet de connaître le type précis d'un fichier (par exemple, savoir si un fichier sans extension est un texte ASCII, un exécutable ou une image) sans se fier à son nom ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                file FILENAME

                type FILENAME

                which FILENAME

                ls -l FILENAME

              I don't know

      28. Vous voulez stocker la liste des utilisateurs connectés dans un fichier historique.txt. Si vous utilisez l'opérateur > alors que le fichier contient déjà des données de la veille, que se passe-t-il ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Les nouvelles données sont ajoutées à la suite du texte existant sans rien effacer.

                Le Shell renvoie une erreur car le fichier n'est pas vide.

                Le contenu existant du fichier est intégralement écrasé et remplacé par les nouvelles données.

                Le fichier est dupliqué en historique(1).txt.

              I don't know

      29. Le droit d'accès d'un script est actuellement configuré à 641. Si un utilisateur standard (faisant partie du groupe propriétaire du fichier) tente d'exécuter ce script, que se passe-t-il ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Il peut l'exécuter sans problème car il possède le droit de lecture

                Il reçoit une erreur "Permission denied" car le groupe a uniquement le droit de lecture et non le droit d'exécution

                Le script s'exécute uniquement s'il utilise la commande sudo

                Il peut modifier le script mais pas le lire.

              I don't know

      30. Un dossier possède les permissions suivantes : drw-r--r--. Vous tentez de faire un cd à l'intérieur de ce dossier. Que se passe-t-il ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Vous entrez dans le dossier sans problème car vous avez le droit de lecture

                Vous recevez une erreur "Permission denied"

                Le terminal vous demande votre mot de passe pour valider le passage

                Vous pouvez lister les fichiers du dossier, mais le prompt du terminal reste bloqué à l'extérieur

              I don't know

      31. Quelle commande permet d'afficher uniquement les 5 lignes les plus récentes (les dernières) d'un fichier nommé logs.txt, mais triées par ordre alphabétique ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                head -n 5 logs.txt | sort

                tail -n 5 logs.txt | sort

                sort logs.txt | tail -n 5

                grep -n 5 logs.txt | sort

              I don't know

      32. On exécute un script dont la deuxième ligne est : cd -. Quel est l'effet de ce script ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Il efface le dernier dossier créé.

                Il ramène l'utilisateur directement dans son dossier personnel (Home directory).

                Il bascule l'utilisateur dans le dossier où il se trouvait juste avant sa dernière commande cd.

                Il ferme le terminal actuel.

              I don't know