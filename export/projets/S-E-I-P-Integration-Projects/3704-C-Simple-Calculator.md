Project: C - Simple Calculator
https://intranet.hbtn.io/projects/3704

### Introduction and Context

In this project you will build a terminal-based interactive calculator using the C programming language.

The objective is not to build a complex calculator, but to build a complete program: one that compiles cleanly, runs in a loop, performs correct calculations, and follows a defined interaction contract.

Until now, most exercises focused on isolated concepts (loops, conditionals, functions). This project combines those concepts into a single program that a real user can run.

A central part of this project is learning how input works in C. You will need to research how scanf behaves and understand its limitations. Some input cases are intentionally out of scope for the mandatory tasks and are addressed only in an optional advanced task.

> This project is meant to help you evaluate your current level of autonomy and maturity as a programmer. If something feels harder than expected, that is a useful signal — not a problem.

---

### Learning Objectives

By completing this project, you will be able to:

* Design a small but complete C program from requirements.
* Build a menu-driven application using loops and conditionals.
* Structure code using functions to avoid duplication.
* Implement arithmetic operations using basic language operators.
* Read user input with `scanf`.
* Handle important edge cases such as division by zero.
* Produce C code that compiles with strict compiler settings and no warnings.

---

### Project Expectations

* You are given **requirements and observable behaviors**, not step-by-step instructions.
* You are expected to **research how input works in C** and apply that knowledge.
* You must implement the program incrementally, keeping it working at every step.

This project is intentionally open in implementation. Different correct solutions are possible.

---

### Rules and Constraints (Read Carefully)

* You must **not copy code** from other students, repositories, or tutorials.
* You must **not use AI tools** to generate or modify code.
* Only standard C libraries are allowed. (e.g., `stdio.h`, `stdlib.h`, `string.h`, `ctype.h`)
* **Not allowed:** `math.h` or any external libraries
* The program must compile using strict compiler flags with **zero warnings**.
* All user input must be read using `scanf`.
* You are expected to read integer menu options and numeric operands.
* Arithmetic operations must be implemented using basic operators (`+`, `-`, `*`, `/`).

Breaking these rules defeats the purpose of the project and will invalidate the learning outcome.

---

#### Important Scope Limitation — Input Validation

For the mandatory part of this project, **you are only required to validate**:

- that the menu option is an integer, and
- that the integer value is within the valid menu range.

You are not required to handle non-numeric input (for example: x, hello, 1abc).
If the user enters non-numeric input, your program may fail (for example, by looping indefinitely or behaving unexpectedly). This is intentional and accepted at this stage.

Handling non-numeric input robustly is addressed in an optional advanced task.

---

### Deliverables

* `calculator.c`
* `README.md` including:

  * compile command (exact flags)
  * run instructions
  * supported operations
  * numeric behavior (integer vs decimal)
  * known limitations (if any)

---

### Evaluation Criteria

This project is evaluated primarily on **correctness and discipline**, not on extra features.

The final automated check is simple and strict:

* Your code must compile successfully with the required compiler flags and produce **no warnings**.

```bash
gcc -Wall -Werror -Wextra -pedantic -std=gnu89 calculator.c -o calculator
```

Program behavior and structure will be reviewed manually.

---

### Academic Integrity

- You must not copy code from other students or public sources.
- You must not use AI tools to generate or modify code.
- Violating these rules defeats the purpose of the project.

---

### What This Project Is (and Is Not)

**This project is:**

* A checkpoint of your current programming maturity
* An opportunity to practice building a complete program
* A controlled environment to struggle with input handling

**This project is not:**

* A speed challenge
* A test of how many features you can add
* A place to optimize or be clever

Keep the scope small. Focus on correctness, clarity, and control over your program.

---

### Final Note

If you finish this project quickly but cannot explain how your input handling works or why your program survives invalid input, then the project has not done its job.

If you finish it more slowly but understand every part of it, then it has.

Take the time.

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Setup + Skeleton Program
                  Menu Loop + Choice Validation
                  Addition
                  Subtraction
                  Multiplication
                  Division
                  Invalid Input Recovery

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Setup + Skeleton Program

    ### Objective

