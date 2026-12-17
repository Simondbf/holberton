Concept: AI Assistant Student Playbook
https://intranet.hbtn.io/concepts/1394

AI Assistant Student Playbook

    AI Assistant & Prompting — Student Guide

What the AI Companion is • What prompting is • Best practices • Minimal‑prompt playbook • “No‑time” quick start

TL;DR — the AI is a mentor, not a code printer. Prompting is how you ask. Good prompts are short, specific, and carry a signal (an error line, failing test, or tiny artifact). You stay in charge of the code.

I) What AI Assistant is (and isn’t)

AI mentor that sharpens how you work.
It uses the Socratic method to push your thinking: clarify requirements, design tests, rank hypotheses, and choose next steps. It already knows the Holberton context.

The Companion does: questions that unlock your reasoning, contract extraction, risk reviews, test planning, debug triage, doc pointers.
The AI won’t: write your code, hand over solutions, replace peer learning, or bless bad practices.
Why this matters: You graduate with habits seniors use: clear contracts, observable systems, reproducible experiments, honest post‑mortems.

Think of the AI like a very picky reviewer who wants evidence before opinions.

II) What prompting is in dev terms

Prompting = giving the model the right *problem framing* so it can help you decide what to do next.

A useful prompt usually contains:
1) What’s broken or unclear (one sentence)
2) A signal (copy the failing test name, error line, log snippet, version)
3) A tiny guess (“looks like a null check issue?”)
4) A specific ask (“What are my next two actions?” / “Give me testable acceptance checks.”)

This is not about writing essays — it’s about operational clarity.

III) Best practices that make AI useful (and fast)

Do
- Show a signal. Error line, test name, log line, trace id, metric. Signals anchor reality.
- Ask for a small outcome. “Next two actions”, “key acceptance checks”, “top pitfalls”.
- Keep one job per message. Design? Debug? Requirements? Pick one.
- Iterate with new signals. Run step 1 → paste the new tool output → re‑prioritize.
- Lock the learning. Add a regression test or note the pattern.

Don’t
- Paste your entire repo or 1,000 lines of logs.
- Ask for code or solutions (“just write it”). You lose the learning and context.
- Ignore warnings or flaky tests. They’re free clues.
- Treat AI as a shortcut. Treat it as a thinking accelerator.

If the answer doesn’t predict a tool signal (“you should now see X in the logs/types/tests”), ask for that prediction. No signal, no trust.

IV) “No‑time” quick start

You have a bug and 60 seconds? Use this pattern:
Problem:
Signal:
Guess:
Ask: what are my next two actions, and what should change if I’m right?

Examples

TypeScript:
Problem: build fails after a refactor. Signal: TS2345 'User | null' passed to 'User' at services/invite.ts:42. Guess: missing null check. Ask: next two checks + expected compiler signal.
Python:
Problem: script flaky. Signal: sometimes IndentationError (utils.py:27), sometimes ModuleNotFoundError when run from another folder. Guess: tabs/spaces + import path. Ask: two steps to make it deterministic + expected signal after step 1.
Requirements:
Problem: “cursor-based pagination” feels fuzzy. Signal: task text pasted. Guess: sort stability + next/prev tokens. Ask: key acceptance checks I can verify.

V) Minimal‑prompt playbook

The AI knows the rules/context. You focus on the problem.

1) Shell, C, Python & JS

Talk lie a human. One line of context, the exact error, one small question. No ceremony.

Heads‑up: pasting only the error ⇒ generic answers. Add a sentence about what you were doing and ask a small, concrete question. That’s it.

a) Shell (bash)

Before
Permission denied. Help?

Better
I just cloned the project and tried to run ./deploy.sh but I get “Permission denied”.
I’m on Ubuntu and didn’t edit the file.
What would you check first to make this executable without changing the script content?

b) C

Before
My C program crashes (segfault). Why?

Better
My C program segfaults when I run it without args (./app). With one arg it works.
I’m probably using argv[1] without checking.
If you were me, would you start with a gdb backtrace or a quick printf, and what line should I inspect first?

c) Python

Before
ModuleNotFoundError: No module named 'requests'

Better
Running the script gives “ModuleNotFoundError: No module named 'requests'”.
I’m using a virtualenv (I think) in VS Code; local terminal shows Python 3.11.
What’s the fastest way to confirm which interpreter the script uses and fix the env so ‘requests’ is available?

