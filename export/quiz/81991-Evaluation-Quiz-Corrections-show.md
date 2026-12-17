Evaluation Quiz Corrections - show
https://intranet.hbtn.io/evaluation_quiz_corrections/81991

Evaluation quiz correction

    Evaluation Quiz: VCFR - Evaluation 4 - C - Hello, Variable, Condition, Boucles, Pointeurs, Tableaux et Chaîne de caractères - (FR - Kevin)

  Date: 2026-11-06

  Status: Done

  Duration:
    25 minutes
        (including 38 seconds not on the page
        )

  Score:  65.15%

  # "I don't know": 3

# Success: 20

# Fail: 10

Responses

      0. Quel flag de gcc transforme tous les avertissements en erreurs fatales lors de la compilation ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                -pedantic

                -Werror

                -Wextra

                -Wall

              I don't know

      1. Une variable déclarée à l'intérieur d'une fonction (variable locale) est accessible depuis n'importe quelle autre fonction située dans le même fichier .c.

        Score: 1.0

      Sélectionnez la bonne réponse.

                Vrai

                Faux

              I don't know

      2. Comment s'appelle l'étape de compilation qui résout les appels de fonctions et les adresses mémoire des bibliothèques ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                Le preprocesseur

                La compilation

                L'assemblage

                L'édition de liens

              I don't know

      3. Quel opérateur unaire permet d'obtenir la taille en octets d'un type spécifique en C ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                size()

                length()

                sizeof

                _Size

              I don't know

      4. Quel est l'équivalent de *(s + 3) pour un tableau ou un pointeur s ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                s[3]

                s(3)

                &s[3]

                s + 3

              I don't know

      5. En C, lors de son utilisation dans une expression, le nom d'un tableau agit comme un pointeur vers son premier élément.

        Score: 1.0

      Sélectionnez la bonne réponse.

                Vrai

                Faux

              I don't know

      6. Comment accède-t-on à l'élément situé à la 2ème ligne et 3ème colonne d'un tableau à deux dimensions nommé matrix ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                matrix[2][3]

                matrix[1][2]

                matrix[3][2]

                matrix[2 , 3]

              I don't know

      7. En C, quelle valeur est considérée comme FALSE dans une structure conditionnelle ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                0

                -1

                NULL seulement

                1

              I don't know

      8. À quoi sert un prototype de fonction ? (choix multiple)

        Score: 0.0

      Sélectionnez les bonnes réponses.

                Définir le code interne (le corps) de la fonction

                Indiquer au compilateur le nom de la fonction

                Spécifier le type de la valeur de retour

                Spécifier le nombre et les types des paramètres attendus

              I don't know

      9. Quelle est la sortie exacte de ce code ?

int a = 5, b = 2;
printf("%d", a / b);

        Score: 1.0

      Sélectionnez la bonne réponse.

                2.5

                2

                3

                Erreur de compilation

              I don't know

      10. Que se passe-t-il lorsque l'on tape la commande gcc main.c sans spécifier de fichier de sortie ?

        Score: 1.0

      Sélectionnez les bonnes réponses.

                Le code source est supprimé après compilation

                Un fichier exécutable  a.out est créé

                Le programme est immédiatement exécuté

                Le fichier est compilé de bout en bout

              I don't know

      11. Quelle est la taille occupée par une chaîne de caractères "Hello" en mémoire ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                10 octets

                4 octets

                5 octets

                6 octets

              I don't know

      12. Quelle est la sortie de ce code ?

int a = 10;
int *p = &a;
int **pp = &p;
**pp = 20;
printf("%d", a);

        Score: 1.0

      Sélectionnez la bonne réponse.

                10

                20

                l'adresse mémoire de p

                erreur de compilation

              I don't know

      13. Qui est considéré comme l'inventeur principal du langage C ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Dennis Ritchie

                Linus Torvald

                Brian Kernighan

                Ken Thompson

              I don't know

      14. Lesquelles de ces fonctions permettent d'afficher du texte ou des caractères sur la sortie standard ? (Choix multiple)

        Score: 1.0

      Sélectionnez les bonnes réponses.

                printf

                putchar

                puts

                display

              I don't know

      15. Quelle est la sortie de ce code ?

