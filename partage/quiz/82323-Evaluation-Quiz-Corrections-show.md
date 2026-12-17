Evaluation Quiz Corrections - show
https://intranet.hbtn.io/evaluation_quiz_corrections/82323

Evaluation quiz correction

    Evaluation Quiz: VCFR - Evaluation 7 - C - Listes Chaînées (Simples & Doubles) et Tables de Hachage - (FR - Kevin)

  Date: 2026-12-04

  Status: Done

  Duration:
    25 minutes

  Score:  68.18%

  # "I don't know": 7

# Success: 19

# Fail: 7

Responses

      0. Qu'est-ce qu'un nœud (node) dans une liste simplement chaînée ? (Choix multiple)

        Score: 0.0

                Un emplacement mémoire alloué dynamiquement

                Une structure contenant au moins une donnée et un pointeur vers le nœud suivant

                Une case contiguë dans un tableau d'entiers

                Une variable globale partagée

              I don't know

      1. Par définition, quelle est la caractéristique principale du premier nœud ("head") d'une liste simplement chaînée ? (Choix unique)

        Score: 1.0

                Son pointeur next vaut NULL

                Il contient la valeur entière la plus élevée de la liste

                C'est le point d'entrée de la liste, pointé par le pointeur de tête

                Il est stocké à l'adresse mémoire 0x0

              I don't know

      2. Quelle est la condition qui indique qu'un nœud est le dernier élément ("tail") d'une liste simplement chaînée list_t ? (Choix unique)

        Score: 1.0

                node->len == 0

                node->next == NULL

                node == NULL

                node->str == NULL

              I don't know

      3. Dans une liste simplement chaînée, dans quelle(s) direction(s) est-il possible de parcourir la liste de nœud en nœud ? (Choix unique)

        Score: 1.0

                Dans les deux sens (vers l'avant et vers l'arrière)

                Uniquement vers l'avant (du début vers la fin)

                Uniquement de la fin vers le début

                De manière aléatoire via un index

              I don't know

      4. Comparaison Tableaux vs Listes Chaînées : lesquelles de ces affirmations sont VRAIES ? (Choix multiple)

        Score: 0.0

                Les éléments d'un tableau sont alignés et contigus en mémoire.

                Une liste chaînée permet d'insérer ou supprimer facilement des éléments sans réallouer tout le tableau.

                On peut accéder à n'importe quel élément d'une liste chaînée en temps constant O(1) via son index list[i].

                Une liste chaînée peut grandir dynamiquement tant qu'il y a de la mémoire disponible sur le Heap.

              I don't know

      5. Soit la structure suivante :

typedef struct list_s
{
    char *str;
    unsigned int len;
    struct list_s *next;
} list_t;

Que vaut sizeof(list_t) sur une architecture 64-bit standard ?

        Score: 0.5

                16 octets

                24 octets

                12 octets

                32 octets

              I don't know

      6. Pourquoi le prototype de la fonction d'ajout d'un nœud au début prend-il un double pointeur list_t **head au lieu d'un simple pointeur list_t *head ? (Choix unique)

        Score: 1.0

                Parce qu'une liste chaînée contient toujours au moins deux nœuds

                Pour pouvoir modifier l'adresse mémoire du pointeur de tête original dans la fonction appelante

                C'est une exigence du compilateur gcc avec le flag -std=gnu89

                Pour autoriser l'utilisation de strdup

              I don't know

      7. Quelle est la sortie exacte du code suivant ? (Choix unique)

list_t n1 = {"World", 5, NULL};
list_t n2 = {"Hello", 5, &n1};
list_t *head = &n2;

