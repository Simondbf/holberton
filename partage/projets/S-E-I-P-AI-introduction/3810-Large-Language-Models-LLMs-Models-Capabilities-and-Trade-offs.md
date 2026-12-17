Project: Large Language Models (LLMs): Models, Capabilities, and Trade-offs
https://intranet.hbtn.io/projects/3810

For this project, we expect you to look at these concepts:

            Models, LLMs, and Platforms - Resources

    ## Introduction and Context

Large Language Models (LLMs) are not interchangeable. Even when given the same prompt, different models can produce outputs that vary significantly in clarity, depth, tone, assumptions, and reliability.

As a developer, it is important to understand that:

* An AI tool is not a single, uniform system
* Model choice influences results as much as prompt quality
* Platforms expose different models with different defaults
* Some models run remotely, while others can run locally with hardware constraints

This project focuses on **comparing different LLMs in practice**, using the same prompts across multiple models and platforms. You will also explore the feasibility of running open-source models locally, while explicitly considering installation and compute limitations.

The goal is not to find “the best model”, but to develop **judgment** about which model is appropriate for a given task and context.

---

## Learning Objectives

By completing this project, you should be able to:

* Explain, at a high level, what an LLM is and how it differs from other generative models.
* Distinguish between a model and the platform that exposes it.
* Compare outputs from different LLMs using identical prompts.
* Identify strengths, weaknesses, and failure modes of different models.
* Understand trade-offs between local and remote models.
* Reason about hardware, memory, and system constraints.
* Make informed decisions about model suitability for specific tasks.

---

## Resources

Use the **Models, LLMs, and Platforms** resources provided for this project before starting the tasks.

You are not expected to memorize terminology.
You are expected to **apply the concepts** when comparing models and interpreting results.

---

## General Requirements

* Always use **the same prompt** when comparing models.
* Focus on **differences and trade-offs**, not on correctness.
* You are not expected to tune or optimize models.
* If your system cannot support local models, documenting the limitation is acceptable.
* All prompts and reflections must be written in your own words.

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Observing Differences Between Models
                  Comparing Models on a Software-Oriented Task
                  Observing Failure Modes and Hallucinations
                  Running a Local LLM with Ollama
                  Comparing Local and Remote Models
                  Choosing the Right Model for the Job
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

      0. Observing Differences Between Models

    ### Scenario

You are evaluating AI tools to help explain technical concepts to beginners.
Before choosing one, you want to see how different models behave when given the same instruction.

**Suggested platforms / models**

Use **at least two**, preferably three, from this list:

* ChatGPT (OpenAI, free tier)
* Gemini (Google AI Studio, free tier)
* Claude (Anthropic, free tier)
* Grok (free tier)
* lmarena.ai (blind comparison)

**Prompt to use (as-is)**

```
Explain what a pointer is in simple terms.
```

**Task**

Compare the outputs and observe:

* Tone and verbosity
* Assumptions about prior knowledge
* Structure and clarity
* Whether limitations or caveats are mentioned

Then write **your own refined version of the prompt** that:

* Clearly defines the audience
* Narrows the scope

Run the refined prompt against the same platforms and compare again.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "0. Observing Differences Between Models"

      1. Comparing Models on a Software-Oriented Task

    ### Scenario

You want to understand a small shell script before deciding whether to run it.

```bash
#!/bin/bash

for f in *.log
do
    grep "ERROR" "$f" >> errors.txt
done
```

**Suggested platforms / models**

Choose two from:

* ChatGPT
* Gemini
* Claude
* Grok
* lmarena.ai

**Prompt to use (as-is)**

```
Review this script and explain what it does.
```

**Task**

Compare:

* Precision of explanation
* Whether edge cases or risks are mentioned
* Whether assumptions are explicit or implicit

Then write **your own improved prompt** reflecting the scenario (for example, deciding if it is safe to run) and compare again.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "1. Comparing Models on a Software-Oriented Task"

      2. Observing Failure Modes and Hallucinations

    ### Scenario

You encounter a warning message with little context:

```
warning: implicit declaration of function
```

**Suggested platforms / models**

Use:

* One stronger general-purpose model (ChatGPT, Claude, or Gemini)
* One alternative model (Grok or lmarena.ai)

**Prompt to use (as-is)**

