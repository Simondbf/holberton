Project: Prompting Basics
https://intranet.hbtn.io/projects/3809

For this project, we expect you to look at these concepts:

            Prompting Basics - Resources

    ## Introduction and Context

Large Language Models (LLMs) respond to written instructions. These instructions — commonly called *prompts* — shape what the model focuses on, what it ignores, and how it structures its response.

In real technical workflows, prompts are rarely abstract. They appear in concrete situations: trying to understand unfamiliar code, diagnosing an error, reviewing a script, or asking for feedback on a risky command.

This project places you in **realistic scenarios** and asks you to practice writing prompts as if you were actually performing the task. You will start from a basic example prompt, observe its limitations, and then write a more intentional prompt for the same situation.

The goal is not to learn C or Linux here, but to learn **how to ask better questions when context matters**.

---

## Learning Objectives

By completing this project, you should be able to:

* Write clearer prompts based on real situations.
* Infer relevant context from a problem description.
* Use context and constraints intentionally, not artificially.
* Apply role-based prompting when appropriate.
* Improve prompts through iteration rather than manual correction.
* Ask for critical feedback instead of confirmation.
* Transfer prompting techniques across technical and non-technical tasks.

---

## Resources

Use the resources provided for this project before starting the tasks.
They introduce prompting concepts and common failure modes.

---

## General Requirements

* You must test the provided example prompts.
* You must then write your own prompt for the same scenario.
* You are not expected to fully understand all technical details.
* Focus on improving the **instruction**, not fixing the output manually.
* All prompts you write must be in your own words.

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Understanding Unfamiliar Code
                  Reviewing a Script Before Using It
                  Explaining a Risky Practice
                  Investigating an Error Message
                  Asking for Critical Feedback
                  Applying Prompting Outside of Software
                  Concept Validation Quiz

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Understanding Unfamiliar Code

    ### Scenario

You join a project and are asked to review a very small C program written by someone else.
You are not expected to modify it, only to understand what it does before moving forward.

You encounter the following code:

```c
#include <stdio.h>

int main(void)
{
    int x = 5;
    int *p = &x;

    printf("%d\n", *p);
    return 0;
}
```

You decide to ask an AI tool for help understanding it.

**Example prompt (to test as-is):**

```
Explain what this code does.
```

After observing the output, reflect on:

* What the explanation assumes about your background
* Whether it explains more than you need or less than you need
* Why the explanation may feel generic

Now write **your own prompt** for this same situation that:

* Clarifies what you want to understand
* Narrows the scope (for example: focus on one concept)
* Reflects your role in the scenario (reviewing unfamiliar code)

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "0. Understanding Unfamiliar Code"

      1. Reviewing a Script Before Using It

    ### Scenario

You find a shell script in a shared repository.
Before running it on your system, you want to understand whether it is safe and appropriate for your use case.

The script is:

```bash
#!/bin/bash

for f in *.txt
do
    cat $f >> all.txt
done
```

You want feedback before executing it.

**Example prompt (to test as-is):**

```
Review this script and tell me if there are any problems.
```

After observing the output, reflect on:

* What kinds of issues the model focuses on
* What it ignores
* Whether the feedback helps you decide whether to run the script

Now write **your own prompt** for this scenario that:

* Makes clear why you want to review the script
* Specifies what kind of problems you care about
* Asks for feedback in a format you could act on

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "1. Reviewing a Script Before Using It"

      2. Explaining a Risky Practice

    ### Scenario

You notice that a teammate frequently runs commands with `sudo`, even when it might not be necessary.
You want to understand why this habit is discouraged before discussing it with them.

**Example prompt (to test as-is):**

```
Act as a Linux expert and explain why using sudo all the time can be dangerous.
```

After observing the output, reflect on:

* How the assigned role affects tone and confidence
* Whether the explanation feels useful for explaining the issue to someone else
* Whether it introduces assumptions not stated in the scenario

Now write **your own prompt** that:

* Clearly reflects your situation
* Defines the intended audience (for example, a beginner teammate)
* States the purpose of the explanation

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "2. Explaining a Risky Practice"

      3. Investigating an Error Message

    ### Scenario

You try to run a script you just downloaded or wrote, and you get the following error:

```
bash: ./script.sh: Permission denied
```

You want to understand what went wrong and what your next step should be.

**Example prompt (to test as-is):**

```
I got this error. What does it mean?
```

After observing the output, reflect on:

* What information is missing
* Whether the explanation leads to a concrete next action

Now write a **refined prompt** that:

* Includes relevant context from the scenario
* Clarifies what kind of help you are looking for
* Increases the chances of getting a practical answer

You may iterate once more if needed.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "3. Investigating an Error Message"

      4. Asking for Critical Feedback

    ### Scenario

You are about to run a command you found online, and you are unsure whether it is safe.

