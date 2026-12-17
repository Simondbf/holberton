Project: [Scratch] - Extensions
https://intranet.hbtn.io/projects/3645

### Introduction and Context

In this project, you’ll transform Scratch into a simple **drawing application**, introducing the **Pen extension** and exploring how code can produce real-time, interactive graphics.

By using loops, motion, and user input, you’ll gain insight into **state control** and **continuous user feedback** — essential skills for developing interactive tools and user interfaces.

---

### Learning Objectives

By the end of this project, learners will be able to:

1. Use the **Pen extension** to draw on the Scratch stage.
2. Link user input (keyboard or mouse) to drawing behavior.
3. Control the pen’s **color, size, and position** through variables.
4. Clear or reset the canvas programmatically.
5. Understand the concept of **state toggling** — switching between “drawing” and “not drawing” modes.

---

### Resources

* [Scratch Wiki – Pen Extension](https://en.scratch-wiki.info/wiki/Pen_Extension)
* [Scratch Wiki – Key Pressed? Block](https://en.scratch-wiki.info/wiki/Key_%28%29_Pressed%3F)
* [Scratch Wiki – Variables](https://en.scratch-wiki.info/wiki/Variables)
* [Scratch Wiki – Operators (Boolean logic)](https://en.scratch-wiki.info/wiki/Operators_Blocks)
* [Scratch Editor](https://scratch.mit.edu/projects/editor)

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Enable the Pen Extension
                  Make the Sprite Draw with Motion
                  Control the Drawing with the Mouse
                  Change Pen Color and Size
                  Implement an Eraser Mode
                  Add a “Clear Canvas” Key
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

      0. Enable the Pen Extension

    **Concept:**

Extensions expand Scratch’s functionality beyond its default blocks.
The **Pen extension** lets sprites draw directly on the stage — every move of the sprite becomes a brushstroke. This introduces the concept of **graphical programming** and **state persistence** (the pen state continues until turned off).

**References:**

* [Scratch Wiki – Pen Extension Overview](https://en.scratch-wiki.info/wiki/Pen_Extension)

**Instructions:**

1. Open a new project and rename it `Scratch_03_Paint_It_Black`.
2. Click the blue **“Add Extension”** button (bottom-left corner).
3. Choose **Pen** to add drawing capabilities.
4. Rename your sprite to `Brush`.
5. Save your project.

**Expected Outcome:**

The Pen extension is successfully added, and the sprite is ready to act as a brush.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The Pen extension is successfully added, and the sprite is ready to act as a brush.

        ×
        Students who are done with "0. Enable the Pen Extension"

      1. Make the Sprite Draw with Motion

    **Concept:**

This task connects **motion** and **drawing actions**.
By combining `pen down` and `move` commands, you create your first programmable brush — an example of **procedural art** and a step toward graphics-based programming.

**References:**

* [Scratch Wiki – Pen Down (Block)](https://en.scratch-wiki.info/wiki/Pen_Down)
* [Scratch Wiki – Move (Block)](https://en.scratch-wiki.info/wiki/Move_%28%29_Steps)

**Instructions:**

1. Add this script to the `Brush` sprite:

   * `when green flag clicked`
   * `erase all`
   * `pen down`
   * `repeat 36`

     * `move 10 steps`
     * `turn 10 degrees`

2. Test your project.

**Expected Outcome:**

The sprite draws a circular pattern on the stage.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite draws a circular pattern on the stage.

        ×
        Students who are done with "1. Make the Sprite Draw with Motion"

      2. Control the Drawing with the Mouse

    **Concept:**

User input makes programs interactive. In this step, you’ll connect the mouse position to the sprite’s location so that your cursor controls where the drawing occurs.
This illustrates **input mapping** — translating physical user input into program actions.

**References:**

* [Scratch Wiki – Mouse X and Mouse Y](https://en.scratch-wiki.info/wiki/Mouse_X_%28block%29)
* [Scratch Wiki – Forever Loop](https://en.scratch-wiki.info/wiki/Forever_%28block%29)

**Instructions:**

1. Replace your previous script with:

   * `when green flag clicked`
   * `erase all`
   * `forever`

     * `go to [mouse-pointer]`
     * `if <mouse down?> then`

       * `pen down`
     * `else`

       * `pen up`

2. Test by clicking and dragging your mouse on the stage.

**Expected Outcome:**

The sprite follows the mouse pointer and draws only while the mouse button is pressed — similar to a simple paint tool.

**Troubleshooting:**

Use the full screen stage to test your code. Running in the integrated window may cause unstable behavior.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Use the full screen stage to test your code. Running in the integrated window may cause unstable behavior.

        ×
        Students who are done with "2. Control the Drawing with the Mouse"

      3. Change Pen Color and Size

    **Concept:**

Customizing the brush introduces **variables and parameters** — fundamental concepts in programming that allow user control over how the program behaves.
By modifying pen attributes, you start to understand **dynamic configuration** and **user feedback loops**.

**References:**

* [Scratch Wiki – Change Pen Color by (Block)](https://en.scratch-wiki.info/wiki/Change_Pen_Color_by_%28%29)
* [Scratch Wiki – Change Pen Size by (Block)](https://en.scratch-wiki.info/wiki/Change_Pen_Size_by_%28%29)

**Instructions:**

1. Add key controls to change pen properties:

   * `when [up arrow] key pressed` → `change pen size by 1`
   * `when [down arrow] key pressed` → `change pen size by -1`
   * `when [space] key pressed` → `change pen color by 10`

2. Experiment with drawing using different colors and sizes.

**Expected Outcome:**

The user can adjust pen color and thickness dynamically using keyboard input.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The user can adjust pen color and thickness dynamically using keyboard input.

        ×
        Students who are done with "3. Change Pen Color and Size"

      4. Implement an Eraser Mode

    #### Concept

This introduces **state toggling** — switching between two modes (draw and erase).

Because Scratch variables are numeric, we model state using **explicit values** (`0` and `1`) instead of booleans.

This mirrors how low-level systems represent states internally.

---

#### References

* Scratch Wiki – Variables
* Scratch Wiki – If Then Else Block

---

#### Instructions

1. Create a new variable called `EraserMode` (for all sprites).
2. Initialize it at the start of the program:

   * `when green flag clicked`
     * `set [EraserMode] to 0`

3. Add the following script to toggle the mode:

   * `when [E] key pressed`
     * `if <(EraserMode) = 0> then`
        * `set [EraserMode] to 1`
     * `else`
       * `set [EraserMode] to 0`

4. Inside the `forever` loop that controls drawing, use:

   * `if <(EraserMode) = 1> then`
     * `set pen color to [white]`
   * `else`
     * `set pen color to [black]`

5. Test toggling erase mode by pressing the **E** key.

---

#### Expected Outcome

Pressing **E** alternates between draw mode and erase mode, demonstrating explicit state control using numeric variables.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Pressing E alternates between draw mode and erase mode, demonstrating explicit state control using numeric variables.

        ×
        Students who are done with "4. Implement an Eraser Mode"

      5. Add a “Clear Canvas” Key

    **Concept:**

This task introduces **reset commands**, which are part of every interactive system’s lifecycle.
By letting users clear the drawing area, you reinforce the concept of **program control flow** and **reinitialization**.

**References:**

* [Scratch Wiki – Erase All (Block)](https://en.scratch-wiki.info/wiki/Erase_All)

**Instructions:**

1. Add a script:

   * `when [C] key pressed`
   * `erase all`

2. Optionally, add a sound (`play sound "pop" until done`) to provide feedback.

**Expected Outcome:**

Pressing **C** clears the canvas, resetting the program’s visual state.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Pressing C clears the canvas, resetting the program’s visual state.

        ×
        Students who are done with "5. Add a “Clear Canvas” Key"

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

                      What does the “Pen Down” block do?

                        My answers:

                                    Starts drawing as the sprite moves

                        Question 2:
                          (1 point)

                          Correct

                      Which block stops the sprite from drawing temporarily?

                        My answers:

                                    pen up

                        Question 3:
                          (1 point)

                          Correct

                      How can a sprite’s position follow the mouse pointer?

                        My answers:

                                    Use go to [mouse-pointer] inside a forever loop

                        Question 4:
                          (1 point)

                          Correct

                      Which block erases everything drawn on the stage?

                        My answers:

                                    erase all

                        Question 5:
                          (1 point)

                          Correct

                      What is a variable used for in this project?

                        My answers:

                                    To toggle between modes like draw and erase

                        Question 6:
                          (1 point)

                          Correct

                      Pressing the E key in this project does what?

                        My answers:

                                    Toggles eraser mode on or off

                        Question 7:
                          (1 point)

                          Incorrect

                      What concept is demonstrated by switching between drawing and erasing modes?

                        My answers:

                                    Keyboard management

                          Correct answer:

                                    State management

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

              0. Enable the Pen Extension

                  1/1

              1. Make the Sprite Draw with Motion

                  1/1

              2. Control the Drawing with the Mouse

                  1/1

              3. Change Pen Color and Size

                  1/1

              4. Implement an Eraser Mode

                  1/1

              5. Add a “Clear Canvas” Key

                  1/1

              6. Validate your knowledge

                  3.43/4