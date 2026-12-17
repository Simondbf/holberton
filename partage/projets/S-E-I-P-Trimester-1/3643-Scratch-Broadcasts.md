Project: [Scratch] - Broadcasts
https://intranet.hbtn.io/projects/3643

### Introduction and Context

In programming, it’s common for different parts of a system to **communicate and coordinate** with each other.
In Scratch, this is achieved using **broadcast messages** — a mechanism that allows sprites (or the stage) to send and receive signals that trigger specific actions elsewhere in the program.

This project introduces the idea of **event-based communication** through broadcasts and message reception, allowing learners to synchronize dialogues, animations, and interactions between sprites.
By completing it, you’ll develop an essential skill for building structured, interactive programs and games.

---

### Learning Objectives

By the end of this project, learners will be able to:

1. Explain what **broadcast** and **when I receive** blocks do in Scratch.
2. Use messages to coordinate behavior between multiple sprites or the stage.
3. Chain multiple broadcasts to control sequences of events.
4. Combine **events**, **motion**, and **looks** to create coordinated animation.
5. Apply **event-based logic** — a core principle used in GUI design and real-world software systems.

---

### Resources

* [Scratch Wiki – Broadcast Blocks](https://en.scratch-wiki.info/wiki/Broadcast_%28block%29)
* [Scratch Wiki – Event Blocks](https://en.scratch-wiki.info/wiki/Event_Blocks)
* [Scratch Wiki – Event-based Programming](https://en.scratch-wiki.info/wiki/Event-Based_Programming)
* [Scratch Editor](https://scratch.mit.edu/projects/editor)

---

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Prepare Your Scene
                  Send a Broadcast Message
                  Respond to a Broadcast
                  Add a Conversation Chain
                  Animate the Sprites During Conversation
                  Create a Scene Transition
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

      0. Prepare Your Scene

    **Concept:**

Before you can create message-driven interaction, you need **multiple actors** (sprites) and a **shared environment**.
Each sprite will later respond to messages — like characters in a play that react when their cue is called.

**Further reading:**
* [Scratch Wiki – Backdrops](https://en.scratch-wiki.info/wiki/Backdrops)

**Instructions:**

1. Open a new Scratch project.
2. Keep the main sprite (rename it `Cat_Main`).
3. Add at least one additional sprite (e.g., `Dog_Friend`).
4. Choose a background that fits a simple “conversation” scene (e.g., park, city, or room).
5. Save the project as `Scratch_01_Broadcasts`

**Expected Outcome:**

A new project with at least two sprites and a background, ready for scripting.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A new project with at least two sprites and a background, ready for scripting.

        ×
        Students who are done with "0. Prepare Your Scene"

      1. Send a Broadcast Message

    **Concept:**

A **broadcast** acts like a global announcement — any sprite listening for that message can respond.
This concept mirrors **signals and events** used in real-world software and game engines (e.g., Unity’s event system).

**Further reading:**
* [Scratch Wiki – Broadcast Block](https://en.scratch-wiki.info/wiki/Broadcast_%28block%29)

**Instructions:**

1. In `Cat_Main`, create this script:

   * `when green flag clicked`
   * `say "Hey, Dog!" for 2 seconds`
   * `broadcast "greeting"`

2. Test the project — it should send a message named `"greeting"` after speaking.

**Expected Outcome:**

`Cat_Main` sends a broadcast message called `"greeting"` after its dialogue.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Cat_Main sends a broadcast message called “greeting” after its dialogue.

        ×
        Students who are done with "1. Send a Broadcast Message"

      2. Respond to a Broadcast

    **Concept:**

To complete a communication cycle, another sprite must **listen for the broadcast**.
The `when I receive` block lets a sprite react when a specific message is received, similar to how a “listener” waits for an event in traditional programming.

**Instructions:**

1. In `Dog_Friend`, add this script:

   * `when I receive "greeting"`
   * `say "Hi Cat! How are you?" for 2 seconds`
   * `broadcast "reply"`

2. Test the project — now both sprites should interact in sequence.

**Expected Outcome:**

When the green flag is clicked, `Cat_Main` greets first, then `Dog_Friend` replies automatically via message reception.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  When the green flag is clicked, Cat_Main greets first, then Dog_Friend replies automatically via message reception.

        ×
        Students who are done with "2. Respond to a Broadcast"

      3. Add a Conversation Chain

    **Concept:**

By chaining broadcasts, you can **sequence events logically**.
This demonstrates the principle of **decomposition** — breaking a long process into smaller, manageable steps that occur in order.

**Instructions:**

1. In `Cat_Main`, add:

   * `when I receive "reply"`
   * `say "I’m great! Want to play?" for 2 seconds`
   * `broadcast "invite"`

2. In `Dog_Friend`, add:

   * `when I receive "invite"`
   * `say "Sure, let’s go!" for 2 seconds`

3. Test the complete conversation.

**Expected Outcome:**

A three-part conversation where each line is triggered by a message instead of time delays.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A three-part conversation where each line is triggered by a message instead of time delays.

        ×
        Students who are done with "3. Add a Conversation Chain"

      4. Animate the Sprites During Conversation

    **Concept:**

By adding **motion and looks** blocks inside your broadcast scripts, you synchronize animation and dialogue.
This introduces the idea of **parallel execution**, where multiple actions (movement and speech) occur at the same time — an essential concept in game design and UI animation.

**Further reading:**
* [Dr. Scratch – Parallelization](https://web.archive.org/web/20251205001308/https://www.drscratch.org/learn/Dimensions/Parallelization/) (Web Archive)

**Instructions:**

1. In each sprite’s message handler, add one or more motion blocks (e.g., `glide 1 sec to x: y:` or `turn 15 degrees`).
2. Optionally, add sound or costume changes between lines.
3. Test until each line of dialogue and movement occurs in the correct order.

**Expected Outcome:**

A dynamic conversation where sprites move, speak, and react using message coordination.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  A dynamic conversation where sprites move, speak, and react using message coordination.

        ×
        Students who are done with "4. Animate the Sprites During Conversation"

      5. Create a Scene Transition

    **Concept:**

The **stage** can also listen for broadcasts, acting like a “director” controlling scenes.
This models the concept of **scene management** used in modern software and games, where a signal triggers a change of environment or state.

**Further reading:**

* [Scratch Wiki – Stage and Backdrops](https://en.scratch-wiki.info/wiki/Stage)

**Instructions:**

1. On the **Stage**, add this script:

   * `when I receive "invite"`
   * `switch backdrop to "Beach"`
2. In `Dog_Friend`, add:

   * `when backdrop switches to Beach`
   * `say "We made it to the beach!" for 2 seconds`

**Expected Outcome:**

The background changes after the “invite” broadcast, creating a seamless scene transition.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The background changes after the “invite” broadcast, creating a seamless scene transition.

        ×
        Students who are done with "5. Create a Scene Transition"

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

                      What is the main purpose of a broadcast message in Scratch?

                        My answers:

                                    To trigger scripts in other sprites or the stage

                        Question 2:
                          (1 point)

                          Correct

                      Which block sends a message to all sprites?

                        My answers:

                                    broadcast "message"

                        Question 3:
                          (1 point)

                          Correct

                      What happens when multiple sprites have the same `when I receive` block with the same message name?

                        My answers:

                                    All matching sprites respond at the same time

                        Question 4:
                          (1 point)

                          Correct

                      Which is true about broadcasts?

                        My answers:

                                    They can start scripts in multiple sprites simultaneously

                                    They act as events

                        Question 5:
                          (1 point)

                          Correct

                      Which block is used to wait for a specific broadcast before starting a script?

                        My answers:

                                    when I receive "message"

                        Question 6:
                          (1 point)

                          Correct

                      How can broadcasts be used to change backdrops or scenes?

                        My answers:

                                    By sending a broadcast the stage listens for

                        Question 7:
                          (1 point)

                          Incorrect

                      What programming concept do broadcasts help illustrate?

                        My answers:

                                    Event-driven programming

                                    Object-oriented programming

                          Correct answer:

                                    Event-driven programming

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

              0. Prepare Your Scene

                  1/1

              1. Send a Broadcast Message

                  1/1

              2. Respond to a Broadcast

                  1/1

              3. Add a Conversation Chain

                  1/1

              4. Animate the Sprites During Conversation

                  1/1

              5. Create a Scene Transition

                  1/1

              6. Validate your knowledge

                  3.43/4