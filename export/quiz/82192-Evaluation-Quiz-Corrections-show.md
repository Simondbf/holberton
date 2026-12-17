Evaluation Quiz Corrections - show
https://intranet.hbtn.io/evaluation_quiz_corrections/82192

Evaluation quiz correction

    Evaluation Quiz: VCFR - Evaluation 6 - C - argc/argv, fonctions variadiques, pointeurs de fonctions - (FR - Kevin)

  Date: 2026-11-20

  Status: Done

  Duration:
    22 minutes

  Score:  80.0%

  # "I don't know": 0

# Success: 24

# Fail: 6

Responses

      0. Que signifie argc dans les paramètres de la fonction main ?

        Score: 1.0

      [Réponse unique]

                Argument Character (le premier caractère tapé)

                Argument Count (le nombre d'arguments)

                Argument Code (le code secret du programme)

                Argument Copy (une copie des arguments)

              I don't know

      1. Que contient la variable argv dans sa fonction main ?

        Score: 0.0

      [Réponse unique]

                Un tableau contenant du texte

                Un tableau contenant uniquement des nombres entiers

                Une seule longue phrase avec tous les arguments

                Le code de retour du programme

              I don't know

      2. Que trouve-t-on toujours dans la toute première case du tableau, c'est-à-dire argv[0] ?

        Score: 1.0

      [Réponse unique]

                Le premier mot de passe tapé par l'utilisateur

                Le nom du programme

                Le nombre total d'arguments

                Une case vide

              I don't know

      3. Si je lance mon programme en tapant ./programme bonjour le monde, quelle sera la valeur de argc ?

        Score: 1.0

      [Réponse unique]

                1

                2

                3

                4

              I don't know

      4. Quelle est la valeur minimum possible pour argc ?

        Score: 1.0

      [Réponse unique]

                -1

                0

                1

                2

              I don't know

      5. Quelles sont les signatures (prototypes) correctes et standards pour la fonction main en C ?

        Score: 0.0

      [Réponses multiples]

                int main(void)

                void main(void)

                int main(int argc, char **argv)

                char main(int argc)

              I don't know

      6. Pourquoi le compilateur (avec -Wall -Wextra) affiche-t-il un "warning" si on déclare argc mais qu'on ne l'utilise pas ?

        Score: 1.0

      [Réponse unique]

                Parce que ça fait planter l'ordinateur

                Parce que c'est une mauvaise pratique

                Parce que argc est un mot interdit en C

                Parce que le programme devient trop lourd

              I don't know

      7. Comment peut-on dire au compilateur "Je sais que je n'utilise pas cette variable, ne m'affiche pas de warning" de manière simple et portable ?

        Score: 0.0

      [Réponse unique]

                En écrivant (void)argc; dans la fonction

                En écrivant ignore(argc);

                En mettant la variable en commentaire /* argc */

                En supprimant la fonction main

              I don't know

      8. Quelle autre méthode (spécifique à certains compilateurs comme GCC) permet d'ignorer le warning d'une variable non utilisée ?

        Score: 1.0

      [Réponse unique]

                __attribute__((unused))

                @IgnoreWarning

                #pragma no_warning

                void_variable

              I don't know

      9. Que trouve-t-on tout à la fin du tableau argv, juste après le dernier argument (à l'index argc) ?

        Score: 1.0

      [Réponse unique]

                Le mot "FIN"

                Un pointeur NULL

                Le chiffre 0

                Le nom du programme à l'envers

              I don't know

      10. Qu'est-ce qu'une fonction "variadique" en C ?

        Score: 1.0

      [Réponse unique]

                Une fonction qui change de nom

                Une fonction qui accepte un nombre variable d'arguments

                Une fonction qui retourne plusieurs valeurs en même temps

                Une fonction qui ne prend aucun argument

              I don't know

      11. Quel symbole utilise-t-on dans les paramètres d'une fonction pour indiquer qu'elle est variadique ?

        Score: 1.0

      [Réponse unique]

                ***

                ???

                ...

                var

              I don't know

      12. Quel fichier d'en-tête (header) faut-il inclure avec #include pour utiliser les fonctions variadiques ?

        Score: 1.0

      [Réponse unique]

                <stdio.h>

                <stdlib.h>

                <math.h>

                <stdarg.h>

              I don't know

      13. Une fonction variadique peut-elle n'avoir QUE les trois petits points ... comme paramètres (ex: void ma_fonction(...)) ?

        Score: 1.0

      [Réponse unique]

                Oui

                Non

                ça dépend

              I don't know

      14. Quel type de variable utilise-t-on pour parcourir la liste des arguments variables ?

        Score: 1.0

      [Réponse unique]

                int

                char *

                va_list

                var_array

              I don't know

      15. Quelle macro utilise-t-on pour INITIALISER la liste et dire où commencer à lire ?

        Score: 1.0

      [Réponse unique]

                va_start

                va_begin

                va_init

                va_open

              I don't know

      16. Quelle macro utilise-t-on pour LIRE un argument et passer au suivant ?

        Score: 1.0

      [Réponse unique]

                va_read

                va_next

                va_arg

                va_get

              I don't know

      17. Pourquoi doit-on donner le TYPE (ex: int, char *) quand on utilise va_arg ?

        Score: 1.0

      [Réponse unique]

                Parce que le langage C ne devine pas tout seul la taille et le type des arguments cachés.

                Pour faire un code plus propre, c'est une meilleure pratique.

                Parce que c'est obligatoire, mais seulement pour les nombres.

                Pour que le compilateur traduise le code en français.

              I don't know

      18. Quelle macro est OBLIGATOIRE à la toute fin de la fonction pour nettoyer la liste ?

        Score: 1.0

      [Réponse unique]

                va_stop

                va_end

                va_close

                va_delete

              I don't know

      19. À quoi sert le mot-clé  const quand on l'utilise sur une variable (ex: const int n) ?

        Score: 1.0

      [Réponse unique]

                À dire que la variable est un nombre entier.

                À dire que la variable ne peut plus être modifiée.

                À dire que la variable est partagée partout et par tous les utilisateurs.

                À effacer la variable après son utilisation.

              I don't know

      20. Qu'est-ce qu'un "pointeur de fonction" ?

        Score: 1.0

      [Réponse unique]

                Une flèche dessinée avant une fonction pour indiquer qu'elle retournera un pointeur.

                Une variable qui stocke l'adresse mémoire d'une fonction, permettant de l'appeler plus tard.

                Une fonction qui retourne un texte retrouvable grâce à un pointeur.

                Un outil pour trouver les fonctions qui contiennent des erreurs en mettant un pointeur dessus.

              I don't know

      21. Quelle est la bonne syntaxe pour déclarer un pointeur p vers une fonction qui prend un int et ne retourne rien (void) ?

        Score: 1.0

      [Réponse unique]

                void p(int);

                void *p(int);

                void (*p)(int);

                *p void(int);

              I don't know

      22. Si j'ai une fonction void dire_bonjour(int n), comment je donne son adresse à mon pointeur p ?

        Score: 0.0

      [Réponses multiples]

                p = dire_bonjour;

                p = &dire_bonjour;

                p = *dire_bonjour;

                p = dire_bonjour();

              I don't know

      23. Maintenant que p pointe sur ma fonction, comment je l'utilise pour appeler la fonction avec le chiffre 5 ?

        Score: 1.0

      [Réponses multiples]

                p(5);

                (*p)(5);

                p = 5;

                call p(5);

              I don't know

      24. Qu'est-ce qu'une fonction de "callback" (fonction de rappel) ?

        Score: 1.0

      [Réponse unique]

                Une fonction qui rappelle le programme s'il a planté

                Une fonction qu'on passe en paramètre à une autre fonction (via un pointeur) pour qu'elle soit exécutée à l'intérieur

                Une fonction qui efface la mémoire

                Une fonction qui s'appelle elle-même

              I don't know

      25. Dans quelle partie de la mémoire de l'ordinateur se trouve le code des fonctions (là où pointent les pointeurs de fonctions) ?

        Score: 0.0

      [Réponse unique]

                Le segment de Code (Text segment)

                La Pile (Stack)

                Le Tas (Heap)

                Le disque dur

              I don't know

      26. Quel est le grand avantage d'utiliser un tableau de pointeurs de fonctions (par exemple pour une calculatrice) ?

        Score: 1.0

      [Réponse unique]

                Ça rend le programme plus rapide à télécharger.

                Ça permet d'éviter d'écrire d'énormes blocs if / else if ou des switch très longs.

                Ça permet de ne plus utiliser de variables.

                Ça traduit le code et permet de passer facilement d'un langage à un autre.

              I don't know

      27. Un pointeur de fonction doit-il avoir EXACTEMENT les mêmes paramètres et le même type de retour que la fonction vers laquelle il pointe ?

        Score: 1.0

      [Réponse unique]

                Non

                Oui

              I don't know

      28. Que stocke réellement un pointeur de fonction à l'intérieur de sa variable ?

        Score: 1.0

      [Réponse unique]

                Le texte complet du code source de la fonction

                Une simple adresse mémoire

                Le résultat du calcul de la fonction

                Le nom de la fonction

              I don't know

      29. Le nom de la fonction main peut-il être utilisé comme un pointeur de fonction ?

        Score: 0.0

      [Réponse unique]

                Oui, main est une fonction comme les autres

                Non, main est magique et intouchable en C.

              I don't know