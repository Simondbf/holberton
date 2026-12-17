Project: Introduction to Computer Systems
https://intranet.hbtn.io/projects/3676

## **Introduction and Context**

Before learning programming, Linux tools, or debugging techniques, it’s essential to understand how a computer actually works.
This project gives you a practical introduction to the fundamentals of computer systems:

* How data is represented (binary, hex, ASCII, bitmaps)
* How the CPU executes instructions
* How the operating system manages files and processes
* How the same bytes can have different meanings depending on context

Through a series of small, hands-on tasks, you will explore the inner workings of computer systems using precise, deterministic outputs that can be automatically checked.

This foundation will make the upcoming modules on Linux and C programming far easier and more intuitive.

---

## **Learning Objectives**

After completing this project, you will be able to:

- Explain the Von Neumann architecture.
- Identify CPU, memory, input/output, and how data flows inside a computer.
- Describe the fetch–decode–execute cycle.
- Simulate simple instruction execution and small branching programs.
- Understand programs versus processes.
- Convert between decimal, binary, and hexadecimal.
- Interpret ASCII and encode characters.
- Understand context-dependent interpretation of bytes.
- Classify OS responsibilities: processes, memory, filesystem, devices, UI.
- Resolve absolute and relative filesystem paths.
- Describe the full lifecycle of launching a program.

---

## **Resources**

