Concept: Models, LLMs, and Platforms - Resources
https://intranet.hbtn.io/concepts/1478

Models, LLMs, and Platforms - Resources

    These resources provide the conceptual framework needed to understand why different models behave differently, why model choice matters, and how platforms relate to the models they expose.

You are not expected to memorize definitions.
Focus on differences, trade-offs, and limitations.

What Is a Model?

A model is a system trained to transform an input into an output.

It does not verify correctness or understand intent in a human sense.
It produces outputs based on learned patterns and the instruction it receives.

A platform (such as ChatGPT, Gemini, Claude, or Grok) is built around one or more models plus additional layers (user interface, safety controls, memory, tools, etc.).

When outputs differ, the cause is often the model, the platform behavior, or both.

Types of Generative Models

Not all generative AI systems are language models.

Common categories include:

Large Language Models (LLMs)
Text → text. Used for explanations, reasoning, summaries, and software-related tasks.
Vision–Language Models (VLMs)
Image + text → text. Used to reason about images with textual context.
Other generative models (context only)

text → image (e.g. Stable Diffusion)
text ↔ audio (speech-to-text, text-to-speech)
text → video

These models are mentioned only to clarify the ecosystem.
This module focuses exclusively on text-based LLMs.

Why Different LLMs Behave Differently

Different LLMs can produce very different outputs for the same prompt.

Reasons include:

training data and model size
alignment and safety tuning
default style (verbosity, caution, directness)
context window and reasoning limits

Platforms You Will Use (Free Access)

You will use platforms that provide a free access layer.
Paid plans are not required.

OpenAI – ChatGPT

https://chat.openai.com/

Use it to:

test prompts
observe reasoning style and structure
compare outputs with other platforms

Model names may change over time. Focus on behavior, not branding.

Google – Gemini (AI Studio)

https://aistudio.google.com/

Use it to:

compare explanation structure
observe differences in assumptions and tone
contrast behavior with ChatGPT

Anthropic – Claude

https://claude.ai/

Use it to:

compare clarity and structure of explanations
observe differences in tone and caution
contrast how assumptions and limitations are stated

Claude often emphasizes careful phrasing and explicit boundaries.
This makes it useful for comparison, not as a “better” or “worse” model.

Grok (xAI)

https://grok.x.ai/

Use it to:

observe differences in directness and assertiveness
compare how cautiously or aggressively the model responds

Comparing Models Side by Side

lmarena.ai

https://lmarena.ai/

This platform allows blind comparisons between two models.

Key characteristics:

you typically do not choose the models explicitly
comparisons are blind or partially blind
customization is limited

Despite these limits, it is useful to:

detect stylistic differences
compare verbosity vs conciseness
reduce bias when judging outputs

Local Models and Ollama

https://ollama.com/

Ollama allows you to run open-source language models locally.

Running a model locally involves trade-offs:

no external service is used for inference
performance depends on your hardware (RAM/VRAM, CPU/GPU)
local models are usually smaller and less capable than large remote models

Using a local model is a practical decision, not a requirement.
Hardware and system constraints are part of the evaluation.

How to Use These Resources

Do not focus on terminology.

Focus on:

why different models give different answers
why no single model is ideal for all tasks
how platform choice and hardware constraints influence what is possible

These ideas should guide your observations during the project and your final reflections.