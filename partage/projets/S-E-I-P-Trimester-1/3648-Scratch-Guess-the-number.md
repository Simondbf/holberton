Project: [Scratch] - Guess the number
https://intranet.hbtn.io/projects/3648

### Introduction and Context

This project challenges you to create a complete interactive game where the computer chooses a **random number**, and the player must **guess it**.

It’s a milestone project: learners will design a full **input–process–output system**, reinforcing logic, flow control, and debugging skills.
The goal is to simulate a real-world problem-solving scenario using **decision making**, **looping**, and **variables** to manage game state.

---

### Learning Objectives

By the end of this project, learners will be able to:

1. Generate random values and store them using variables.
2. Use **conditional statements** to compare user input with a hidden value.
3. Design and control **game loops** with win/lose outcomes.
4. Implement input validation and feedback logic.
5. Combine multiple Scratch concepts into a self-contained interactive game.

---

### Resources

* [Scratch Wiki – Variables](https://en.scratch-wiki.info/wiki/Variables)
* [Scratch Wiki – Operators (Comparison)](https://en.scratch-wiki.info/wiki/Operators_Blocks)
* [Scratch Wiki – Ask and Answer Blocks](https://en.scratch-wiki.info/wiki/Ask_%28%29_and_Wait)
* [Scratch Wiki – Pick Random (Block)](https://en.scratch-wiki.info/wiki/Pick_Random_%28%29_to_%28%29)
* [Scratch Wiki – Repeat Until (Block)](https://en.scratch-wiki.info/wiki/Repeat_Until_%28%29)
* [Scratch Wiki – Sounds](https://en.scratch-wiki.info/wiki/Sound_Blocks)

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Create the Game Variables
                  Generate a Random Secret Number
                  Ask the Player for a Guess
                  Add Range Selection
                  Add Sound and Visual Feedback
                  Add Limited Attempts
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

      0. Create the Game Variables

    **Concept:**

Variables act as containers for data that can change — in this case, the **secret number**, the **player’s guess**, and the **attempt counter**.
Understanding how to manage state with variables is critical for all future programming projects.

**References:**

* [Scratch Wiki – Variables Overview](https://en.scratch-wiki.info/wiki/Variables)

**Instructions:**

1. Open a new project and name it `Scratch_05_Guess_The_Number`.
2. Create the following variables (for all sprites):

   * `SecretNumber`
   * `Guess`
   * `Attempts`

3. Add the **Cat_Main** sprite and clear the stage.
4. Save your project.

**Expected Outcome:**

A project with three global variables initialized and ready to track gameplay.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A project with three global variables initialized and ready to track gameplay.

        ×
        Students who are done with "0. Create the Game Variables"

      1. Generate a Random Secret Number

    **Concept:**

The `pick random` block lets the computer make unpredictable choices — introducing **randomization** and **non-deterministic behavior**, both key in game development and simulation.

**References:**

* [Scratch Wiki – Pick Random (Block)](https://en.scratch-wiki.info/wiki/Pick_Random_%28%29_to_%28%29)

**Instructions:**

1. Add the following blocks to `Cat_Main`:

   * `when green flag clicked`
   * `set [SecretNumber] to (pick random 1 to 10)`
   * `set [Attempts] to 0`
   * `say "I’m thinking of a number between 1 and 10..." for 2 seconds`

**Expected Outcome:**

Each time the game starts, a new random secret number is generated between 1 and 10.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Each time the game starts, a new random secret number is generated between 1 and 10.

        ×
        Students who are done with "1. Generate a Random Secret Number"

      2. Ask the Player for a Guess

    **Concept:**

Interactivity requires player input. The `ask` and `answer` blocks let you read user input dynamically and store it — an essential step for creating games, forms, or conversational interfaces.

**References:**

* [Scratch Wiki – Ask and Answer](https://en.scratch-wiki.info/wiki/Ask_%28%29_and_Wait)

**Instructions:**

1. Add to the script:

   * `repeat until <(Guess) = (SecretNumber)>`

     * `ask "What’s your guess?" and wait`
     * `set [Guess] to (answer)`
     * `change [Attempts] by 1`
     * `if <(Guess) < (SecretNumber)> then`

       * `say "Too low!" for 2 seconds`
     * `if <(Guess) > (SecretNumber)> then`

       * `say "Too high!" for 2 seconds`

2. After the loop, add:

   * `say "You got it! The number was " + (SecretNumber) for 2 seconds`
   * `say "It took you " + (Attempts) + " tries!" for 2 seconds`

**Expected Outcome:**

The player can enter guesses repeatedly until they find the correct number, receiving feedback after each guess.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The player can enter guesses repeatedly until they find the correct number, receiving feedback after each guess.

        ×
        Students who are done with "2. Ask the Player for a Guess"

      3. Add Range Selection

    **Concept:**

Scalable design means allowing **parameter customization**.
Adding a range selector introduces flexible difficulty and generalizes your program — an important step toward **code reusability**.

**References:**

* [Scratch Wiki – Input Blocks](https://en.scratch-wiki.info/wiki/Ask_%28%29_and_Wait)

**Instructions:**

1. Before generating the secret number, add:

   * `ask "Choose the maximum number for the range:" and wait`
   * `set [MaxRange] to (answer)`
   * `set [SecretNumber] to (pick random 1 to (MaxRange))`

2. Update your first message to:

   * `say "I’m thinking of a number between 1 and " + (MaxRange) for 2 seconds`

**Expected Outcome:**

Players can define the difficulty by setting the maximum number for the random range.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Players can define the difficulty by setting the maximum number for the random range.

        ×
        Students who are done with "3. Add Range Selection"

      4. Add Sound and Visual Feedback

    **Concept:**

Audio and visuals improve engagement and **user feedback**, reinforcing the connection between user actions and program responses — a key aspect of UI/UX design.

**References:**

* [Scratch Wiki – Sound Blocks](https://en.scratch-wiki.info/wiki/Sound_Blocks)

**Instructions:**

1. When the guess is correct, add:

   * `play sound "tada" until done`
   * `change color effect by 25`

2. When the guess is incorrect, add:

   * `play sound "boing" until done`

**Expected Outcome:**

Correct guesses trigger a success sound and color change, while wrong guesses trigger a feedback sound.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Correct guesses trigger a success sound and color change, while wrong guesses trigger a feedback sound.

        ×
        Students who are done with "4. Add Sound and Visual Feedback"

      5. Add Limited Attempts

    **Concept:**

Adding a limit introduces **game state control** and **conditional termination**, important in resource management and loop handling.

**References:**

* [Scratch Wiki – Logical Operators](https://en.scratch-wiki.info/wiki/Operators_Blocks)

**Instructions:**

1. Modify your program to print `"Game over! You ran out of attempts."` for 2 seconds if the player fails to guess the number in 5 attempts.

**Expected Outcome:**

The player can make up to 5 guesses before losing the game.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The player can make up to 5 guesses before losing the game.

        ×
        Students who are done with "5. Add Limited Attempts"

      6. Validate your knowledge

    This final quiz is an opportunity for you to honestly assess the knowledge and skills you have developed throughout the project. By revisiting the work done in previous tasks, you will be able to validate the learning objectives, identify gaps in your understanding, and focus on real improvement. Academic honesty is essential in this process: the goal is not to rush through requirements, but to ensure genuine learning that will support your progress in future projects.

**Notes:**

* The use of external resources such as search platforms (Google, etc.), AI tools (ChatGPT, Gemini, or similar), or consulting with other peers is not strictly prohibited. However, you are strongly encouraged to avoid them in order to genuinely validate that the concepts have been properly understood and incorporated.
* Relying on external help during this quiz undermines its purpose and ultimately means cheating yourself out of an accurate assessment of your learning.
* This quiz is designed to validate real understanding, not the ability to look up answers.
* The questions are meant to be reasoned and analyzed, not answered by memorization.

      Score of the task

              0.71

            /1

              pt

              71.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      What does the `pick random` block do?

                        My answers:

                                    Generates a random number within a range

                        Question 2:
                          (1 point)

                          Correct

                      Which block is used to repeatedly ask the player for input until the answer is correct?

                        My answers:

                                    repeat until

                        Question 3:
                          (1 point)

                          Incorrect

                      What happens if you forget to update the variable `Guess` inside the loop?

                        My answers:

                                    The number changes randomly

                          Correct answer:

                                    The loop never ends

                        Question 4:
                          (1 point)

                          Correct

                      Which block would display the player’s input?

                        My answers:

                                    say (answer)

                        Question 5:
                          (1 point)

                          Incorrect

                      What concept does giving the player a maximum of 5 attempts represent?

                        My answers:

                                    Event-driven management

                          Correct answer:

                                    Game state management

                        Question 6:
                          (1 point)

                          Correct

                      Which type of feedback improves the player experience?

                        My answers:

                                    Sounds and visual effects

                        Question 7:
                          (1 point)

                          Correct

                      If the player sets the maximum number to 100, what changes?

                        My answers:

                                    The random number range becomes larger and the game becomes harder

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

              0. Create the Game Variables

                  1/1

              1. Generate a Random Secret Number

                  1/1

              2. Ask the Player for a Guess

                  1/1

              3. Add Range Selection

                  1/1

              4. Add Sound and Visual Feedback

                  1/1

              5. Add Limited Attempts

                  1/1

              6. Validate your knowledge

                  0.71/1