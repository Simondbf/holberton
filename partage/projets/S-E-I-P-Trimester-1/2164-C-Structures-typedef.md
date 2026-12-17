Project: C - Structures, typedef
https://intranet.hbtn.io/projects/2164

Description
          Quiz

    ![50af78a28a081e809856d4cdbde2d7ca9d4aa93d.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2026/2/c1fd3eaab072576392e5842c090cadc8b4be7dd3.jpg?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4MYA5JM5DUTZGMZG%2F20261217%2Feu-west-3%2Fs3%2Faws4_request&X-Amz-Date=20261217T103457Z&X-Amz-Expires=345600&X-Amz-SignedHeaders=host&X-Amz-Signature=38de63c55d4cacbf3cea9802dcaf98acb3857efe86e6205398c7dc4dadf5f152)

## Resources

**Read or watch**:

- [0x0d. Structures.pdf](../../ressources-intranet/b64d558ec75c.pdf)
- [struct (C programming language)](https://en.wikipedia.org/wiki/Struct_(C_programming_language))
- [Documentation: structures](https://github.com/hs-hq/Betty/wiki/Documentation:-Data-structures)
- [0x0d. Typedef and structures.pdf](../../ressources-intranet/82a207baf8ab.pdf)
- [typedef](https://publications.gbdirect.co.uk//c_book/chapter8/typedef.html)
- **Programming in C** by Stephen Kochan - *Chapter 8, Working with Structures p163-189*
- [The Lost Art of C Structure Packing](http://www.catb.org/esr/structure-packing/) (*Advanced - not mandatory*)

## Learning Objectives

At the end of this project, you are expected to be able to [explain to anyone](https://fs.blog/feynman-learning-technique/), __without the help of Google__:

### General

- What are structures, when, why and how to use them
- How to use `typedef`

## Requirements

### General

- Allowed editors: `vi`, `vim`, `emacs`
- All your files will be compiled on Ubuntu 20.04 LTS using `gcc`, using the options `-Wall -Werror -Wextra -pedantic -std=gnu89`
- All your files should end with a new line
- A `README.md` file, at the root of the folder of the project is mandatory
- Your code should use the `Betty` style. It will be checked using [betty-style.pl](https://github.com/hs-hq/Betty/blob/master/betty-style.pl) and [betty-doc.pl](https://github.com/hs-hq/Betty/blob/master/betty-doc.pl)
- You are not allowed to use global variables
- No more than 5 functions per file
- The only C standard library functions allowed are `printf`, `malloc`, `free` and `exit`.
- In the following examples, the `main.c` files are shown as examples. You can use them to test your functions, but you don't have to push them to your repo (if you do we won't take them into account). We will use our own `main.c` files at compilation. Our `main.c` files might be different from the one shown in the examples
- Don't forget to push your header file
- All your header files should be include guarded

          Great!
          You've completed the quiz successfully! Keep going!

        Question #0

    You should write documentation for all the structures you create

  True

  I'll do it 5 minutes before the deadline when I try Betty on my header file

  As soon as I write my structure.

        Question #1

    The general syntax for a struct declaration in C is:

struct tag_name {
   type member1;
   type member2;
   /* declare as many members as desired, but the entire structure size must be known to the compiler. */
};

  True

  False

  Maybe

        Question #2

    Those two codes do the same thing:

typedef struct point point;
struct point {
   int    x;
   int    y;
};
point p = {1, 2};

typedef struct point point;
struct point {
   int    x;
   int    y;
};
point p = { .y = 2, .x = 1 };

  True

  False: the second does not compile

  False: the members of the structures will not have the same values

        Question #3

    Given this code:

struct point {
   int x;
   int y;
};
struct point my_point = { 3, 7 };
struct point *p = &my_point;

To set the member y of my variable my_point to 98, I can do (select all valid answers):

  my_point.y = 98;

  my_point->y = 98;

  p.y = 98;

  (*p).y = 98;

  p->y = 98;

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Poppy
                  A dog is the only thing on earth that loves you more than you love yourself
                  A dog will teach you unconditional love. If you can have that in your life, things won't be too bad
                  Outside of a dog, a book is a man's best friend. Inside of a dog it's too dark to read
                  A door is what a dog is perpetually on the wrong side of
                  How many legs does a dog have if you call his tail a leg? Four. Saying that a tail is a leg doesn't make it a leg

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Poppy

    ![3b534d73d79949ef8b7535d462014518256953f2.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2026/2/0bc92fd53fc819bfeb6592c25e480fcba3086a2f.jpg?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4MYA5JM5DUTZGMZG%2F20261217%2Feu-west-3%2Fs3%2Faws4_request&X-Amz-Date=20261217T103457Z&X-Amz-Expires=345600&X-Amz-SignedHeaders=host&X-Amz-Signature=5cc5d8690ddbcab0d976b2e5f646ef224e8719e0da6c6f6c1687251d452b3682)

Define a new type `struct dog` with the following elements:

- `name`, type = `char *`
- `age`, type = `float`
- `owner`, type = `char *`

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 0-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	struct dog my_dog;

	my_dog.name = "Poppy";
	my_dog.age = 3.5;
	my_dog.owner = "Bob";
	printf("My name is %s, and I am %.1f :) - Woof!\n", my_dog.name, my_dog.age);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 0-main.c -o a
julien@ubuntu:~/0x0d. structures, typedef$ ./a
My name is Poppy, and I am 3.5 :) - Woof!
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: dog.h

      Score of the task

              7

            /7

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                0. Poppy

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "0. Poppy"

    ×Recommended Sandboxes

      1. A dog is the only thing on earth that loves you more than you love yourself

    Write a function that initialize a variable of type `struct dog`

- Prototype: `void init_dog(struct dog *d, char *name, float age, char *owner);`

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 1-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	struct dog my_dog;

	init_dog(&my_dog, "Poppy", 3.5, "Bob");
	printf("My name is %s, and I am %.1f :) - Woof!\n", my_dog.name, my_dog.age);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 1-main.c 1-init_dog.c -o b
julien@ubuntu:~/0x0d. structures, typedef$ ./b
My name is Poppy, and I am 3.5 :) - Woof!
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: 1-init_dog.c

      Score of the task

              7

            /7

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                1. A dog is the only thing on earth that loves you more than you love yourself

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "1. A dog is the only thing on earth that loves you more than you love yourself"

    ×Recommended Sandboxes

      2. A dog will teach you unconditional love. If you can have that in your life, things won't be too bad

    ![133059444_191705449326844_5921640612658819686_n.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2021/3/bb940d2ab10c3a4740f3c154cb980133e65e438e.jpg%20%7C%20width%3A%20450px?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4MYA5JM5DUTZGMZG%2F20261217%2Feu-west-3%2Fs3%2Faws4_request&X-Amz-Date=20261217T103457Z&X-Amz-Expires=345600&X-Amz-SignedHeaders=host&X-Amz-Signature=c2f139ca470f7d0e0da5ab992c55c737eb7e8e4e0848a00111957821b4999945)

Write a function that prints a `struct dog`

- Prototype: `void print_dog(struct dog *d);`
- Format: see example bellow
- You are allowed to use the standard library
- If an element of `d` is `NULL`, print `(nil)` instead of this element. (if `name` is `NULL`, print `Name: (nil)`)
- If `d` is `NULL` print nothing.

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 2-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	struct dog my_dog;

	my_dog.name = "Poppy";
	my_dog.age = 3.5;
	my_dog.owner = "Bob";
	print_dog(&my_dog);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 2-main.c 2-print_dog.c -o c
julien@ubuntu:~/0x0d. structures, typedef$ ./c
Name: Poppy
Age: 3.500000
Owner: Bob
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: 2-print_dog.c

      Score of the task

              6

            /6

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                2. A dog will teach you unconditional love. If you can have that in your life, things won't be too bad

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "2. A dog will teach you unconditional love. If you can have that in your life, things won't be too bad"

    ×Recommended Sandboxes

      3. Outside of a dog, a book is a man's best friend. Inside of a dog it's too dark to read

    ![102883349_626931557904559_2916639952737765343_n.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2021/3/9ef84b3fd1636992602868e45d3062719326de0e.jpg)

Define a new type `dog_t` as a new name for the type `struct dog`.

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 3-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	dog_t my_dog;

	my_dog.name = "Poppy";
	my_dog.age = 3.5;
	my_dog.owner = "Bob";
	printf("My name is %s, and I am %.1f :) - Woof!\n", my_dog.name, my_dog.age);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 3-main.c -o d
julien@ubuntu:~/0x0d. structures, typedef$ ./d
My name is Poppy, and I am 3.5 :) - Woof!
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: dog.h

      Score of the task

              7

            /7

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                3. Outside of a dog, a book is a man's best friend. Inside of a dog it's too dark to read

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "3. Outside of a dog, a book is a man's best friend. Inside of a dog it's too dark to read"

    ×Recommended Sandboxes

      4. A door is what a dog is perpetually on the wrong side of

    ![67389591_122832152350027_6797662334469847835_n.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2021/3/8c1e394774fb8d25e0bbbb73a75ebc7de0c80745.jpg?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4MYA5JM5DUTZGMZG%2F20261217%2Feu-west-3%2Fs3%2Faws4_request&X-Amz-Date=20261217T103457Z&X-Amz-Expires=345600&X-Amz-SignedHeaders=host&X-Amz-Signature=71b2954a48e42f2a7c3b5a0d831201b7677e5083e90640023b707599ff4bf645)

Write a function that creates a new dog.

- Prototype: `dog_t *new_dog(char *name, float age, char *owner);`
- You have to store a copy of `name` and `owner`
- Return `NULL` if the function fails

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 4-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	dog_t *my_dog;

	my_dog = new_dog("Poppy", 3.5, "Bob");
	printf("My name is %s, and I am %.1f :) - Woof!\n", my_dog->name, my_dog->age);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 4-main.c 4-new_dog.c -o e
julien@ubuntu:~/0x0d. structures, typedef$ ./e
My name is Poppy, and I am 3.5 :) - Woof!
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: 4-new_dog.c

      Score of the task

              9

            /9

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                4. A door is what a dog is perpetually on the wrong side of

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "4. A door is what a dog is perpetually on the wrong side of"

    ×Recommended Sandboxes

      5. How many legs does a dog have if you call his tail a leg? Four. Saying that a tail is a leg doesn't make it a leg

    ![27880293_1138002236334999_8963123372636504064_n.jpg](https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/medias/2021/3/683112dbdd805c36a9b366cede0653dd80da5ec3.jpg?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4MYA5JM5DUTZGMZG%2F20261217%2Feu-west-3%2Fs3%2Faws4_request&X-Amz-Date=20261217T103457Z&X-Amz-Expires=345600&X-Amz-SignedHeaders=host&X-Amz-Signature=23d0703bc85e5725d677b7e7bcdc7a2d64ccb2bfdb5cfcddb0092140b11c93c5)

Write a function that frees dogs.

- Prototype: `void free_dog(dog_t *d);`

```
julien@ubuntu:~/0x0d. structures, typedef$ cat 5-main.c
#include <stdio.h>
#include "dog.h"

/**
 * main - check the code
 *
 * Return: Always 0.
 */
int main(void)
{
	dog_t *my_dog;

	my_dog = new_dog("Poppy", 3.5, "Bob");
	printf("My name is %s, and I am %.1f :) - Woof!\n", my_dog->name, my_dog->age);
	free_dog(my_dog);
	return (0);
}
julien@ubuntu:~/0x0d. structures, typedef$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 5-main.c 5-free_dog.c 4-new_dog.c -o f
julien@ubuntu:~/0x0d. structures, typedef$ valgrind ./f
==22840== Memcheck, a memory error detector
==22840== Copyright (C) 2002-2015, and GNU GPL'd, by Julian Seward et al.
==22840== Using Valgrind-3.11.0 and LibVEX; rerun with -h for copyright info
==22840== Command: ./f
==22840==
My name is Poppy, and I am 3.5 :) - Woof!
==22840==
==22840== HEAP SUMMARY:
==22840==     in use at exit: 0 bytes in 0 blocks
==22840==   total heap usage: 4 allocs, 4 frees, 1,059 bytes allocated
==22840==
==22840== All heap blocks were freed -- no leaks are possible
==22840==
==22840== For counts of detected and suppressed errors, rerun with: -v
==22840== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
julien@ubuntu:~/0x0d. structures, typedef$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: structures_typedef
            File: 5-free_dog.c

      Score of the task

              8

            /8

              pts

              100.0%

               0 correction requests

      My GitHub

       Connect GitHub

        Connect as:

        Disconnect

      Repository

        Select a repository…

      Folder (optional)

               Run the correction

               Get a sandbox

               QA Review

                ×
                5. How many legs does a dog have if you call his tail a leg? Four. Saying that a tail is a leg doesn't make it a leg

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "5. How many legs does a dog have if you call his tail a leg? Four. Saying that a tail is a leg doesn't make it a leg"

    ×Recommended Sandboxes

            Tasks list

                  0

                  1

                  2

                  3

                  4

                  5

            Task 0 of 5

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Poppy

                  7/7

              1. A dog is the only thing on earth that loves you more than you love yourself

                  7/7

              2. A dog will teach you unconditional love. If you can have that in your life, things won't be too bad

                  6/6

              3. Outside of a dog, a book is a man's best friend. Inside of a dog it's too dark to read

                  7/7

              4. A door is what a dog is perpetually on the wrong side of

                  9/9

              5. How many legs does a dog have if you call his tail a leg? Four. Saying that a tail is a leg doesn't make it a leg

                  8/8

        ×Recommended User container