* Crash Course Computer Science — “Early Computing”
  [https://www.youtube.com/watch?v=O5nskjZ_GoI](https://www.youtube.com/watch?v=O5nskjZ_GoI)
* CPU Architecture Explained
  [https://www.youtube.com/watch?v=GtVDTp826DE](https://www.youtube.com/watch?v=GtVDTp826DE)
* Crash Course Computer Science — “Instructions & Programs”
  [https://www.youtube.com/watch?v=zltgXvg6r3k](https://www.youtube.com/watch?v=zltgXvg6r3k)
* Binary Numbers
  [https://www.tutorialspoint.com/binary-number-system](https://www.tutorialspoint.com/binary-number-system)
* Hexadecimal Numbers
  [https://www.tutorialspoint.com/hexadecimal-number-system](https://www.tutorialspoint.com/hexadecimal-number-system)
* The Complete ASCII Table
  [https://www.asciitable.com](https://www.asciitable.com/)
* “What is ASCII?”
  [https://www.computerhope.com/jargon/a/ascii.htm](https://www.computerhope.com/jargon/a/ascii.htm)
* “Bitmap Graphics Explained”
  [https://www.computerhope.com/jargon/b/bitmap.htm](https://www.computerhope.com/jargon/b/bitmap.htm)
* All about Bitmap Images
  [https://www.youtube.com/watch?v=2mWc3YqlM7c](https://www.youtube.com/watch?v=2mWc3YqlM7c)
* Crash Course Computer Science — “Operating Systems”
  [https://www.youtube.com/watch?v=26QPDBe-NB8](https://www.youtube.com/watch?v=26QPDBe-NB8)
* What is an operating system?
  [https://www.ibm.com/think/topics/operating-systems](https://www.ibm.com/think/topics/operating-systems)
* OS Responsibilities Overview (GeeksForGeeks)
  [https://www.geeksforgeeks.org/functions-of-operating-system/](https://www.geeksforgeeks.org/functions-of-operating-system/)
* Linux Filesystem Structure Explained (free, text-based)
  [https://linuxhandbook.com/linux-directory-structure/](https://linuxhandbook.com/linux-directory-structure/)
* Absolute vs Relative Paths
  [https://www.geeksforgeeks.org/linux-unix/absolute-relative-pathnames-unix/](https://www.geeksforgeeks.org/linux-unix/absolute-relative-pathnames-unix/)
* First-Come, First-Served (FCFS) Explained
  [https://www.geeksforgeeks.org/dsa/first-come-first-serve-cpu-scheduling-non-preemptive/](https://www.geeksforgeeks.org/dsa/first-come-first-serve-cpu-scheduling-non-preemptive/)
* Crash Course — “Operating Systems: Memory & Processes”
  [https://www.youtube.com/watch?v=26QPDBe-NB8](https://www.youtube.com/watch?v=26QPDBe-NB8)

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Von Neumann Architecture: Understanding Execution
                  CPU Cycle Simulation (Introductory, Linear Program)
                  CPU Loop Simulation (Program with Conditional Jump)
                  Binary Representation
                  Hexadecimal Representation
                  ASCII Representation
                  One File, Many Meanings — Interpreting Binary Data
                  Operating System Responsibilities and Filesystem Paths
                  Programs, Processes, and Simple CPU Scheduling
                  What Happens When You Run a Program?

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Von Neumann Architecture: Understanding Execution

    ## **Introduction and Context**

Modern computers are built around a simple but powerful model known as the **Von Neumann architecture**.
This model explains how programs run by defining:

* The core components of a computer system
* How data moves while a program is executing
* The primary responsibility of each component

Understanding this architecture is essential.
All upcoming topics in this project—CPU execution, memory behavior, files, processes—are based on this model.

In this task, you will analyze a running system and reason about **how execution actually happens**, not just what the components are called.

---

## **Scenario**

A program is already running on the computer.

An external event occurs (for example, a user action), and the program reacts, producing a visible result.

Your goal is to reason about:

* Which components are involved **during execution**
* How data moves between those components
* What each component is primarily responsible for

---

## **Objective**

Complete two conceptual quizzes that test your understanding of the Von Neumann architecture:

1. **Reconstructing the execution data flow**
2. **Identifying component responsibilities**

To succeed, you must understand the model.
Guessing or relying on superficial clues will not be sufficient.

## **What This Task Is Evaluating**

This task evaluates whether you can:

* Distinguish **memory** from **storage**
* Understand that the **CPU executes**, but does not store data permanently
* Recognize that **input and output** are about interaction, not computation
* Reason about **execution flow**, not just component definitions

---

## **Why This Task Matters**

A correct understanding of the Von Neumann architecture is the foundation for everything that follows in this project.

If this model is clear:

* CPU simulations will make sense
* Memory behavior will be intuitive
* Program vs process will be obvious

If it is not:

* Later topics will feel confusing and arbitrary

Take your time.
Reason through the system step by step.

---

## **General Instructions**

* Read the scenario carefully before answering
* Base your reasoning on how a computer works **while a program is running**
* Distinguish between:

  * execution vs persistence
  * temporary vs permanent storage
  * interaction vs computation

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Reconstruct the **execution path followed by data** inside a Von Neumann system during program execution.

* The sequence represents **runtime execution**
* Not all system components participate directly
* There is **only one valid sequence** consistent with the model

                          An event originating outside the system becomes available to the computer through Input

Step 2:
For a running program to observe and react to that event, the data must be accessible to instructions already in execution, which requires Memory

Step 3:
The active execution of instructions that operate on the available data takes place in CPU

Step 4:
The result produced by execution is transferred to Output, where it becomes observable

                        Question 2:
                          (1 point)

                          Correct

                      Identify the **primary responsibility** of each system component.

You are matching what a component is **mainly designed to do**, not secondary effects or indirect behavior.

* Each component must be matched with **exactly one** function
* Some functions may appear plausible but are not the **primary responsibility**
* Only one mapping fully matches the Von Neumann model

                          CPU:
Main responsibility → Execute instructions

Memory:
Main responsibility → Temporarily hold data and instructions while programs run

Input:
Main responsibility → Receive data from outside the system

Output:
Main responsibility → Present processed results to the user

Storage:
Main responsibility → Permanently store programs and files

        ×
        Students who are done with "0. Von Neumann Architecture: Understanding Execution"

      1. CPU Cycle Simulation (Introductory, Linear Program)

    ## Introduction and Context

In this task you will simulate the execution of a very simple program on a fictional CPU.

The purpose of this exercise is to help you understand, step by step, how a CPU:

* Fetches instructions from memory
* Updates its internal registers
* Produces a final result

You will not write any code.
Instead, you will carefully follow the execution of the program and record how the CPU state changes at each step.

This task focuses on reasoning about execution, not on syntax or programming languages.

---

## Objective

Simulate the execution of a short, linear program (no loops, no jumps) and:

* Complete an execution trace table showing how the CPU registers change at each step
* Determine the final result produced by the program

---

### Fictional CPU Model

The CPU contains the following registers:

`PC` (Program Counter)
Holds the address of the next instruction to execute.

`CIR` (Current Instruction Register)
Holds the instruction currently being executed.

`ACC` (Accumulator)
Holds the numeric value used during calculations.

Initial state:

`PC = 0`
`ACC = 0`

---

### Instruction Set

The CPU understands the following instructions.

* `LOAD X`
    * Effect: `ACC` becomes `X`
    * After execution: `PC` **increases** by 1

* `ADD X`
    * Effect: `ACC` becomes `ACC + X`
    * After execution: PC **increases** by 1

* `PRINT`
    * Effect: `ACC` does not change
    * After execution: `PC` **increases** by 1
    * The value currently in `ACC` is considered the output of the program.

---

### Program to Simulate

The program stored in memory is:

* `Address 0`: `LOAD 4`
* `Address 1`: `ADD 3`
* `Address 2`: `ADD 2`
* `Address 3`: `PRINT`

You must simulate execution starting from the initial state and continue until after the `PRINT` instruction is executed.

---

## Instructions

* Execute the program step by step
* For each instruction, determine the values of the CPU registers before and after execution
* Fill in the execution trace table
* Finally, provide the result produced by the program

Be precise.
An incorrect value in one step will affect all following steps.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Program to Simulate

The program stored in memory is:

- `Address 0`: `LOAD 4`
- `Address 1`: `ADD 3`
- `Address 2`: `ADD 2`
- `Address 3`: `PRINT`

                          CIR: LOAD 4
PC (before):  0 PC (after): 1
ACC (before):  0 ACC (after) : 4
---
CIR: ADD 3
PC (before):  1 PC (after): 2
ACC (before):  4 ACC (after) : 7
---
CIR: ADD 2
PC (before):  2 PC (after): 3
ACC (before):  7 ACC (after) : 9
---
CIR: PRINT
PC (before):  3 PC (after): 4
ACC (before):  9 ACC (after) : 9
---
Final ACC value after executing PRINT: 9

        ×
        Students who are done with "1. CPU Cycle Simulation (Introductory, Linear Program)"

      2. CPU Loop Simulation (Program with Conditional Jump)

    ## Introduction and Context

Real programs rarely run straight from start to finish.
They often repeat actions using **loops** and make decisions based on conditions.

At the CPU level, this behavior is implemented using instructions that can modify the **Program Counter (`PC`)**, allowing execution to return to earlier addresses in memory or continue forward.

In this task, you will manually simulate the execution of a simple program that includes:

* Repeated execution of instructions
* A conditional jump
* Multiple printed outputs
* A final stopping point

You will not write any code.
Instead, you will simulate execution step by step and reason about how the CPU state changes over time.

---

## Objective

Simulate the execution of a program that contains a loop and determine:

* How the CPU registers change at each step
* How many instructions are executed
* Which values are printed
* When the program stops

---

## Fictional CPU Model

The CPU contains the following registers:

* **`PC` (Program Counter)**
  Holds the address of the next instruction to execute.

* **`CIR` (Current Instruction Register)**
  Holds the instruction currently being executed.

* **`ACC` (Accumulator)**
  Holds an integer value used during execution.

### Initial State

* `PC = 0`
* `ACC = 0`

---

## Instruction Set

The CPU understands the following instructions.

* **`LOAD X`**
    * Effect: `ACC = X`
    * After execution: `PC = PC + 1`

* **`DEC`**
    * Effect: `ACC = ACC - 1`
    * After execution: `PC = PC + 1`

* **`JNZ A`** (Jump if Not Zero)
    * If `ACC != 0`, then `PC = A`
    * If `ACC == 0`, then `PC = PC + 1`
    * `ACC` does not change

* **`PRINT`**
    * `ACC` does not change
    * After execution: `PC = PC + 1`
    * The current value of `ACC` is sent to the output

* **`HALT`**
    * `ACC` does not change
    * Program execution stops immediately

---

## Program to Simulate

The program stored in memory is:

* Address `0`: `LOAD 3`
* Address `1`: `PRINT`
* Address `2`: `DEC`
* Address `3`: `JNZ 1`
* Address `4`: `HALT`

---

## Instructions

To complete this task:

* Start from the initial state (`PC = 0`, `ACC = 0`).
* Execute **one instruction at a time**.
* For each executed instruction, determine:

  * `PC` before execution
  * `PC` after execution
  * `ACC` before execution
  * `ACC` after execution
* Stop only after executing `HALT`.
* Record the values printed by the program **in the order they occur**.

Precision matters.
An incorrect value early in the simulation will affect all following steps.

> We recommend you to use an execution table to keep track of each step.

Example:

| Step | CIR    | PC (before) | PC (after) | ACC (before) | ACC (after) |
|---|---|---|---|---|---|
| 1| LOAD 3 | 0 | ... | ... | ... |
| 2 | ...  | ... | ... | ... | ... |
| ... | ... | ... | ... | ... | ... |
| ... | ...  | ... | ... | ... | ... |

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      What is the **first** value printed by the program?

                        My answers:

                                    3

                        Question 2:
                          (1 point)

                          Correct

                      What is the **last** value printed by the program before termination?

                        My answers:

                                    1

                        Question 3:
                          (1 point)

                          Correct

                      What is the instruction executed on step 6?

                        My answers:

                                    DEC

                        Question 4:
                          (1 point)

                          Correct

                      What is the value of `ACC` **after** step 1?

                        My answers:

                                    3

                        Question 5:
                          (1 point)

                          Correct

                      What is the value of `PC` **after** step 4?

                        My answers:

                                    1

                        Question 6:
                          (1 point)

                          Correct

                      What is the instruction executed on step 10?

                        My answers:

                                    JNZ 1

                        Question 7:
                          (1 point)

                          Correct

                      What is the value of `ACC` **after** executing step 9?

                        My answers:

                                    0

                        Question 8:
                          (1 point)

                          Correct

                      How many values does the program print?

                        My answers:

                                    3

        ×
        Students who are done with "2. CPU Loop Simulation (Program with Conditional Jump)"

      3. Binary Representation

    ## Introduction and Context

Computers store and process all information (numbers, text, images) using only **bits** (`0` and `1`).

To understand how computers work internally, you must understand how numbers are represented in **binary** and how those binary values relate to **decimal numbers**.

In this task, you will practice converting between decimal and binary **manually**, without using calculators or external tools.

The goal is not speed, but understanding.

---

## Learning Objective

By completing this task, you should be able to:

* Understand that binary numbers are a **sum of powers of two**
* Interpret the meaning of each bit in an **8-bit value (1 byte)**
* Convert from **decimal to binary** by reasoning about bit weights
* Convert from **binary to decimal** by interpreting active bits
* Perform these conversions step by step

---

## General Instructions

* Do **not** use calculators or conversion tools.
* Reason about each bit and its weight.
* Each exercise is evaluated **independently**.
* An exercise is considered correct **only if all its blanks are correct**.

---

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      In this block, you will work with the **binary weight** for an 8-bit value.

Each line represents a power of two, from the **most significant bit (MSB)** to the **least significant bit (LSB)**

### Binary Weights (Reference)

```
128 (MSB)
64
32
16
8
4
2
1 (LSB)
```

Each exercise provides a **target decimal value**.
You must fill in the table with `0` or `1` so that the sum of the selected weights equals the target value.

                          Target decimal value: 13

128: 0
 64: 0
 32: 0
 16: 0
  8: 1
  4: 1
  2: 0
  1: 1

                        Question 2:
                          (1 point)

                          Correct

                      In this block, you will work with the **binary weight** for an 8-bit value.

Each line represents a power of two, from the **most significant bit (MSB)** to the **least significant bit (LSB)**

### Binary Weights (Reference)

```
128 (MSB)
64
32
16
8
4
2
1 (LSB)
```

Each exercise provides a **target decimal value**.
You must fill in the table with `0` or `1` so that the sum of the selected weights equals the target value.

                          Target decimal value: 46

128: 0
 64: 0
 32: 1
 16: 0
  8: 1
  4: 1
  2: 1
  1: 0

                        Question 3:
                          (1 point)

                          Correct

                      In this block, you will work with the **binary weight** for an 8-bit value.

Each line represents a power of two, from the **most significant bit (MSB)** to the **least significant bit (LSB)**

### Binary Weights (Reference)

```
128 (MSB)
64
32
16
8
4
2
1 (LSB)
```

Each exercise provides a **target decimal value**.
You must fill in the table with `0` or `1` so that the sum of the selected weights equals the target value.

                          Target decimal value: 118

128: 0
 64: 1
 32: 1
 16: 1
  8: 0
  4: 1
  2: 1
  1: 0

                        Question 4:
                          (1 point)

                          Correct

                      In this block, you are given:

* A target **decimal value**
* A partially completed **8-bit binary number**

You must fill in the missing bits so that the binary value matches the decimal target.

                          Target decimal value: `21`

Binary (8 bits):
0 0 0 1 0 1 0 1

                        Question 5:
                          (1 point)

                          Correct

                      In this block, you are given:

* A target **decimal value**
* A partially completed **8-bit binary number**

You must fill in the missing bits so that the binary value matches the decimal target.

                          Target decimal value: `58`

Binary (8 bits):
0 0 1 1 1 0 1 0

                        Question 6:
                          (1 point)

                          Correct

                      In this block, you are given:

* A target **decimal value**
* A partially completed **8-bit binary number**

You must fill in the missing bits so that the binary value matches the decimal target.

                          Target decimal value: `122`

Binary (8 bits):
0 1 1 1 1 0 1 0

                        Question 7:
                          (1 point)

                          Correct

                      In this block, you are given a complete **8-bit binary value**.
You must determine the corresponding **decimal value**.

                          Binary value:  `00011010`

Decimal value: 26

                        Question 8:
                          (1 point)

                          Correct

                      In this block, you are given a complete **8-bit binary value**.
You must determine the corresponding **decimal value**.

                          Binary value:  `01010010`

Decimal value: 82

                        Question 9:
                          (1 point)

                          Correct

                      In this block, you are given a complete **8-bit binary value**.
You must determine the corresponding **decimal value**.

                          Binary value:  `01111001`

Decimal value: 121

        ×
        Students who are done with "3. Binary Representation"

      4. Hexadecimal Representation

    ## Introduction and Context

Although computers internally store all data using **binary** (`0` and `1`), working directly with binary values is often impractical for humans.

To make binary data easier to read and work with, computer systems frequently use **hexadecimal (base 16)** notation. Hexadecimal provides a compact and structured way to represent binary values without losing precision.

Hexadecimal is especially useful because:

* Each hexadecimal digit represents **exactly 4 bits**
* One byte (8 bits) can be represented using **two hexadecimal digits**
* Long binary values become easier to read, compare, and debug

For this reason, hexadecimal notation is commonly used in:

* Memory addresses
* Low-level debugging and machine instructions
* Binary file inspection
* Networking and communication protocols
* Color representation (for example, `#FF00AA`)

Understanding hexadecimal requires understanding how values are represented and converted between **binary**, **decimal**, and **hexadecimal**.

---

## Objective

In this task, you will practice converting numeric values between different bases:

* **Binary (base 2)**
* **Decimal (base 10)**
* **Hexadecimal (base 16)**

You will work through a series of exercises that require you to:

* Interpret binary values as numbers
* Group binary digits to form hexadecimal values
* Convert hexadecimal values back into decimal
* Reason about these conversions step by step, without using calculators or external tools

The goal of this task is to help you understand how the **same value** can be represented in different bases, and why hexadecimal is such a common representation in computer systems.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Convert the following **8-bit binary values** into **2-digit hexadecimal**:

* Hex must use uppercase letters (A–F).
* Exactly two hex digits per value (00 to FF).

                          00001010 -> 0A
11110000 -> F0
00111100  -> 3C

                        Question 2:
                          (1 point)

                          Correct

                      Convert the following **decimal values** into **2-digit hexadecimal**:

* Hex must use uppercase letters (A–F).
* Exactly two hex digits per value (00 to FF).

                          170 -> AA
204 -> CC

                        Question 3:
                          (1 point)

                          Correct

                      Convert the following **2-digit hexadecimal values** into **8-bit binary values**:

                          0A -> 00001010
1F ->  00011111

                        Question 4:
                          (1 point)

                          Correct

                      Convert the following **2-digit hexadecimal values** into **decimal**

                          3C -> 60
7E -> 126
FF -> 255

        ×
        Students who are done with "4. Hexadecimal Representation"

      5. ASCII Representation

    ## Introduction and Context

Computers do not store text as letters or symbols.
Instead, every character is represented internally using a **numeric code**.

One of the earliest and most widely used character encoding systems is **ASCII** (American Standard Code for Information Interchange).

In ASCII:

* Each character is assigned a **decimal value between 0 and 127**
* That value can also be represented in **binary** and **hexadecimal**
* The same numeric code represents the same character across different systems

This numeric representation allows text to be:

* Stored in files
* Transmitted over networks
* Processed by programs
* Interpreted consistently by different machines

Understanding ASCII is essential for understanding how computers handle text internally, from simple text files to network protocols and programming languages.

---

## Objective

In this task, you will work with **ASCII character encoding** by converting between different representations of the same information:

* **Characters** (such as letters, digits, and symbols)
* **Decimal ASCII values**
* **Binary representations**
* **Hexadecimal representations**

You will practice:

* Interpreting characters as numeric codes
* Converting numeric ASCII values into binary and hexadecimal
* Converting numeric representations back into characters
* Recognizing that text is ultimately just **numbers with meaning**

The goal is to understand how characters are encoded and why multiple numeric representations can describe the same underlying value.

---

## Scope of the Task

Across the exercises in this task, you will be asked to:

* Convert **characters → numeric representations**
* Convert **numeric representations → characters**
* Work with both **uppercase and lowercase letters**
* Work with digits, symbols, and non-printable spacing characters
* Reason carefully about representations without using calculators or external tools

Special attention is required when working with characters that may not be visually obvious (such as the space character), since they still have a numeric ASCII value even if they are not easily visible.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Given the following set of **2-digit hexadecimal values**, convert each of them to the corresponding character in the ASCii table and fill the blank with the answer.

                          48 65 6c 6c 6f 20 59 6f 75 21

Hello You!

                        Question 2:
                          (1 point)

                          Correct

                      Convert the following string (sequence of characters) to a sequence of **2-digit hexadecimal values**.

* Hex must use uppercase letters (A–F).
* Exactly two hex digits per value (00 to FF).
* No space between each value

                          C0mPu7eRSC13ncE

43306D5075376552534331336E6345

        ×
        Students who are done with "5. ASCII Representation"

      6. One File, Many Meanings — Interpreting Binary Data

    ## Introduction and Context

At the lowest level, computers do not understand text, images, or programs.
They only store and process **binary data**, organized as sequences of **bytes**.

A binary file has **no inherent meaning** by itself.
Its meaning depends entirely on the **context** used to interpret those bytes.

The same sequence of bytes can represent:

* Text, when interpreted using a character encoding such as ASCII
* An image, when interpreted as pixel data
* A program, when interpreted as machine instructions

In previous tasks, you have already seen how a sequence of hexadecimal bytes can represent a **text string** when interpreted using ASCII.

In this task, you will use that same idea to explore **other interpretations** of binary data, focusing on how **the meaning changes while the data stays the same**.

---

## Objective

In this task, you will work with a fixed sequence of bytes and interpret it using different contexts.

You will learn to:

* Understand how binary data can control **physical output**, such as an LED matrix
* Interpret bytes as **visual patterns** using binary representations
* Interpret bytes as **code**, using a simplified opcode mapping
* Recognize that data only gains meaning through agreed-upon interpretation rules

---

## The Binary Data

Throughout this task, you will work with the following hexadecimal byte sequence:

```
444154412E42494E
```

Important facts:

* Each pair of hexadecimal digits represents **one byte**
* There are **8 bytes** in total
* The order of bytes always matters
* The byte sequence itself never changes

Only the **interpretation context** changes.

---

## Interpretation 1 — Bytes Driving an 8×8 LED Matrix

In this interpretation, the byte sequence is sent to a simple **8×8 LED matrix driver**.

The driver works as follows:

* The matrix has **8 rows and 8 columns**
* Each byte controls **one row** of the matrix
* Each bit in the byte controls one LED:

	* `1` turns the LED **on**
	* `0` turns the LED **off**
* Rows are processed **from top to bottom**, in the order they appear

Using this interpretation, the same bytes can form a **recognizable symbol or character** on the LED matrix.

---

## Interpretation 2 — Bytes as Code (Opcodes)

In this interpretation, the same bytes are treated as **machine instructions**.

Each byte is interpreted as an **opcode**, using a predefined mapping between byte values and instruction names.

Under this context:

* Bytes do not represent numbers or pixels
* They represent **actions**
* The sequence of bytes can be read as a **program**

You will reason about what the program **does**, not how it is implemented internally.

---

## What You Are Expected to Do

Across the quizzes associated with this task, you will be asked to:

* Interpret a sequence of bytes as LED matrix data and identify the symbol displayed
* Determine which bytes are needed to display a given symbol on the matrix
* Interpret a sequence of bytes as instructions and reason about the result of executing that program

The focus is on **understanding representation and meaning**, not on memorizing conversions.

      Score of the task

              3

            /3

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      In this interpretation, the byte sequence is sent to a simple **8×8 LED matrix driver**.

The driver works as follows:

* The matrix has **8 rows and 8 columns**
* Each byte controls **one row** of the matrix
* Each bit in the byte controls one LED:

  * `1` turns the LED **on**
  * `0` turns the LED **off**
* Rows are processed **from top to bottom**, in the order they appear

Using this interpretation, the same bytes can form a **recognizable symbol or character** on the LED matrix.

                          An 8×8 LED matrix driver receives the following hexadecimal byte sequence:

`3C4242427E424242`

Each byte controls one row of the matrix.
Each bit controls one LED.

The symbol displayed on the matrix is: A

                        Question 2:
                          (1 point)

                          Correct

                      In this interpretation, the byte sequence is sent to a simple **8×8 LED matrix driver**.

The driver works as follows:

* The matrix has **8 rows and 8 columns**
* Each byte controls **one row** of the matrix
* Each bit in the byte controls one LED:

  * `1` turns the LED **on**
  * `0` turns the LED **off**
* Rows are processed **from top to bottom**, in the order they appear

Using this interpretation, the same bytes can form a **recognizable symbol or character** on the LED matrix.

                          You want to display the following character on an 8×8 LED matrix:

H

The character must be displayed using the entire width and height of the matrix with a line thickness of 2 pixels.

Using the same LED matrix driver rules, provide the hexadecimal byte sequence
(required length: 16 hex characters, no spaces):

C3C3C3FFFFC3C3C3

                        Question 3:
                          (1 point)

                          Correct

                      In this interpretation, the same bytes are treated as **machine instructions**.

Each byte is interpreted as an **opcode**, using a predefined mapping between byte values and instruction names.

Under this context:

* Bytes do not represent numbers or pixels
* They represent **actions**
* The sequence of bytes can be read as a **program**

You will reason about what the program **does**, not how it is implemented internally.

This mapping applies to all code interpretation quizzes:

```
44 → LOAD
41 → ADD
54 → PRINT
2E → HALT
42 → SUB
49 → NOP
4E → JUMP
```

                          The following hexadecimal byte sequence is interpreted as opcodes:

`44 41 54 2E`

Using the opcode table, this corresponds to a program.

What is the observable result of executing this program?

The program prints a value and then stops

        ×
        Students who are done with "6. One File, Many Meanings — Interpreting Binary Data"

      7. Operating System Responsibilities and Filesystem Paths

    ## Introduction and Context

An operating system (OS) is the software that sits between the hardware and your programs.
It is responsible for:

* Managing running programs (processes)
* Managing memory
* Organizing files and directories
* Handling devices like disks, keyboard, and screen
* Providing a user interface (CLI or GUI)

---

## Objective

1. Classify a set of actions according to which OS responsibility they belong to.
2. Resolve a few filesystem operations into their final, absolute paths.

      Score of the task

              1.73

            /2

              pts

              86.5%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Incorrect

                      Classify a set of actions according to which OS responsibility they belong to.

For each action, you must decide which **OS responsibility category** it belongs to.

                        My answers:

                                  The OS decides which program gets CPU time next.

                                  The OS keeps track of which parts of RAM are in use by which programs.

                                  The OS reads data from the disk when you open a file.

                                  The OS shows windows, buttons, and menus on the screen.

                                  The OS writes changes to a file when you save a document.

                                  The OS loads a program from disk into memory so it can run.

                                  The OS sends what you type on the keyboard to the active program.

                                  The OS kills (terminates) a program that is not responding.

                                  The OS ensures that two programs do not overwrite each other’s memory.

                                  The OS keeps track of the folder structure (directories and subdirectories).

                                  Process Management

                                  Memory Management

                                  File System

                                  User Interface

                                  File System

                                  Process Management

                                  Device Management

                                  Process Management

                                  Memory Management

                                  File System

                          Correct matches:

                                      The OS decides which program gets CPU time next.

                                      The OS keeps track of which parts of RAM are in use by which programs.

                                      The OS reads data from the disk when you open a file.

                                      The OS shows windows, buttons, and menus on the screen.

                                      The OS writes changes to a file when you save a document.

                                      The OS loads a program from disk into memory so it can run.

                                      The OS sends what you type on the keyboard to the active program.

                                      The OS kills (terminates) a program that is not responding.

                                      The OS ensures that two programs do not overwrite each other’s memory.

                                      The OS keeps track of the folder structure (directories and subdirectories).

                                      Process Management

                                      Memory Management

                                      File System

                                      User Interface

                                      File System

                                      Process Management

                                      Device Management

                                      Process Management

                                      Memory Management

                                      File System

                        Question 2:
                          (1 point)

                          Correct

                      Resolve a few filesystem operations into their final, absolute paths.

The OS manages a **hierarchical filesystem** with directories and files.

You are given the following directory tree (conceptual, no real commands):

```text
/
├── home/
│   └── alice/
│       ├── docs/
│       │   └── notes.txt
│       └── pictures/
│           └── cat.png
└── tmp/
    └── log.txt
```

Assume:

* `/` is the root directory.
* Alice’s home directory is `/home/alice`.
* When we say “current directory” below, we start in `/home/alice`.

You must resolve a set of operations into final, **absolute paths**.

                        My answers:

                                  Starting in /home/alice, open docs/notes.txt.

                                  Starting in /home/alice, open pictures/cat.png.

                                  Starting in /home/alice/docs, refer to the parent directory.

                                  Starting in /home/alice/docs, open ../pictures/cat.png.

                                  Starting in /tmp, open log.txt.

                                  /home/alice/docs/notes.txt

                                  /home/alice/pictures/cat.png

                                  /home/alice

                                  /home/alice/pictures/cat.png

                                  /tmp/log.txt

        ×
        Students who are done with "7. Operating System Responsibilities and Filesystem Paths"

      8. Programs, Processes, and Simple CPU Scheduling

    ## Introduction and Context

A **program** is a file stored on disk (for example, `editor`, `browser`, `game`).
A **process** is a program that is currently running in memory.

The Operating System:

* Loads programs from disk into memory.
* Creates processes and assigns them a PID (Process ID).
* Decides which process uses the CPU and for how long (CPU scheduling).

## Objective

Classify a set of descriptions as “Program” vs “Process”.

* `Program`  (if it refers to a file on disk / static code)
* `Process`  (if it refers to a running instance in memory / dynamic execution)

      Score of the task

              1.5

            /2

              pts

              75.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Incorrect

                      * `Program`  (if it refers to a file on disk / static code)
* `Process`  (if it refers to a running instance in memory / dynamic execution)

                        My answers:

                                  The file /usr/bin/editor stored on the disk.

                                  The editor showing a text document, with PID 4312.

                                  The executable file for a web browser.

                                  Three copies of the browser running at the same time.

                                  The compiled binary file of a game .

                                  A background job using CPU and RAM to render a video.

                                  The saved binary code of a small utility called backup-tool.

                                  An instance of backup-tool currently copying files in the background.

                                  Program

                                  Process

                                  Program

                                  Process

                                  Program

                                  Process

                                  Program

                                  Process

                          Correct matches:

                                      The file /usr/bin/editor stored on the disk.

                                      The editor showing a text document, with PID 4312.

                                      The executable file for a web browser.

                                      Three copies of the browser running at the same time.

                                      The compiled binary file of a game .

                                      A background job using CPU and RAM to render a video.

                                      The saved binary code of a small utility called backup-tool.

                                      An instance of backup-tool currently copying files in the background.

                                      Program

                                      Process

                                      Program

                                      Process

                                      Program

                                      Process

                                      Program

                                      Process

        ×
        Students who are done with "8. Programs, Processes, and Simple CPU Scheduling"

      9. What Happens When You Run a Program?

    ## Introduction and Context

When you double-click an application (or run a command in a terminal), the computer performs a specific sequence of steps.
Although many things happen inside the operating system and hardware, we can model it using a simplified lifecycle:

1. The program (a file on disk) is located.
2. The operating system loads it into memory.
3. A process is created.
4. The CPU is assigned to run the process.
5. The program executes instructions.
6. The process completes and is removed.

In this task, you will produce a **strict step-by-step trace** of these events for a fictional program called **`hello`**.

---

## Objective

Order a **list of events** representing the steps the OS and CPU take to run a program from disk.

      Score of the task

              3

            /3

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (5 points)

                          Correct

                      Below are **exactly 10 step names**. You must use **each one exactly once**.

                          01. LocateProgramOnDisk
02. LoadProgramIntoMemory
03. CreateProcessEntry
04. AssignPID
05. ScheduleProcessOnCPU
06. InitializeRegisters
07. FetchInstruction
08. ExecuteInstruction
09. PerformStandardOutput
10. TerminateProcess

These 10 steps form a simplified “timeline” of program execution.

        ×
        Students who are done with "9. What Happens When You Run a Program?"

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

            Task 7 of 9

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Von Neumann Architecture: Understanding Execution

                  1/1

              1. CPU Cycle Simulation (Introductory, Linear Program)

                  1/1

              2. CPU Loop Simulation (Program with Conditional Jump)

                  1/1

              3. Binary Representation

                  1/1

              4. Hexadecimal Representation

                  1/1

              5. ASCII Representation

                  1/1

              6. One File, Many Meanings — Interpreting Binary Data

                  3/3

              7. Operating System Responsibilities and Filesystem Paths

                  1.73/2

              8. Programs, Processes, and Simple CPU Scheduling

                  1.5/2

              9. What Happens When You Run a Program?

                  3/3