Ensure the program compiles and runs.

### Requirements

* Print a welcome line.
* Display a menu.
* Allow quitting with option `0`.

### Expected Outcome (example)

```
Simple Calculator
1) Add
2) Subtract
3) Multiply
4) Divide
0) Quit
Choice: 0
Bye!
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                0. Setup + Skeleton Program

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "0. Setup + Skeleton Program"

    ×Recommended Sandboxes

      1. Menu Loop + Choice Validation

    ### Objective

Repeat the menu until quit and reject invalid choices.

### Requirements

* The menu must loop.
* If the user enters a number not in the menu, print:

  ```
  Invalid choice
  ```
* On quitting, print:

  ```
  Bye!
  ```

### Expected Outcome

```
Choice: 9
Invalid choice
Choice: 0
Bye!
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                1. Menu Loop + Choice Validation

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "1. Menu Loop + Choice Validation"

    ×Recommended Sandboxes

      2. Addition

    ### Objective

Implement addition end-to-end.

### Requirements

* On choice `1`:

  * Prompt for `A:` and `B:`
  * Compute `A + B`
  * Print:

    ```
    Result: <value>
    ```

### Expected Outcome

```
Choice: 1
A: 10
B: 25
Result: 35
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                2. Addition

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "2. Addition"

    ×Recommended Sandboxes

      3. Subtraction

    ### Objective

Implement subtraction.

### Requirements

* On choice `2`, compute `A - B` and print the result.

### Expected Outcome

```
Choice: 2
A: 10
B: 25
Result: -15
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                3. Subtraction

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "3. Subtraction"

    ×Recommended Sandboxes

      4. Multiplication

    ### Objective

Implement multiplication.

### Requirements

* On choice `3`, compute `A * B`.

### Expected Outcome

```
Choice: 3
A: 7
B: 6
Result: 42
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                4. Multiplication

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "4. Multiplication"

    ×Recommended Sandboxes

      5. Division

    ### Objective

Implement division safely.

### Requirements

* On choice `4`:

  * If `B == 0`, print exactly:

    ```
    Error: division by zero
    ```
  * Otherwise print the division result.

### Expected Outcome

Division by zero:

```
Choice: 4
A: 10
B: 0
Error: division by zero
```

Normal division (example):

```
Choice: 4
A: 10
B: 4
Result: 2.5
```

> You must decide whether the calculator uses integers or decimals. The behavior must be consistent and documented.

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              1

            /1

              pt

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
                5. Division

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "5. Division"

    ×Recommended Sandboxes

      6. Invalid Input Recovery

              #advanced

    ### Objective

Make the program robust when the user enters non-numeric input.

### Description

By default, your program may fail if the user enters non-numeric input because scanf does not consume invalid tokens automatically.

As an optional challenge:

- Research what remains in stdin when scanf fails.
- Implement a strategy to discard invalid input.
- Ensure the program does not loop indefinitely on the same invalid token.

Rules

- This task is optional.
- It does not affect project completion.
- Do not add new libraries.
- Compilation flags remain unchanged.

### Expected Outcome (example)

```
Choice: x
Invalid choice
Choice: 1
A: hello
Invalid number
A: 5
B: 2
Result: 7
```

        Repo:

          GitHub repository: holbertonschool-low_level_programming
            Directory: simple-calculator
            File: calculator.c

      Score of the task

              0

            /1

              pt

              0.0%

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
                6. Invalid Input Recovery

                        Commit used:

                            User:  ---
                            URL: Click here
                            ID: ---
                            Author: ---
                            Subject: ---
                            Date: ---

        ×
        Students who are done with "6. Invalid Input Recovery"

    ×Recommended Sandboxes

            Tasks list

                  0

                  1

                  2

                  3

                  4

                  5

                  6

            Task 6 of 6

                          Next project

                            Next project

          Tasks list

              0. Setup + Skeleton Program

                  1/1

              1. Menu Loop + Choice Validation

                  1/1

              2. Addition

                  1/1

              3. Subtraction

                  1/1

              4. Multiplication

                  1/1

              5. Division

                  1/1

              6. Invalid Input Recovery

                  Advanced

                  0/1

        ×Recommended User container