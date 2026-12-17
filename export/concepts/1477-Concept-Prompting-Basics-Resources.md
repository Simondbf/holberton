Concept: Prompting Basics - Resources
https://intranet.hbtn.io/concepts/1477

Prompting Basics - Resources

    You are expected to review all required resources before completing the tasks.
The goal is to understand how prompts influence outputs, not to memorize templates.

What Prompting Is (and Is Not)

Required

OpenAI – “Prompt Engineering” (Conceptual sections only)
https://platform.openai.com/docs/guides/prompting

Focus on:

Why models depend heavily on input clarity
The idea of guiding behavior through instructions
Examples showing how small prompt changes affect output

Do not focus on API examples or code snippets.

Original short text (read carefully):

A prompt is not a question.
It is an instruction that defines context, expectations, and constraints.

Poor prompts fail not because the model is weak, but because the instruction is underspecified.
When the model guesses your intent, it often guesses wrong.

Why Prompts Fail

Required

Why Your Prompts Fail (and How to Fix Them in Minutes)
https://cda.academy/prompt-engineering-tips-to-improve-your-prompts/

Focus on:

Underspecified prompts
Ambiguous intent
Overly broad questions

Original short text (read carefully):

Common prompt failures include:

Asking for “an explanation” without defining depth or audience
Asking for “best practices” without context
Asking for solutions without constraints

These prompts force the model to optimize for generic usefulness, not for your actual goal.

Adding Context and Constraints

Required

Prompt Engineering Best Practices
https://launchdarkly.com/blog/prompt-engineering-best-practices/

Focus on:

Providing background information
Asking for structured output
Explicitly stating assumptions and exclusions

Original short text (read carefully):

Constraints reduce hallucinations.

When you specify:

Target audience
Expected format
Depth or limits

you reduce the space in which the model can invent unnecessary or misleading details.

Role-Based Prompting

Required

Role-based prompting
https://www.geeksforgeeks.org/artificial-intelligence/role-based-prompting/

Original short text (read carefully):

Role-based prompting does not give the model expertise.
It changes style, assumptions, and level of confidence.

Roles can improve clarity, but they can also amplify errors if the role encourages overconfidence.

Iteration and Feedback Loops

Required

Prompt iteration strategies
https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-iteration

Original short text (read carefully):

Good prompting is iterative.

If the output is wrong, unclear, or shallow, the first question should be:
What did my prompt fail to specify?

Fixing the output without fixing the prompt hides the real problem.

Prompting for Critical Feedback (Software Context)

Required

Prompt Engineering - Constructive Critic Prompts

Focus on:

Asking for weaknesses and edge cases
Explicitly requesting critical feedback
Avoiding praise-oriented prompts

Original short text (read carefully):

By default, AI tools tend to be agreeable.

If you want critical feedback, you must explicitly ask for it.
Even then, the depth of criticism depends on how clearly you invite it.

How to Use These Resources

Do not copy prompt templates blindly.
Use the resources to:

Understand why a prompt works or fails
Diagnose your own prompts
Improve instructions intentionally

You are expected to experiment, observe failures, and refine.

If you want, next logical steps would be:

Mentor-facing notes on common weak prompts students produce
A short anti-pattern list to include directly in the project
Continuing with the third project: LLMs (conceptual behavior, limitations, evaluation)