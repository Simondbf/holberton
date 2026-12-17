Project: [Scratch] - Control and sensing
https://intranet.hbtn.io/projects/3644

### Introduction and Context

This project introduces the concept of **interactive control and sensing** in programming.
You will create a sprite that “chases” the mouse pointer across the stage, demonstrating how programs can **react dynamically to user input**.

This activity develops the learner’s understanding of **real-time event handling**, **conditional logic**, and **coordinate-based motion** — all essential principles for creating games, simulations, or intelligent behaviors in later projects.

---

### Learning Objectives

By the end of this project, learners will be able to:

1. Use **sensing blocks** to detect the mouse pointer and other sprites.
2. Apply **directional motion** and **turning** to follow a moving target.
3. Implement simple **conditional logic** with `if` and `touching` blocks.
4. Add sound or visual feedback when specific conditions are met.
5. Develop intuition for **continuous loops** and **real-time control** in games.

---

### Resources

* [Scratch Wiki – Sensing Blocks](https://en.scratch-wiki.info/wiki/Sensing_Blocks)
* [Scratch Wiki – Motion Blocks](https://en.scratch-wiki.info/wiki/Motion_Blocks)
* [Scratch Wiki – Operators (Conditions)](https://en.scratch-wiki.info/wiki/Operators_Blocks)
* [Scratch Wiki – Direction and Point Towards](https://en.scratch-wiki.info/wiki/Point_Towards_%28%29)

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Set Up the Game Scene
                  Make the Sprite Follow the Mouse Pointer
                  Prevent the Sprite from Getting Stuck
                  Add a Reaction When Close to the Mouse
                  Add Randomized Behavior
                  Add a Second Sprite That Escapes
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

      0. Set Up the Game Scene

    **Concept:**

Every interactive program needs a controlled environment. In this task, you’ll create the “chaser” and a simple background for testing. This helps establish a clear spatial context before introducing motion and sensing.

**References:**

* [Scratch Wiki – Stage](https://en.scratch-wiki.info/wiki/Stage)
* [Scratch Wiki – Sprite Management](https://en.scratch-wiki.info/wiki/Sprites)

**Instructions:**

1. Open a new Scratch project and rename it `Scratch_02_Chasing_The_Mouse`.
2. Keep the default sprite and rename it `Cat_Chaser`.
3. Choose or design a background (e.g., “Playing Field” or “Plain backdrop”).
4. Save your project.

**Expected Outcome:**

A project with one main sprite and a neutral background, ready for scripting motion and sensing logic.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A project with one main sprite and a neutral background, ready for scripting motion and sensing logic.

        ×
        Students who are done with "0. Set Up the Game Scene"

      1. Make the Sprite Follow the Mouse Pointer

    **Concept:**

This task introduces **continuous loops** and **directional control**.
You’ll use `forever` and `point towards [mouse pointer]` blocks to make your sprite track the cursor — a key idea in AI movement and player-follow mechanics.

**References:**

* [Scratch Wiki – Point Towards (Block)](https://en.scratch-wiki.info/wiki/Point_towards_%28%29)
* [Scratch Wiki – Forever Loop](https://en.scratch-wiki.info/wiki/Forever_%28block%29)

**Instructions:**

1. In `Cat_Chaser`, add the following blocks:

   * `when green flag clicked`
   * `forever`

     * `point towards [mouse-pointer]`
     * `move 10 steps`

2. Test your project by moving the mouse around the stage.

**Expected Outcome:**

The sprite continuously turns and moves in the direction of the mouse pointer.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite continuously turns and moves in the direction of the mouse pointer.

        ×
        Students who are done with "1. Make the Sprite Follow the Mouse Pointer"

      2. Prevent the Sprite from Getting Stuck

    **Concept:**

When sprites reach the edge of the stage, they can get “stuck” due to overshooting motion.
You’ll use the `if on edge, bounce` block — an introduction to **boundary management**, a key idea in physics simulations and pathfinding.

**References:**

* [Scratch Wiki – Edge Detection](https://en.scratch-wiki.info/wiki/If_on_Edge,_Bounce)

**Instructions:**

1. Extend your script inside the `forever` loop with:

   * `if on edge, bounce`

2. Experiment with movement speeds (e.g., 5, 10, 15 steps) and observe how the behavior changes.

**Expected Outcome:**

The sprite smoothly follows the mouse without leaving the visible area.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite smoothly follows the mouse without leaving the visible area.

        ×
        Students who are done with "2. Prevent the Sprite from Getting Stuck"

      3. Add a Reaction When Close to the Mouse

    **Concept:**

This task introduces **conditional statements** using sensing and operators.
You’ll make the sprite respond when it gets close to the mouse — similar to **collision detection** used in game logic.

**References:**

* [Scratch Wiki – Distance to (Block)](https://en.scratch-wiki.info/wiki/Distance_to_%28%29)
* [Scratch Wiki – If Block](https://en.scratch-wiki.info/wiki/If_%28%29)

**Instructions:**

1. Inside your `forever` loop, add:

   * `if <(distance to [mouse-pointer]) < 30> then`

     * `say "Got you!" for 1 second`
     * `play sound "pop" until done`

2. Test the behavior by moving the mouse near and away from the sprite.

**Expected Outcome:**

The sprite displays a message and plays a sound when close enough to the mouse pointer.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite displays a message and plays a sound when close enough to the mouse pointer.

        ×
        Students who are done with "3. Add a Reaction When Close to the Mouse"

      4. Add Randomized Behavior

    **Concept:**

Adding randomness simulates more natural or unpredictable movement, helping introduce **random number generation** and **variability** — important for games, simulations, and AI.

**References:**

* [Scratch Wiki – Pick Random (Block)](https://en.scratch-wiki.info/wiki/Pick_Random_%28%29_to_%28%29)

**Instructions:**

1. Add inside the loop:

   * `turn pick random (-15) to (15) degrees` before moving.

2. Adjust the range and speed until you find a natural chasing pattern.

**Expected Outcome:**

The sprite slightly varies its path while following the mouse, making the motion appear more organic.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The sprite slightly varies its path while following the mouse, making the motion appear more organic.

        ×
        Students who are done with "4. Add Randomized Behavior"

      5. Add a Second Sprite That Escapes

    **Concept:**

This challenge introduces **multi-agent interaction**. You’ll apply all previous logic to a new sprite that tries to “escape” the chaser — a core idea in AI games, simulations, and predator-prey mechanics.

**References:**

* [Scratch Wiki – Cloning and Multi-Sprite Interaction](https://en.scratch-wiki.info/wiki/Cloning)

**Instructions:**

1. Duplicate your main sprite and rename the clone `Mouse_Escapee`.
2. Replace its logic with:

   * `when green flag clicked`
   * `forever`

     * `point away from [Cat_Chaser]`
     * `move 8 steps`
     * `if on edge, bounce`

3. Observe how both sprites interact dynamically.

**Expected Outcome:**

A simple game-like behavior where one sprite chases the mouse pointer and another runs away from the chaser.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A simple game-like behavior where one sprite chases the mouse pointer and another runs away from the chaser.

        ×
        Students who are done with "5. Add a Second Sprite That Escapes"

      6. Validate your knowledge

    This final quiz is an opportunity for you to honestly assess the knowledge and skills you have developed throughout the project. By revisiting the work done in previous tasks, you will be able to validate the learning objectives, identify gaps in your understanding, and focus on real improvement. Academic honesty is essential in this process: the goal is not to rush through requirements, but to ensure genuine learning that will support your progress in future projects.

**Notes:**

* The use of external resources such as search platforms (Google, etc.), AI tools (ChatGPT, Gemini, or similar), or consulting with other peers is not strictly prohibited. However, you are strongly encouraged to avoid them in order to genuinely validate that the concepts have been properly understood and incorporated.
* Relying on external help during this quiz undermines its purpose and ultimately means cheating yourself out of an accurate assessment of your learning.
* This quiz is designed to validate real understanding, not the ability to look up answers.
* The questions are meant to be reasoned and analyzed, not answered by memorization.

      Score of the task

              4

            /4

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Which block **continuously** repeats its inner commands?

                        My answers:

                                    forever

                        Question 2:
                          (1 point)

                          Correct

                      What does the block `point towards [mouse-pointer]` do?

                        My answers:

                                    Rotates the sprite to face the mouse direction

                        Question 3:
                          (1 point)

                          Correct

                      How can you detect if a sprite is **near** the mouse?

                        My answers:

                                    Use distance to [mouse-pointer]

                        Question 4:
                          (1 point)

                          Correct

                      Which block prevents the sprite from leaving the visible area?

                        My answers:

                                    if on edge, bounce

                        Question 5:
                          (1 point)

                          Correct

                      What does the “pick random” block add to your program?

                        My answers:

                                    Randomness and variety in behavior

                        Question 6:
                          (1 point)

                          Correct

                      When two sprites both move continuously using `forever` loops:

                        My answers:

                                    Both scripts run in parallel

                        Question 7:
                          (1 point)

                          Correct

                      Which concept best describes a sprite reacting to mouse movement?

                        My answers:

                                    Event-driven interaction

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

            Task 0 of 6

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Set Up the Game Scene

                  1/1

              1. Make the Sprite Follow the Mouse Pointer

                  1/1

              2. Prevent the Sprite from Getting Stuck

                  1/1

              3. Add a Reaction When Close to the Mouse

                  1/1

              4. Add Randomized Behavior

                  1/1

              5. Add a Second Sprite That Escapes

                  1/1

              6. Validate your knowledge

                  4/4