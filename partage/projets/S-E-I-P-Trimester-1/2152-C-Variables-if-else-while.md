Project: C - Variables, if, else, while
https://intranet.hbtn.io/projects/2152

Description
          Quiz

    ## Resources

**Read or watch**:

- [Everything you need to know to start with C.pdf](/rltoken/ctLjDfYH3-AZJ7a-gzljCw) (*You do not have to learn everything in there yet, but make sure you read it entirely first and make sure you understand the slides: “comments”, “Data types | Integer types”, “Declaration”, “Characters”, “Arithmetic operators”, “Variables assignments”, “Comparisons”, “Logical operators”, “if, if...else”, “while loops”.*)
- [Keywords and identifiers](/rltoken/CJPUuNKHthtvZgImtEVvXA)
- [integers](/rltoken/L62RbK4buoJpukZpGiYo4w)
- [Arithmetic Operators in C](/rltoken/WYLsq9-VLs8EkYxZepIdcg)
- [If statements in C](/rltoken/yuTsh0MB6AzC2L43xX9mJQ)
- [if...else statement](/rltoken/4V25mIXrXwCPCw5N6l9h8A)
- [Relational operators](/rltoken/MVF9PuY_IAVw5fh79b6lww)
- [Logical operators](/rltoken/FWFfWbTY_2dNvMDVDp4NSA)
- [while loop in C](/rltoken/FxPxfoKS2AVjvrSGQQKY0g)
- [While loop](/rltoken/zqJKmSFQD8nlNSDnGcU7AQ)

**man or help**:

- `ascii` (*You do not need to learn about `scanf`, `getc`, `getchar`, `EOF`, `EXIT_SUCCESS`, `time`, `rand`, `srand`, `RAND_MAX`, `for` loops, `do...while` loops, functions.*)

## Learning Objectives

At the end of this project, you are expected to be able to [explain to anyone](/rltoken/2MDVpEgecd4TWdKdtPeLpA), __without the help of Google__:

### General

- What are the arithmetic operators and how to use them
- What are the logical operators (sometimes called boolean operators) and how to use them
- What the the relational operators and how to use them
- What values are considered TRUE and FALSE in C
- What are the boolean operators and how to use them
- How to use the `if`, `if ... else` statements
- How to use comments
- How to declare variables of types `char`, `int`, `unsigned int`
- How to assign values to variables
- How to print the values of variables of type `char`, `int`, `unsigned int` with `printf`
- How to use the `while` loop
- How to use variables with the `while` loop
- How to print variables using `printf`
- What is the `ASCII` character set
- What are the purpose of the `gcc` flags `-m32` and `-m64`

## Requirements

### General

