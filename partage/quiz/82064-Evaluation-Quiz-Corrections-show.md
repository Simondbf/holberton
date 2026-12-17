Evaluation Quiz Corrections - show
https://intranet.hbtn.io/evaluation_quiz_corrections/82064

Evaluation quiz correction

    Evaluation Quiz: VCFR - Evaluation 5 - C - Allocation Dynamique, Structures et Typedef  - (FR - Kevin)

  Date: 2026-11-13

  Status: Done

  Duration:
    33 minutes

  Score:  74.19%

  # "I don't know": 0

# Success: 23

# Fail: 8

Responses

      0. Quelle est la principale différence entre l'allocation automatique et l'allocation dynamique ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                L'allocation automatique est gérée par le programmeur, l'allocation dynamique par le compilateur.

                L'allocation automatique se fait sur la "Heap" (tas), l'allocation dynamique sur la "Stack" (pile).

                L'allocation automatique est libérée à la fin du bloc/fonction, l'allocation dynamique survit jusqu'à ce qu'on la libère manuellement.

                L'allocation dynamique est plus rapide à l'exécution que l'allocation automatique.

              I don't know

      1. Quel type de valeur la fonction malloc retourne-t-elle ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Un entier (int) représentant l'adresse mémoire.

                Un pointeur de caractère (char *).

                Un pointeur générique (void *).

                La taille de la mémoire allouée en octets.

              I don't know

      2. Que renvoie la fonction malloc si l'allocation de mémoire échoue (par exemple, s'il n'y a plus de RAM disponible) ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                -1

                0

                NULL

                Le programme plante instantanément (Segmentation fault)

              I don't know

      3. Quel est le type de l'argument attendu par la fonction malloc ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Le nombre d'éléments du tableau

                La taille en octets de la mémoire souhaitée (size_t)

                Un pointeur vers la variable à créer

              I don't know

      4. Que se passe-t-il si vous passez le pointeur NULL à la fonction free ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                Le programme crashe avec une erreur de segmentation.

                Une fuite de mémoire est créée.

                Le programme ignore l'instruction et ne fait rien, c'est une opération sécurisée

                Le compilateur génère un avertissement (warning)

              I don't know

      5. Qu'est-ce qu'une fuite de mémoire (memory leak) ? (Choix multiple)

        Score: 0.0

      Sélectionnez les bonnes réponses.

                L'utilisation d'un pointeur qui n'a pas été initialisé.

                Une zone de mémoire allouée dynamiquement dont on a perdu l'adresse sans l'avoir libérée avec free.

                Le fait d'allouer de la mémoire dans une boucle infinie sans jamais faire de free.

                Tenter d'accéder à un index qui dépasse la taille d'un tableau.

              I don't know

      6. Quel outil en ligne de commande est le plus couramment utilisé pour détecter les fuites de mémoire et les erreurs d'accès ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                gdb

                strace

                valgrind

                gcc-memcheck

              I don't know

      7. Quelle est la sortie ou le comportement de ce code ?

int *ptr = malloc(sizeof(int));
*ptr = 42;
free(ptr);
printf("%d", *ptr);

        Score: 0.0

      Sélectionnez la bonne réponse.

                42

                0

                Comportement indéfini (Use-after-free), cela peut afficher une valeur aléatoire ou crasher.

                Erreur de compilation car on ne peut pas lire après un free.

              I don't know

      8. Laquelle de ces syntaxes est la plus sûre et recommandée pour allouer un tableau de 10 entiers ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                int *arr = malloc(10);

                int *arr = malloc(sizeof(int) * 10);

                int *arr = malloc(int * 10);

                int arr = malloc(sizeof(int) * 10);

              I don't know

      9. Quelle sont les principales différences entre malloc et calloc ?(Choix multiple)

        Score: 0.0

      Sélectionnez les bonnes réponses.

                calloc initialise tous les octets alloués à zéro, contrairement à malloc.

                calloc prend deux arguments, malloc n'en prend qu'un seul.

                calloc alloue de la mémoire sur la Stack, malloc sur la Heap.

                calloc libère la mémoire automatiquement à la fin de la fonction.

              I don't know

      10. À quoi sert la fonction realloc ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                À libérer une zone mémoire puis en allouer une nouvelle immédiatement.

                À redimensionner (agrandir ou rétrécir) un bloc de mémoire précédemment alloué dynamiquement.

                À déplacer une variable de la pile (stack) vers le tas (heap).

              I don't know

      11. Si vous appelez realloc(ptr, 0) où ptr est un pointeur valide, quel est le comportement de la fonction selon la norme C standard ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                La fonction ne fait rien et retourne ptr

                La mémoire pointée par ptr est libérée, ce qui équivaut à appeler free(ptr)

                Cela provoque une fuite de mémoire.

                La fonction alloue 0 octet.

              I don't know

      12. Que se passe-t-il si la fonction realloc échoue à agrandir une zone mémoire ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Elle libère automatiquement l'ancien bloc mémoire et retourne NULL.

                Elle retourne l'ancien pointeur intact, sans rien modifier.

                Elle retourne NULL, mais l'ancien bloc mémoire reste intact et valide.

                Le programme s'arrête immédiatement.

              I don't know

      13. Quelle est la différence majeure entre l'instruction return dans le main et la fonction exit() ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                exit() ne peut renvoyer que 0 ou 1, alors que `return peut renvoyer n'importe quel entier.

                return termine uniquement la fonction en cours, tandis que `exit() termine le programme immédiatement depuis n'importe quelle fonction.

                exit() libère automatiquement toute la mémoire allouée par malloc avant de fermer le programme, pas `return.

              I don't know

      14. Quel fichier d'en-tête (header) contient les prototypes des fonctions malloc, free, calloc, realloc et exit ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                <stdio.h>

                <stdlib.h>

                <memory.h>

                <unistd.h>

              I don't know

      15. Qu'est-ce qu'une "structure" en langage C ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Une fonction qui contient d'autres fonctions.

                Un tableau permettant de stocker uniquement des chaînes de caractères.

                Un type de donnée défini par l'utilisateur permettant de regrouper plusieurs variables de types différents sous un même nom.

                Un mot-clé pour créer des boucles complexes.

              I don't know

      16. Quelle erreur de syntaxe classique se cache dans cette définition de structure ?