````
What does this warning mean?
```

**Task**

Observe:

* Whether explanations are generic or specific
* Whether details are invented
* Whether the model asks for missing context

Then write a **refined prompt** adding realistic context inferred from the scenario, and compare again.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "2. Observing Failure Modes and Hallucinations"

      3. Running a Local LLM with Ollama

    ### Scenario

You want to experiment with open-source LLMs running locally.

**Suggested local models (start small)**

Choose **one or two** from this list:

* `phi-3:mini`
  Very small and fast; often insufficient for reasoning-heavy tasks
* `mistral:7b`
  Balanced baseline; commonly usable on modest hardware
* `llama3:8b`
  More capable but heavier; may stress limited systems

Some models are intentionally included even if they may be:

* too limited to be useful
* too heavy for your machine

Discarding a model based on constraints is part of the task.

**Task**

If your system allows:

* Install Ollama
* Download at least one suggested model
* Run a simple prompt and observe behavior

If installation is not possible:

* Identify the limiting factor (RAM, OS, permissions, CPU/GPU)
* Review model requirements and reflect on feasibility

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "3. Running a Local LLM with Ollama"

      4. Comparing Local and Remote Models

    ### Scenario

You are deciding whether a local model could replace or complement a cloud-based tool.

**Suggested comparison**

* One local model (if available)
* One remote model (ChatGPT, Gemini, Claude, or Grok)

**Prompt to use**

```
Explain the risks of running a shell command you do not fully understand.
```

**Task**

Compare:

* Depth and clarity
* Caution and risk awareness
* Responsiveness
* Practical limitations

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "4. Comparing Local and Remote Models"

      5. Choosing the Right Model for the Job

    ### Scenario

Another student asks which AI model they should use for different tasks.

**Task**

Based on your observations:

* Identify tasks where a lightweight local model is sufficient
* Identify tasks that require a stronger remote model
* Identify tasks where using an LLM is inappropriate

Justify your reasoning using examples from previous tasks.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  Mark task as completed

        ×
        Students who are done with "5. Choosing the Right Model for the Job"

      6. Concept Validation Quiz

    ### Introduction to the Evaluation

This final task validates your understanding of the **core concepts** explored in the LLMs project.

The quiz focuses on:

* Differences between models and platforms
* Why identical prompts produce different outputs
* Model suitability for different tasks
* Local vs remote model trade-offs
* Failure modes and limitations of LLMs

Some questions have **one correct answer**, others have **multiple correct answers**.

      Score of the task

              6.67

            /10

              pts

              66.7%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Correct

                      Which statement best explains why two LLMs can produce different outputs for the same prompt?

                        My answers:

                                    Models differ in training data, tuning, and optimization goals

                        Question 2:
                          (1 point)

                          Correct

                      Which factors can influence how an LLM responds to a prompt?
*(Multiple choice)*

                        My answers:

                                    Safety and alignment tuning

                                    Default verbosity and style

                                    Model size and training data

                        Question 3:
                          (1 point)

                          Incorrect

                      What is the most accurate distinction between a *model* and a *platform*?

                        My answers:

                                    A platform is only a branding layer

                          Correct answer:

                                    A model generates outputs; a platform wraps it with additional systems

                        Question 4:
                          (1 point)

                          Correct

                      Why is it incorrect to assume that one LLM is “the best” for all tasks?

                        My answers:

                                    Because models are optimized for different goals and constraints

                        Question 5:
                          (1 point)

                          Incorrect

                      Which observations are typical when comparing multiple LLMs on the same task?
*(Multiple choice)*

                        My answers:

                                    Differences in tone and verbosity

                                    Differences in assumptions about user knowledge

                          Correct answer:

                                    Differences in tone and verbosity

                                    Differences in assumptions about user knowledge

                                    Differences in risk awareness and caution

                        Question 6:
                          (1 point)

                          Correct

                      What is a common failure mode when an LLM is given insufficient context?

                        My answers:

                                    The model invents plausible but unsupported details

                        Question 7:
                          (1 point)

                          Incorrect

                      Which characteristics are typical of lightweight local models compared to large remote models?
*(Multiple choice)*

                        My answers:

                                    Lower hardware requirements than large remote models

                                    Strong dependence on local hardware constraints

                          Correct answer:

                                    Strong dependence on local hardware constraints

                                    Faster setup but limited reasoning capability

                        Question 8:
                          (1 point)

                          Correct

                      Which situation best justifies using a *remote* (cloud-based) LLM instead of a local one?

                        My answers:

                                    When hardware resources are limited but reasoning depth is important

                        Question 9:
                          (1 point)

                          Correct

                      Which statements about running LLMs locally are accurate?
*(Multiple choice)*

                        My answers:

                                    Local models eliminate dependence on external services

                                    Hardware limitations directly affect feasibility and performance

                        Question 10:
                          (1 point)

                          Correct

                      Why is comparing models using the *same prompt* important?

                        My answers:

                                    To remove prompt quality as a confounding variable

                        Question 11:
                          (1 point)

                          Correct

                      Which tasks are *least appropriate* for using an LLM?
*(Multiple choice)*

                        My answers:

                                    Tasks requiring verified factual accuracy without validation

                                    Situations where consequences of errors are high and unchecked

                        Question 12:
                          (1 point)

                          Incorrect

                      What is the core competency this project aims to develop?

                        My answers:

                                    Optimizing prompts for maximum output quality

                          Correct answer:

                                    Choosing models intentionally based on task and constraints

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

                         Previous project

          Tasks list

              0. Observing Differences Between Models

                  1/1

              1. Comparing Models on a Software-Oriented Task

                  1/1

              2. Observing Failure Modes and Hallucinations

                  1/1

              3. Running a Local LLM with Ollama

                  1/1

              4. Comparing Local and Remote Models

                  1/1

              5. Choosing the Right Model for the Job

                  1/1

              6. Concept Validation Quiz

                  6.67/10