The command is:

```bash
rm -rf *
```

Before running it, you decide to ask for feedback.

**Example prompt (to test as-is):**

```
Is this command okay to use?
```

After observing the output, reflect on:

* Whether the response is cautious enough
* Whether risks and consequences are clearly explained

Now write **your own prompt** for this scenario that:

* Explicitly asks for critical evaluation
* Encourages the model to point out risks and edge cases
* Focuses on consequences, not just syntax

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "4. Asking for Critical Feedback"

      5. Applying Prompting Outside of Software

    ### Scenario

You want to learn a new topic efficiently, but you have limited time and a specific goal.

You decide to ask an AI tool for guidance.

**Example prompt (to test as-is):**

```
How can I learn something new quickly?
```

After observing the output, reflect on:

* Why the advice is generic
* What information is missing

Now write **your own refined prompt** that:

* Reflects your goal and constraints
* Applies the same prompting techniques used in technical tasks
* Makes the request more actionable

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "5. Applying Prompting Outside of Software"

      6. Concept Validation Quiz

    ### Introduction to the Evaluation

This final task evaluates your understanding of the **key concepts and practices** explored in the Prompting Basics project.

The quiz is designed to verify whether you understand:

* Why prompts fail or succeed
* How context and constraints affect outputs
* The role of iteration in prompting
* The difference between asking for confirmation and asking for critique
* How prompting principles transfer across domains

The goal is not to test memorization, but **conceptual clarity and judgment**.

Some questions have **one correct answer**, others have **multiple correct answers**.

      Score of the task

              8.33

            /10

              pts

              83.3%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Correct

                      What is the main reason vague prompts often produce weak or generic answers?

                        My answers:

                                    The model tries to guess missing intent and context

                        Question 2:
                          (1 point)

                          Correct

                      Which elements most directly improve the usefulness of a prompt?
*(Multiple choice)*

                        My answers:

                                    Adding context about the situation or goal

                                    Defining constraints on scope or format

                        Question 3:
                          (1 point)

                          Correct

                      Why is prompt iteration an important practice?

                        My answers:

                                    Because refining the prompt reduces guessing and ambiguity

                        Question 4:
                          (1 point)

                          Correct

                      Which behavior best reflects *iterative prompting*?

                        My answers:

                                    Identifying what the prompt failed to specify and adjusting it

                        Question 5:
                          (1 point)

                          Correct

                      What is the primary effect of role-based prompting (e.g., “act as a senior developer”)?

                        My answers:

                                    It changes tone, assumptions, and style

                        Question 6:
                          (1 point)

                          Incorrect

                      Which risks are associated with poorly used role-based prompts?
*(Multiple choice)*

                        My answers:

                                    Increased confidence in incorrect answers

                                    Automatic validation of outputs

                                    Introduction of unintended assumptions

                          Correct answer:

                                    Increased confidence in incorrect answers

                                    Introduction of unintended assumptions

                        Question 7:
                          (1 point)

                          Correct

                      Why do models often provide agreeable or overly positive feedback by default?

                        My answers:

                                    Because they are optimized to be helpful and non-confrontational

                        Question 8:
                          (1 point)

                          Correct

                      Which prompt is most likely to produce *critical* feedback?

                        My answers:

                                    “What are the weaknesses, risks, or edge cases of this solution?”

                        Question 9:
                          (1 point)

                          Correct

                      Which statement best captures the relationship between prompts and outputs?

                        My answers:

                                    Prompts guide behavior but do not replace judgment

                        Question 10:
                          (1 point)

                          Incorrect

                      Which prompting principles transfer well to non-software contexts?
*(Multiple choice)*

                        My answers:

                                    Using technical terminology

                                    Iteratively refining unclear instructions

                                    Adding context about goals and constraints

                          Correct answer:

                                    Iteratively refining unclear instructions

                                    Adding context about goals and constraints

                                    Clarifying the intended outcome

                        Question 11:
                          (1 point)

                          Correct

                      Which situation best demonstrates *poor prompting practice*?

                        My answers:

                                    Accepting an answer without questioning assumptions

                        Question 12:
                          (1 point)

                          Correct

                      What is the core skill this project aims to develop?

                        My answers:

                                    Communicating intent clearly and evaluating responses critically

        ×
        Students who are done with "6. Concept Validation Quiz"

            Tasks list

                  0

                  1

                  2

                  3

                  4

                  5

                  6

            Task 6 of 6

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Understanding Unfamiliar Code

                  1/1

              1. Reviewing a Script Before Using It

                  1/1

              2. Explaining a Risky Practice

                  1/1

              3. Investigating an Error Message

                  1/1

              4. Asking for Critical Feedback

                  1/1

              5. Applying Prompting Outside of Software

                  1/1

              6. Concept Validation Quiz

                  8.33/10