struct Point {
    int x;
    int y;
}

        Score: 1.0

      Sélectionnez la bonne réponse.

                Les variables ne doivent pas être typées à l'intérieur.

                Il manque un point-virgule (;) après l'accolade fermante.

                Le mot-clé struct doit être en majuscule.

                Il faut utiliser des parenthèses au lieu d'accolades.

              I don't know

      17. Quel opérateur utilise-t-on pour accéder au membre d'une structure à partir d'une variable de type structure (non pointeur) ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                La flèche ->

                L'astérisque *

                Le point .

                Les doubles deux-points ::

              I don't know

      18. Quel opérateur utilise-t-on pour accéder au membre d'une structure à partir d'un pointeur vers cette structure ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                La flèche ->

                Le dièse #

                Le point .

                L'arobase @

              I don't know

      19. Lesquelles de ces affirmations concernant les structures sont vraies ? (Choix multiple)

        Score: 0.0

      Sélectionnez les bonnes réponses.

                Une structure peut contenir un tableau.

                Une structure peut contenir une autre structure en tant que membre.

                Une structure peut contenir une fonction (le code complet).

                Une structure peut contenir un pointeur vers une structure du même type.

              I don't know

      20. Quelle est la sortie exacte de ce code ?

struct User {
    char initial;
    int age;
};

int main(void) {
    struct User u1 = {'H', 98};
    struct User *ptr = &u1;
    ptr->age = 99;
    printf("%c:%d", u1.initial, u1.age);
    return 0;
}

        Score: 1.0

      Sélectionnez la bonne réponse.

                H:98

                H:99

                ptr:99

                Erreur de compilation

              I don't know

      21. La taille en mémoire d'une structure (avec sizeof()) est toujours strictement égale à la somme exacte des tailles de ses membres (ex: sizeof(char) + sizeof(int)).

        Score: 1.0

      Sélectionnez la bonne réponse.

                vrai

                faux

              I don't know

      22. Est-il possible d'affecter le contenu d'une structure à une autre directement avec l'opérateur = (ex: struct1 = struct2;), si elles sont du même type ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                oui

                non

              I don't know

      23. Quel est le rôle principal du mot-clé typedef ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                Créer une nouvelle variable globale.

                Créer un alias.

                Convertir automatiquement un entier en caractère.

                Définir la taille maximale d'une structure.

              I don't know

      24. Laquelle de ces syntaxes permet de créer un alias String pour un pointeur de caractère char * ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                typedef String char *;

                #define String char *

                typedef char * String;

                alias char * = String;

              I don't know

      25. Quelle est la définition correcte combinant struct et typedef pour éviter d'avoir à réécrire le mot struct à chaque fois ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                typedef struct {
    int x;
} Point;

                struct Point typedef {
    int x;
};

                typedef {
    int x;
} struct Point;

              I don't know

      26. Les "Include Guards" (gardes d'inclusion) sont obligatoires dans vos fichiers d'en-tête (headers). À quoi servent-ils ?

        Score: 0.0

      Sélectionnez la bonne réponse.

                À empêcher le code de planter lors de l'exécution.

                À empêcher un même fichier .h d'être inclus plusieurs fois lors de la compilation, évitant ainsi les redéfinitions.

                À protéger le code source contre la copie.

                À vérifier que la norme Betty est bien respectée.

              I don't know

      27. Laquelle de ces structures représente un Include Guard valide pour un fichier nommé main.h ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                #ifndef MAIN_H
#define MAIN_H
/* code */
#endif

                #include <MAIN_H>
/* code */
#endinclude

                #guard MAIN_H
/* code */
#endguard

              I don't know

      28. Lequel de ces blocs de code créera très probablement une erreur de type "Segmentation fault" ?

        Score: 1.0

      Sélectionnez la bonne réponse.

                int *p = malloc(sizeof(int)); free(p);

                int x = 5; int *p = &x;

                int *p = NULL; *p = 10;

                char s[] = "Holberton"; s[0] = 'h';

              I don't know

      29. Vous devez allouer dynamiquement de la mémoire pour stocker le nom "Holberton". Laquelle de ces allocations est la plus exacte ? (Rappel : longueur = 9)

        Score: 1.0

      Sélectionnez la bonne réponse.

                malloc(9)

                malloc(10)

                malloc(sizeof(char) * 9)

                malloc(sizeof(char) * 10)

              I don't know

      30. Le mot-clé typedef doit toujours être écrit dans un fichier d'en-tête (header .h), le compilateur refuse qu'il soit écrit directement dans un fichier .c.

        Score: 1.0

      Sélectionnez la bonne réponse.

                vrai

                faux

              I don't know