while (head != NULL)
{
    printf("%s ", head->str);
    head = head->next;
}

        Score: 1.0

                World Hello

                Hello World

                Hello Hello

                Segmentation fault

              I don't know

      8. Lors de la libération complète d'une liste simplement chaînée avec free_list(list_t *head), dans quel ordre faut-il libérer les composants d'un nœud dont les chaînes ont été allouées avec strdup ? (Choix unique)

        Score: 0.0

                free(head); free(head->str); head = head->next;

                Sauvegarder head->next, faire free(head->str), puis free(head)

                free(head->next); free(head);

                Il suffit de faire free(head) car cela libère automatiquement str

              I don't know

      9. Que se passe-t-il si vous tentez d'exécuter print_list(head) alors que head vaut NULL (liste vide) ? (Choix unique)

        Score: 1.0

                Le programme crashe immédiatement avec un Segmentation fault

                La fonction ne doit rien imprimer (ou afficher 0 éléments) sans crasher

                La fonction imprime (nil) à l'infini

                Le compilateur refuse de compiler le code

              I don't know

      10. Pour ajouter un nœud à la FIN d'une liste simplement chaînée non vide, quelle étape est indispensable ? (Choix unique)

        Score: 1.0

                Parcourir la liste jusqu'au dernier nœud (celui dont next == NULL)

                Inverser tous les pointeurs de la liste

                Mettre à jour le pointeur prev du nouveau nœud

                Réallouer toute la liste avec realloc

              I don't know

      11. Laquelle de ces syntaxes permet d'accéder au champ len du nœud suivant à partir du pointeur current ? (Choix unique)

        Score: 1.0

                *current.next.len

                current->next->len

                current.next->len

                current->(next.len)

              I don't know

      12. Quelle est la différence fondamentale entre un nœud de liste simplement chaînée et un nœud de liste doublement chaînée ? (Choix unique)

        Score: 1.0

                Le nœud doublement chaîné contient deux valeurs entières

                Le nœud doublement chaîné contient un pointeur vers le nœud suivant (next) ET un pointeur vers le nœud précédent (`prev)

                Le nœud doublement chaîné est alloué sur la Stack plutôt que sur la Heap

                Le nœud doublement chaîné ne nécessite pas l'utilisation de free

              I don't know

      13. Dans une liste doublement chaînée valide, quelle condition est TOUJOURS vraie pour le premier nœud ? (Choix unique)

        Score: 1.0

                head->next == NULL

                head->prev == NULL

                head->n == 0

                head->prev == head->next

              I don't know

      14. Quelles sont les directions possibles pour parcourir une liste doublement chaînée ? (Choix multiple)

        Score: 1.0

                Vers l'avant (du head vers la tail via next)

                Vers l'arrière (de la tail vers le head via prev)

                Directement par accès mémoire aléatoire list[index]

                Uniquement de la tail vers le head

              I don't know

      15. Si vous insérez un nouveau nœud new au tout début d'une liste doublement chaînée non vide pointée par *head, quelles liaisons devez-vous effectuer ? (Choix multiple)

        Score: 0.0

                new->next = *head;

                new->prev = NULL;

                (*head)->prev = new;

                *head = new;

              I don't know

      16. Que contient le champ next du dernier nœud (tail) d'une liste doublement chaînée ? (Choix unique)

        Score: 1.0

                L'adresse du premier nœud

                Sa propre adresse mémoire

                NULL

                La valeur -1

              I don't know

      17. Quelle est la sortie exacte de ce code ? (Choix unique)

dlistint_t n2 = {20, NULL, NULL};
dlistint_t n1 = {10, NULL, &n2};
n2.prev = &n1;

dlistint_t *curr = &n2;
printf("%d %d", curr->n, curr->prev->n);

        Score: 1.0

                10 20

                20 10

                20 20

                Segmentation fault

              I don't know

      18. Lors de la suppression d'un nœud au milieu d'une liste doublement chaînée (current), quelles réassignations de pointeurs devez-vous faire avant de free(current) ? (Choix unique)

        Score: 1.0

                current->prev->next = current->next; et current->next->prev = current->prev;

                current->next = NULL; et current->prev = NULL;

                current->prev = current->next;

                head = current->next;

              I don't know

      19. Si l'on cherche à obtenir le nœud à l'index n et que la liste contient moins de n + 1 éléments, que doit retourner la fonction ? (Choix unique)

        Score: 0.0

                Le dernier nœud disponible

                La valeur 0

                NULL

                Une erreur de compilation

              I don't know

      20. Quelle précaution particulière faut-il prendre lors de l'ajout d'un nœud à la FIN d'une liste doublement chaînée si la liste est initialement VIDE (*head == NULL) ? (Choix unique)

        Score: 0.0

                Il faut affecter *head = new et s'assurer de ne pas déréférencer un pointeur NULL pour mettre à jour prev

                Il faut refuser l'ajout et retourner NULL

                Il faut appeler realloc sur head

                Aucune, le code pour une liste non vide fonctionne sans modification

              I don't know

      21. Que calcule la fonction sum_dlistint(dlistint_t *head) si la liste passée en paramètre est NULL ? (Choix unique)

        Score: 0.0

                Elle retourne -1

                Elle retourne 0

                Elle provoque un Segmentation Fault

                Elle retourne la taille de la structure

              I don't know

      22. Si node est un nœud situé au milieu d'une liste doublement chaînée, à quoi équivaut l'expression node->next->prev ? (Choix unique)

        Score: 1.0

                Au nœud suivant

                Au nœud précédent le nœud courant

                Au nœud node lui-même

                Au pointeur head

              I don't know

      23. Qu'est-ce qu'une fonction de hachage (hash function) ? (Choix unique)

        Score: 1.0

                Une fonction qui crypte un fichier de manière irréversible

                Une fonction qui transforme une clé (ex: une chaîne de caractères) en un nombre entier

                Une fonction qui trie un tableau par ordre alphabétique

                Une fonction qui libère la mémoire d'une structure

              I don't know

      24. Dans une table de hachage, qu'appelle-t-on une "collision" ?

        Score: 1.0

                Deux clés différentes qui produisent le même index dans le tableau de la table de hachage

                Une erreur de compilation due à un doublon de variable globale

                Tenter d'insérer une clé vide ""

                Une fuite mémoire détectée par Valgrind

              I don't know

      25. Comment la méthode du "Chaining" (chaînage) gère-t-elle les collisions dans le projet hash_tables ? (Choix unique)

        Score: 1.0

                En écrasant l'ancienne valeur par la nouvelle

                En cherchant la prochaine case vide dans le tableau (Open Addressing)

                En stockant une liste chaînée à chaque index du tableau

                En doublant la taille du tableau automatiquement

              I don't know

      26. Examinez les structures fournies dans le projet :

typedef struct hash_node_s
{
     char *key;
     char *value;
     struct hash_node_s *next;
} hash_node_t;

typedef struct hash_table_s
{
     unsigned long int size;
     hash_node_t **array;
} hash_table_t;

Que représente le champ array dans hash_table_t ? (Choix unique)

        Score: 0.5

                Un tableau de chaînes de caractères

                Un tableau de pointeurs vers des nœuds de type hash_node_t

                Un pointeur vers un entier

                Une matrice 2D d'entiers

              I don't know

      27. Comment calcule-t-on l'index où doit être stockée une clé key pour une table de taille size ? (Choix unique)

        Score: 0.5

                index = hash_djb2(key) % size;

                index = hash_djb2(key) / size;

                index = sizeof(key) * size;

                index = strlen(key);

              I don't know

      28. Lors de l'insertion d'un élément avec hash_table_set(ht, key, value), que devez-vous faire si la clé key existe DÉJÀ dans la table de hachage ? (Choix unique)

        Score: 0.5

                Rejeter la nouvelle valeur et retourner 0

                Mettre à jour la valeur associée à cette clé et libérer l'ancienne valeur

                Créer un second nœud avec la même clé dans la liste chaînée

                Supprimer toute la table de hachage

              I don't know

      29. Lors d'une collision (nouvelle clé ayant le même index qu'une clé existante différente), où le plus souvent insert-on le nouveau nœud dans la liste chaînée ?

        Score: 0.5

                À la fin de la liste chaînée

                Au début de la liste chaînée

                Au milieu de la liste chaînée

                Dans un second tableau de secours

              I don't know

      30. En C, le champ key d'un nœud hash_node_t peut-il être une chaîne vide "" ? (Choix unique)

        Score: 0.5

                Oui

                Non

              I don't know

      31. Quel est le principal avantage d'une table de hachage bien dimensionnée par rapport à une liste chaînée classique ? (Choix unique)

        Score: 1.0

                Elle consomme beaucoup moins de mémoire RAM

                La recherche d'un élément se fait en moyenne en temps constant O(1) au lieu de O(n)

                Elle garantit que les éléments sont toujours triés par ordre alphabétique

                Elle ne nécessite pas d'allocation dynamique avec malloc

              I don't know

      32. Lors du nettoyage complet d'une table de hachage avec hash_table_delete(ht), quelles étapes de libération mémoire sont nécessaires ? (Choix multiple)

        Score: 0.5

                Pour chaque nœud de chaque liste : libérer key, libérer value, puis libérer le nœud hash_node_t

                Libérer le tableau de pointeurs array

                Libérer la structure de la table ht

                Utiliser free(ht->size)

              I don't know