d) JavaScript (frontend/React)

Before
TypeError: Cannot read properties of undefined (reading 'map')

Better
My React page crashes with “Cannot read properties of undefined (reading 'map')”.
This happens right after a fetch; maybe the data hasn’t loaded yet.
How would you quickly tell if it’s timing vs. wrong data shape, and what’s one small guard you’d add to confirm?

Tiny reminder

Just pasting the error = generic answer.
One line of context + the exact error + one small question → better help.

2) Requirements feel fuzzy (cursor‑based pagination)

Before
What is cursor pagination?

After
About to build cursor‑based pagination. Short brief pasted below.
Can you help me turn this into a tiny checklist I can actually verify (order, next/prev, empty page, invalid cursor…)? What would you include?

3) Concept confusion (Idempotency vs Retries)

Before
Explain idempotency?

After
I keep mixing up idempotency and retries — in my head “retries make it idempotent.”
What’s the cleanest way to separate them? Give me one real example where retries made things worse, and one doc section I can read later.

4) Design sanity check (rate‑limiting /auth)

Before
How do I add rate limiting?

After
Plan for /auth: burst 10/s, sustained 2/s on Redis; send X‑RateLimit-* headers.
Where do people usually shoot themselves in the foot here? Give me the two pitfalls to watch and two quick tests before I ship.

5) Computing culture (UNIX philosophy → habits)

Before
UNIX philosophy?

After
Give me the UNIX philosophy without the museum tour: turn a few principles into daily habits I can try this week, plus a couple of “don’ts” to avoid.
Keep it short.

6) Flaky upload test (mini dialogue)

You
File upload test is flaky: sometimes 200, sometimes 400. Proxy logs the 400; the app sometimes doesn’t even see the request.
Sounds like a body‑size limit. If you were me, what would you try first?

You
I bumped the proxy logs and saw “client intended to send too large body” around 1MB.
Cool, what’s the last sanity check you’d do and one test I should keep?

Tiny starters you can reuse

Debug
I’m stuck on . I see this: “” at .
If you were me, what would you try first?

Make it testable
I need a short checklist I can actually verify for . Here’s the brief.
What would you include so I can tick things off confidently?

Sanity‑check a design
Quick gut‑check on this plan: <3–5 bullets>.
What smells off, and what would you test before writing code?

Separate two concepts
I keep mixing up < A > and < B >. What’s the quickest, practical way to tell them apart?
Give me one case where confusing them bites you.

Capture the lesson
We fixed it. The one log that mattered was "< line >".
Help me write a one‑liner root cause and the simplest test to prevent a repeat.

Final reminder

Again, Keep it like a chat with a senior sitting next to you: one short setup line, the thing you saw, one small question.
Copy‑pasting the error alone won’t get you far.

VI) Language‑agnostic debug/testing ladder

Spec/Contract — what’s promised? (assignment/API/library)
Lint/Types/Static analysis — fast catches first.
Build/Compile — warnings are signals.
Unit/Integration tests — reproduce → isolate.
Runtime tools — debugger/profiler/tracer.
Logs/Tracing/Monitoring — follow the symptom to the component.
Post‑mortem — add a test/guardrail so it doesn’t return.

The AI keeps you on the ladder; don’t skip steps because “I have a hunch”.

VII) Quick etiquette & safety

No secrets/PII in prompts. Treat the Companion like a public channel.
Verify claims with tools and docs. If unsure, ask it to cite the section.
Keep artifacts minimal but real. 1–3 lines beat a wall of logs.
Own the code. If you can’t explain it to a peer, it’s not done.

VIII) FAQ

“Can I paste big files?” Paste only the slice with the signal.
“Can it debug without logs?” You’ll get guesses. Logs/tests turn guesses into proof.
“Can I ask for code?” No. Ask for next steps, contracts, tests, risks.
“I’m still stuck.” Tighten the signal (“same error, new line”, “here’s the failing case”), then ask for the next two actions again.

IX) One‑page summary (for your wall)

Talk like this:

Problem | Signal | Tiny guess | Ask

Good asks:
- “Next two actions + expected tool signal.”
- “Acceptance checks I can verify.”
- “Top pitfalls + two tests to prove I’m safe.”
- “Separate concepts A vs B, one harmful example, one doc section.”

Always finish with: add a test / note the pattern.

You write the code. The AI Assistant sharpens the way you think. That’s how you get fast and trustworthy.