- Allowed editors: `vi`, `vim`, `emacs`
- All your files will be compiled on Ubuntu 20.04 LTS using `gcc`, using the options `-Wall -Werror -Wextra -pedantic -std=gnu89`
- All your files should end with a new line
- A `README.md` file, at the root of the folder of the project
- There should be no errors and no warnings during compilation
- You are not allowed to use `system`
- Your code should use the `Betty` style. It will be checked using [betty-style.pl](https://github.com/hs-hq/Betty/blob/master/betty-style.pl) and [betty-doc.pl](https://github.com/hs-hq/Betty/blob/master/betty-doc.pl)

          Great!
          You've completed the quiz successfully! Keep going!

        Question #0

    What is the size of the unsigned int data type?

  1 byte

  2 bytes

  4 bytes

  8 bytes

        Question #1

    What is the size of the char data type?

  1 byte

  2 bytes

  4 bytes

  8 bytes

        Question #2

    What is the size of the float data type?

  1 byte

  2 bytes

  4 bytes

  8 bytes

        Question #3

    Which of the following are valid if statements in ANSI C and Betty-compliant? (Considering a and b two variables of type int)

Please select all correct answers

  if a > b
{
  return (a);
}

  if (a > b)
{
  return (a);
}

  if {a > b}
(
  return {a};
)

  if ((((((a > b))))))
{
  return (a);
}

  if (a > b)
  return (a);

        Question #4

    Which of the following are valid for statements in ANSI C and Betty-compliant? (Considering a and b two variables of type int)

Please select all correct answers

  for (a = 0; a < b; a++)
{
    printf("%d\n", a);
}

  for (a = 0; a < b; a++)
    printf("%d\n", a);

  for (int a = 0; a < b; a++)
{
    printf("%d\n", a);
}

  a = 0;
for (a < b;;)
{
    printf("%d\n", a++);
}

  a = 0;
for (; a < b;)
{
    printf("%d\n", a++);
}

        Question #5

    Which of the following are valid while or do/while statements in ANSI C and Betty-compliant? (Considering a and b two variables of type int)

Please select all correct answers

  while (a = 0; a < b; a++)
{
    printf("%d\n", a);
}

  a = 0;
while (a < b)
{
    printf("%d\n", a);
    a++;
}

  a = 0;
do {
    printf("%d\n", a);
    a++;
} while (a < b);

  a = 0;
while (a < b)
    printf("%d\n", a++);

  a = 0;
while (a < b)
(
    printf("%d\n", a);
    a++;
)

  a = 0;
do while (a < b)
{
    printf("%d\n", a);
    a++;
}

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Positive anything is better than negative nothing
                  The last digit
                  I sometimes suffer from insomnia. And when I can't fall asleep, I play what I call the alphabet game
                  alphABET
                  When I was having that alphabet soup, I never thought that it would pay off
                  Numbers
                  Numberz
                  Smile in the mirror
                  Hexadecimal
                  Patience, persistence and perspiration make an unbeatable combination for success

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Positive anything is better than negative nothing

    This program will assign a random number to the variable `n` each time it is executed. Complete the source code in order to print whether the number stored in the variable `n` is positive or negative.

- You can find the source code [here](/rltoken/ien80EnyS6QncYliqMBsqQ)
- The variable `n` will store a different value every time you will run this program
- You don't have to understand what `rand`, `srand`, `RAND_MAX` do. Please do not touch this code
- The output of the program should be:
  - The number, followed by
      - if the number is greater than 0: ` is positive`
      - if the number is 0: ` is zero`
      - if the number is less than 0: ` is negative`
 - followed by a new line

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 0-positive_or_negative.c -o 0-positive_or_negative
julien@ubuntu:~/$ ./0-positive_or_negative
-520693284 is negative
julien@ubuntu:~/$ ./0-positive_or_negative
-973398895 is negative
julien@ubuntu:~/$ ./0-positive_or_negative
-199220452 is negative
julien@ubuntu:~/$ ./0-positive_or_negative
561319348 is positive
julien@ubuntu:~/$ ./0-positive_or_negative
561319348 is positive
julien@ubuntu:~/$ ./0-positive_or_negative
266853958 is positive
julien@ubuntu:~/$ ./0-positive_or_negative
-48147767 is negative
julien@ubuntu:~/$ ./0-positive_or_negative
0 is zero
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 0-positive_or_negative.c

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
                0. Positive anything is better than negative nothing

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "0. Positive anything is better than negative nothing"

    ×Recommended Sandboxes

      1. The last digit

    This program will assign a random number to the variable `n` each time it is executed. Complete the source code in order to print the last digit of the number stored in the variable `n`.

- You can find the source code [here](/rltoken/kycB6GKdmgEgH-rX0mwD9g)
- The variable `n` will store a different value every time you run this program
- You don't have to understand what `rand`, `srand`, and `RAND_MAX` do. Please do not touch this code
- The output of the program should be:
  - The string `Last digit of `, followed by
  - `n`, followed by
  - the string ` is `, followed by
      - if the last digit of `n` is greater than 5: the string `  and is greater than 5`
      - if the last digit of `n` is 0: the string ` and is 0`
      - if the last digit of `n` is less than 6 and not 0: the string `  and is less than 6 and not 0`
  - followed by a new line

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 1-last_digit.c -o 1-last_digit
julien@ubuntu:~/$ ./1-last_digit
Last digit of 629438752 is 2 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -748255693 is -3 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -1052791662 is -2 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -284805734 is -4 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -284805734 is -4 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of 491506926 is 6 and is greater than 5
julien@ubuntu:~/$ ./1-last_digit
Last digit of 954249937 is 7 and is greater than 5
julien@ubuntu:~/$ ./1-last_digit
Last digit of 652334952 is 2 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -729688197 is -7 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of -729688197 is -7 and is less than 6 and not 0
julien@ubuntu:~/$ ./1-last_digit
Last digit of 45528266 is 6 and is greater than 5
julien@ubuntu:~/$ ./1-last_digit
Last digit of 45528266 is 6 and is greater than 5
julien@ubuntu:~/$ ./1-last_digit
Last digit of 809065140 is 0 and is 0
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 1-last_digit.c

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
                1. The last digit

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "1. The last digit"

    ×Recommended Sandboxes

      2. I sometimes suffer from insomnia. And when I can't fall asleep, I play what I call the alphabet game

    Write a program that prints the alphabet in lowercase, followed by a new line.

- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` twice in your code

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 2-print_alphabet.c -o 2-print_alphabet
julien@ubuntu:~/$ ./2-print_alphabet
abcdefghijklmnopqrstuvwxyz
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 2-print_alphabet.c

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
                2. I sometimes suffer from insomnia. And when I can't fall asleep, I play what I call the alphabet game

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "2. I sometimes suffer from insomnia. And when I can't fall asleep, I play what I call the alphabet game"

    ×Recommended Sandboxes

      3. alphABET

    Write a program that prints the alphabet in lowercase, and then in uppercase, followed by a new line.

- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` three times in your code

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 3-print_alphabets.c -o 3-print_alphabets
julien@ubuntu:~/$ ./3-print_alphabets | cat -e
abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ$
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 3-print_alphabets.c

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
                3. alphABET

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "3. alphABET"

    ×Recommended Sandboxes

      4. When I was having that alphabet soup, I never thought that it would pay off

    Write a program that prints the alphabet in lowercase, followed by a new line.

- Print all the letters except `q` and `e`
- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` twice in your code

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 4-print_alphabt.c -o 4-print_alphabt
julien@ubuntu:~/$ ./4-print_alphabt
abcdfghijklmnoprstuvwxyz
julien@ubuntu:~/$ ./4-print_alphabt | grep [eq]
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 4-print_alphabt.c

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
                4. When I was having that alphabet soup, I never thought that it would pay off

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "4. When I was having that alphabet soup, I never thought that it would pay off"

    ×Recommended Sandboxes

      5. Numbers

    Write a program that prints all single digit numbers of base 10 starting from `0`, followed by a new line.

- All your code should be in the `main` function

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 5-print_numbers.c -o 5-print_numbers
julien@ubuntu:~/$ ./5-print_numbers
0123456789
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 5-print_numbers.c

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
                5. Numbers

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "5. Numbers"

    ×Recommended Sandboxes

      6. Numberz

    Write a program that prints all single digit numbers of base 10 starting from `0`, followed by a new line.

- You are not allowed to use any variable of type `char`
- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- You can only use `putchar` twice in your code
- All your code should be in the `main` function

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 6-print_numberz.c -o 6-print_numberz
julien@ubuntu:~/$ ./6-print_numberz
0123456789
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 6-print_numberz.c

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
                6. Numberz

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "6. Numberz"

    ×Recommended Sandboxes

      7. Smile in the mirror

    Write a program that prints the lowercase alphabet in reverse, followed by a new line.

- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` twice in your code

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 7-print_tebahpla.c -o 7-print_tebahpla
julien@ubuntu:~/$ ./7-print_tebahpla
zyxwvutsrqponmlkjihgfedcba
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 7-print_tebahpla.c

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
                7. Smile in the mirror

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "7. Smile in the mirror"

    ×Recommended Sandboxes

      8. Hexadecimal

    Write a program that prints all the numbers of base 16 in lowercase, followed by a new line.

- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` three times in your code

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 8-print_base16.c -o 8-print_base16
julien@ubuntu:~/$ ./8-print_base16
0123456789abcdef
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 8-print_base16.c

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
                8. Hexadecimal

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "8. Hexadecimal"

    ×Recommended Sandboxes

      9. Patience, persistence and perspiration make an unbeatable combination for success

    Write a program that prints all possible combinations of single-digit numbers.

- Numbers must be separated by `,`, followed by a space
- Numbers should be printed in ascending order
- You can only use the `putchar` function (every other function (`printf`, `puts`, etc...) is forbidden)
- All your code should be in the `main` function
- You can only use `putchar` four times maximum in your code
- You are not allowed to use any variable of type `char`

```
julien@ubuntu:~/$ gcc -Wall -pedantic -Werror -Wextra -std=gnu89 9-print_comb.c -o 9-print_comb
julien@ubuntu:~/$ ./9-print_comb | cat -e
0, 1, 2, 3, 4, 5, 6, 7, 8, 9$
julien@ubuntu:~/$
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: variables_if_else_while
            File: 9-print_comb.c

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
                9. Patience, persistence and perspiration make an unbeatable combination for success

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "9. Patience, persistence and perspiration make an unbeatable combination for success"

    ×Recommended Sandboxes

            Tasks list

                  0

                  1

                  2

                  3

                  4

                  5

                  6

                  7

                  8

                  9

            Task 0 of 9

      Done with the mandatory tasks? Unlock 3 advanced tasks now!

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Positive anything is better than negative nothing

                  7/7

              1. The last digit

                  7/7

              2. I sometimes suffer from insomnia. And when I can't fall asleep, I play what I call the alphabet game

                  7/7

              3. alphABET

                  7/7

              4. When I was having that alphabet soup, I never thought that it would pay off

                  7/7

              5. Numbers

                  7/7

              6. Numberz

                  7/7

              7. Smile in the mirror

                  7/7

              8. Hexadecimal

                  7/7

              9. Patience, persistence and perspiration make an unbeatable combination for success

                  7/7

        ×Recommended User container