Concept: Pseudocode Concepts Guide
https://intranet.hbtn.io/concepts/1473

Pseudocode Concepts Guide

    Pseudocode Concepts Guide

Algorithms, Pseudocode, Keywords, and Operators

1. What Is an Algorithm?

An algorithm is a precise sequence of steps used to solve a problem or perform a task.

Algorithms are not exclusive to computers. You already use them in daily life, for example:

Following a recipe
Assembling furniture
Giving directions to reach a place

In programming, an algorithm describes what must be done and in which order, so that the result is always correct and predictable.

Key properties of an algorithm:

It has a clear start
It follows a defined sequence of steps
It eventually ends
It produces a result

2. What Is Pseudocode?

Pseudocode is a way of writing algorithms using a structured, readable format that looks similar to programming languages, but is still easy for humans to understand.

Important characteristics of pseudocode:

It is not a real programming language
It cannot be executed directly by a computer
It focuses on logic and structure, not syntax details
It helps you plan and reason before writing real code

In this project, pseudocode acts as a bridge between:

informal algorithm descriptions (plain language), and
real programming languages you will learn later.

3. Why Use Pseudocode?

We use pseudocode to:

Think clearly about logic without worrying about language rules
Communicate ideas unambiguously
Detect logical errors early
Practice reasoning in a structured way

If you understand pseudocode, learning real programming languages becomes much easier.

4. Variables

A variable is a named place where a value is stored.

You can think of a variable as a labeled box:

The name identifies the box
The value is what is inside the box

Examples of values stored in variables:

Numbers (1, 5, 24)
Results of calculations

Variables can change their value over time.

5. SET — Assigning a Value

The keyword SET is used to assign a value to a variable.

General form
SET variable TO value

Examples
SET N TO 1
SET SUM TO 0
SET RESULT TO RESULT * N
SET N TO N + 1

SET is used both to:

initialize a variable (give it its first value)
update a variable (change its value)

6. PRINT — Displaying a Value

The keyword PRINT is used to display a value.

Examples
PRINT N
PRINT SUM
PRINT RESULT
PRINT "ZERO"

What is printed can be:

a variable
a text message (written between quotes)

In the algorithms of this project, PRINT is used to show the final result or an intermediate value.

7. Conditions and Comparisons

Conditions are expressions that can be either true or false.

They are built using comparison operators.

Comparison operators used in this project

Operator
Meaning

==
is equal to

<
is less than

<=
is less than or equal to

>
is greater than

Examples
N == 0
N < 5
N <= 4
A > B

Conditions are used to control decisions and loops.

8. IF, ELSEIF, ELSE, ENDIF — Making Decisions

IF

IF allows the algorithm to choose whether to execute certain steps based on a condition.

General structure
IF condition THEN
    actions
ENDIF

Example
IF NUMBER == 0 THEN
PRINT "ZERO"
ENDIF

The actions inside the IF block are executed only if the condition is true.

ELSEIF and ELSE

They allow multiple possible outcomes.

Structure
IF condition1 THEN
    actions
ELSEIF condition2 THEN
    actions
ELSE
    actions
ENDIF

Example
IF A > B THEN
PRINT "A IS LARGER"
ELSEIF B > A THEN
PRINT "B IS LARGER"
ELSE
PRINT "A AND B ARE EQUAL"
ENDIF

ELSEIF checks another condition if the previous one was false
ELSE is executed when no previous condition was true
ENDIF marks the end of the decision structure

9. WHILE and ENDWHILE — Repeating Steps

A loop repeats a set of instructions while a condition remains true.

General structure
WHILE condition
    actions
ENDWHILE

Example
WHILE N <= 5
SET SUM TO SUM + N
SET N TO N + 1
ENDWHILE

How it works:

The condition is checked
If it is true, the actions inside the loop run
The condition is checked again
The loop stops when the condition becomes false

A loop must change something inside it, otherwise it could repeat forever.

10. Arithmetic Operators Used

The following arithmetic operators appear in this project:

Operator
Meaning

+
addition

-
subtraction

*
multiplication

/
division

Examples
SET N TO N + 1
SET SUM TO SUM + N
SET RESULT TO RESULT * N
SET RESULT TO N / N

11. Putting Everything Together

In this project, you combine:

variables (SET)
conditions (IF, comparisons)
loops (WHILE)
updates (SET variable TO variable + value)
output (PRINT)

All algorithms follow the same basic ideas:

Initialize variables
Repeat or decide using conditions
Update variables to progress
Stop and display results

12. Why This Matters

The concepts in this project are fundamental.

They appear in every programming language you will learn, including:

C
Python
Java
JavaScript

Once you understand these ideas in pseudocode, learning syntax is just a technical detail.

13. How to Manually Run (Trace) an Algorithm

Before writing real code, it is very useful to manually run an algorithm to check whether it behaves as expected.
This process is often called a manual run, hand trace, or dry run.

A manual run means that you simulate the algorithm step by step, keeping track of how the variables change, exactly as a computer would do.

This skill is essential in programming and will be used frequently when working with languages like C.

14. Why Manual Runs Are Important

Manual runs help you:

Understand what an algorithm actually does
Detect logical errors early
Verify that loops stop when they should
Check that variables change correctly over time
Build confidence before writing real code

If you can manually run an algorithm correctly, you truly understand it.

15. How to Perform a Manual Run

Follow these steps:

List all variables used in the algorithm.
Write their initial values before the algorithm starts.
Execute the algorithm one line at a time.
Each time a variable changes, update its value.
For loops:

Check the condition
If it is true, run the loop body
Repeat until the condition becomes false

Note any values that would be printed.

A table is often the easiest way to keep track of this process.

16. Simple Manual Run Example

Consider the following pseudocode:
SET N TO 1
SET SUM TO 0
WHILE N <= 3
SET SUM TO SUM + N
SET N TO N + 1
ENDWHILE
PRINT SUM

This algorithm calculates the sum of the numbers from 1 to 3.

Step 1: Identify Variables

N
SUM

Step 2: Initial Values (Before the Loop)

Variable
Value

N
1

SUM
0

Step 3: Trace Each Loop Iteration

Iteration
N (before)
SUM (before)
SUM after SUM + N
N after N + 1

1
1
0
1
2

2
2
1
3
3

3
3
3
6
4

Step 4: Loop Ends

When N = 4, the condition N <= 3 is false
The loop stops

Step 5: Final Output
PRINT SUM

The value printed is:
6

17. Key Things to Watch For

When doing a manual run, always check:

Are variables initialized correctly?
Does the loop condition become false at some point?
Are variables updated inside the loop?
Is the final result printed after the loop, not during it?

Most logical bugs can be found just by carefully tracing the algorithm.

18. Final Advice

Manual runs may feel slow at first, but they are one of the most powerful tools you have as a programmer.

If an algorithm surprises you when you manually run it, it will almost certainly surprise you when you write real code.

If you can trace it, you understand it.