int x = 0;
if (x = 1) {
    printf("Oui");
} else {
    printf("Non");
}

        Score: 0.0

      Sélectionnez la bonne réponse.

                Oui

                Non

                Erreur de compilation

              I don't know

      16. Si int *p; et int n = 10; p = &n;, quelle expression permet d'obtenir la valeur 10 ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                *n

                &p

                p

                *p

              I don't know

      17. Sur une même architecture matérielle (par exemple 64-bit), un pointeur de type char * et un pointeur de type int * occupent exactement la même quantité de mémoire.

        Score: 0.0

      Sélectionnez la bonne réponse.

                Vrai

                Faux

              I don't know

      18. Dans une boucle while (condition), quand la condition est-elle testée ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Après la première exécution

                Avant chaque exécution du bloc

                A la fin de l’exécution du bloc

                Pendant l'exécution du bloc

              I don't know

      19. Quel est l'opérateur logique pour le 'ET' (AND) en C ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                &&

                &

                AND

                ||

              I don't know

      20. Quelle fonction représente le point d'entrée standard et obligatoire d'un programme en C ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                start()

                init()

                main()

                entry()

              I don't know

      21. Quelle commande permet de compiler un fichier nommé main.c en un exécutable nommé holberton ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                gcc -Wall main.c

                gcc main.c -o holberton

                compile main.c holberton

                gcc holberton main.c

              I don't know

      22. Quel est le bon ordre des 4 étapes du processus de compilation en C ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Compilation > Édition de liens > Assemblage > Préprocesseur

                Assemblage > Préprocesseur > Compilation > Édition de liens

                Préprocesseur > Compilation > Assemblage > Édition de liens

                Préprocesseur > Assemblage > Compilation > Édition de liens

              I don't know

      23. Dans un tableau int a[5] = {1, 2, 3, 4, 5};, quelle est la valeur de a[2] ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                2

                4

                3

                Adresse de a

              I don't know

      24. Comment déclare-t-on correctement un pointeur qui pointe lui-même vers un pointeur d'entier ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                int &*ptr;

                int **ptr;

                int *(*ptr);

                int *ptr*;

              I don't know

      25. Parmi ces propositions, laquelle n'ajoute PAS de caractère de nouvelle ligne (\n) automatiquement ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                printf

                puts

                putchar

                toutes ces fonctions

              I don't know

      26. Parmi les opérateurs suivants, lesquels sont des opérateurs relationnels valides en C ? (Choix multiple)

        Score: 0.0

      Sélectionnez les bonnes réponses.

                ==

                =

                !=

                <>

              I don't know

      27. Quelle est la sortie de ce code ?

char str[] = "Holberton";
printf("%c", str[3]);

        Score: 1.0

      Sélectionnez la bonne réponse.

                l

                b

                e

                o

              I don't know

      28. Quelle est la valeur de la variable c après : char c = 'A' + 1; ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                'B'

                Type error

                'A1'

                65

              I don't know

      29. Qu'est-ce qu'un pointeur en C ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Une fonction qui retourne une valeur spécifique prédéterminée

                Un type spécial pour les nombres décimaux

                Une flèche dans le code source

                Une variable qui contient l'adresse d'une autre variable

              I don't know

      30. Comment déclare-t-on un tableau d'entiers nommé tab pouvant contenir 10 éléments ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                int tab(10);

                int tab[10];

                Array tab(10);

                tab int[10];

              I don't know

      31. Quelle est la sortie de ce code ?

int i = 0;
while (i < 3) {
    putchar('a' + i);
    i++;
}

        Score: 1.0

      Sélectionnez la bonne réponse.

                abc

                a b c

                012

                a+0a+01a+2

              I don't know

      32. Que retourne l'opérateur sizeof(int) sur une machine 64 bits standard ?

        Score: 0.5

      Sélectionnez la bonne réponse.

                8

                4

                2

                1

              I don't know