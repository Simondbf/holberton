Project: [Scratch] - Blocks
https://intranet.hbtn.io/projects/3647

### Introduction and Context

In this project, you’ll use Scratch to draw **geometric shapes** — starting with simple polygons and expanding to user-defined shapes.
You’ll learn to **parameterize your code** using variables and custom blocks, transforming repetitive motion into reusable drawing logic.

This project connects programming with **mathematical reasoning** and helps develop a structured approach to problem-solving through pattern recognition and generalization.

---

### Learning Objectives

By the end of this project, learners will be able to:

1. Use **variables** and **input blocks** to control program behavior.
2. Apply **loops** and **angle calculations** to draw regular polygons.
3. Build **custom blocks (My Blocks)** to encapsulate repeated logic.
4. Combine **mathematical reasoning** and **program control flow**.
5. Request and validate user input for more flexible programs.

---

### Resources

* [Scratch Wiki – Variables](https://en.scratch-wiki.info/wiki/Variables)
* [Scratch Wiki – My Blocks (Custom Blocks)](https://en.scratch-wiki.info/wiki/My_Blocks)
* [Scratch Wiki – Ask and Answer Blocks](https://en.scratch-wiki.info/wiki/Ask_%28%29_and_Wait)
* [Scratch Editor](https://scratch.mit.edu/projects/editor)

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Review Drawing with Loops
                  Make the Polygon Shape Dynamic
                  Ask the User for Input
                  Create a Custom Block
                  Handle Invalid Inputs
                  Draw Nested Polygons
                  Validate your knowledge

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Review Drawing with Loops

    **Concept:**

Before building polygons, review how repetition defines shape.
A **polygon** is a closed figure made of equal-length sides and equal-turn angles. Repetition and angle calculation will allow you to automate this process with code.

**References:**

* [Scratch Wiki – Repeat Block](https://en.scratch-wiki.info/wiki/Repeat_%28block%29)

**Instructions:**

1. Create a new project named `Scratch_04_Polygons`.
2. Add the **Pen extension**.
3. Create a script to draw a **square**:

   * `when green flag clicked`
   * `erase all`
   * `pen down`
   * `repeat 4`

     * `move 100 steps`
     * `turn 90 degrees`

4. Test your project.

**Expected Outcome:**

The sprite draws a perfect square on the stage.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite draws a perfect square on the stage.

        ×
        Students who are done with "0. Review Drawing with Loops"

      1. Make the Polygon Shape Dynamic

    **Concept:**

You can draw any regular polygon if you adjust the number of sides and turning angle.
The relationship is:

> **Exterior Angle = 360 ÷ Number of Sides**

This demonstrates **parametric design** — programming behavior based on variables instead of fixed values.

**References:**

* [Scratch Wiki – Variables](https://en.scratch-wiki.info/wiki/Variables)

**Instructions:**

1. Create two variables: `sides` and `length`.
2. Set `sides` to 5 and `length` to 80.
3. Update your code:

   * `repeat (sides)`

     * `move (length) steps`
     * `turn (360 / sides) degrees`

4. Test different values of `sides` (e.g., 3, 5, 6, 8).

**Expected Outcome:**

The sprite draws regular polygons based on the variable values.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite draws regular polygons based on the variable values.

        ×
        Students who are done with "1. Make the Polygon Shape Dynamic"

      2. Ask the User for Input

    **Concept:**

Interactivity makes your program flexible and user-driven.
By using the `ask` and `answer` blocks, you can let users decide the polygon’s properties — an introduction to **input handling** and **data validation**.

**References:**

* [Scratch Wiki – Ask and Answer Blocks](https://en.scratch-wiki.info/wiki/Ask_%28%29_and_Wait)

**Instructions:**

1. Add these blocks at the beginning of your script:

   * `ask "How many sides should the polygon have?" and wait`
   * `set [sides] to (answer)`
   * `ask "How long should each side be?" and wait`
   * `set [length] to (answer)`

2. Test the program by entering different values.

**Expected Outcome:**

The sprite asks for input and draws the requested polygon accordingly.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite asks for input and draws the requested polygon accordingly.

        ×
        Students who are done with "2. Ask the User for Input"

      3. Create a Custom Block

    **Concept:**

Creating a **custom block** (My Block) helps encapsulate logic into reusable components — a first step toward **modular programming** and **procedural abstraction**.
You’ll make a block named `drawPolygon` that takes parameters and performs the drawing steps.

**References:**

* [Scratch Wiki – My Blocks](https://en.scratch-wiki.info/wiki/My_Blocks)

**Instructions:**

1. Create a new **My Block** named `drawPolygon` with two inputs: `sides` and `length`.
2. Inside the block definition, add:

   * `pen down`
   * `repeat (sides)`

     * `move (length) steps`
     * `turn (360 / sides) degrees`
   * `pen up`

3. Replace your main drawing code with a call to `drawPolygon(sides, length)`.

**Expected Outcome:**

The program draws any polygon using a single function call, simplifying your main script.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The program draws any polygon using a single function call, simplifying your main script.

        ×
        Students who are done with "3. Create a Custom Block"

      4. Handle Invalid Inputs

    **Concept:**

Robust programs handle incorrect input gracefully.
This task introduces **conditional validation**, ensuring that user input makes logical sense — a step toward **defensive programming**.

**References:**

* [Scratch Wiki – If Else Block](https://en.scratch-wiki.info/wiki/If_%28%29_Then,_Else)

**Instructions:**

1. Before calling `drawPolygon`, add a check:

   * `if <(sides) > 2 and (sides) < 20> then`

     * `call drawPolygon (sides) (length)`
   * `else`

     * `say "Please enter a number between 3 and 19" for 2 seconds`

2. Test by entering invalid values like 1, 50, or text.

**Expected Outcome:**

The program accepts only valid numeric input and provides feedback for incorrect entries.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The program accepts only valid numeric input and provides feedback for incorrect entries.

        ×
        Students who are done with "4. Handle Invalid Inputs"

      5. Draw Nested Polygons

    **Concept:**

This challenge extends your logic with **iteration and transformation** — drawing multiple polygons with gradually changing parameters, a common idea in art-based programming and generative design.

**References:**

* [Scratch Wiki – Change Variable By (Block)](https://en.scratch-wiki.info/wiki/Change_%28%29_by_%28%29_%28block%29)

**Instructions:**

1. Wrap your polygon drawing call inside a new loop:

   * `repeat 10`

     * `call drawPolygon (sides) (length)`
     * `change [length] by -10`

2. Test with `sides = 6` and `length = 100`.

**Expected Outcome:**

The sprite draws a series of progressively smaller polygons, creating a spiral or flower-like pattern.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite draws a series of progressively smaller polygons, creating a spiral or flower-like pattern.

        ×
        Students who are done with "5. Draw Nested Polygons"

      6. Validate your knowledge

    This final quiz is an opportunity for you to honestly assess the knowledge and skills you have developed throughout the project. By revisiting the work done in previous tasks, you will be able to validate the learning objectives, identify gaps in your understanding, and focus on real improvement. Academic honesty is essential in this process: the goal is not to rush through requirements, but to ensure genuine learning that will support your progress in future projects.

**Notes:**

* The use of external resources such as search platforms (Google, etc.), AI tools (ChatGPT, Gemini, or similar), or consulting with other peers is not strictly prohibited. However, you are strongly encouraged to avoid them in order to genuinely validate that the concepts have been properly understood and incorporated.
* Relying on external help during this quiz undermines its purpose and ultimately means cheating yourself out of an accurate assessment of your learning.
* This quiz is designed to validate real understanding, not the ability to look up answers.
* The questions are meant to be reasoned and analyzed, not answered by memorization.

      Score of the task

              3.43

            /4

              pts

              85.8%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      What determines the turning angle of a regular polygon?

                        My answers:

                                    The number of sides (using 360 ÷ sides)

                        Question 2:
                          (1 point)

                          Correct

                      Why are variables important in this project?

                        My answers:

                                    They let the program use flexible values like sides and length

                        Question 3:
                          (1 point)

                          Correct

                      What is the main advantage of using a custom block (My Block)?

                        My answers:

                                    It organizes and reuses code

                        Question 4:
                          (1 point)

                          Correct

                      What happens if you set the number of sides to 2?

                        My answers:

                                    A line is drawn

                        Question 5:
                          (1 point)

                          Incorrect

                      What concept does `ask ... and wait` demonstrate?

                        My answers:

                                    Broadcast messaging

                          Correct answer:

                                    Input handling

                        Question 6:
                          (1 point)

                          Correct

                      What is the purpose of using an `if else` block with user input?

                        My answers:

                                    To check for valid or invalid answers

                        Question 7:
                          (1 point)

                          Correct

                      When you draw multiple polygons with changing length, you are demonstrating:

                        My answers:

                                    Iterative refinement

        ×
        Students who are done with "6. Validate your knowledge"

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

              0. Review Drawing with Loops

                  1/1

              1. Make the Polygon Shape Dynamic

                  1/1

              2. Ask the User for Input

                  1/1

              3. Create a Custom Block

                  1/1

              4. Handle Invalid Inputs

                  1/1

              5. Draw Nested Polygons

                  1/1

              6. Validate your knowledge

                  3.43/4