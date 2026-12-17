Manual correction of AI Memory Visualizer + Valgrind Tracer for Loic Ayrinhac
https://intranet.hbtn.io/corrections/1917000/correct

QA review sheet - "AI Memory Visualizer + Valgrind Tracer"

      You are QA reviewing: Loic Ayrinhac
      for the project AI Memory Visualizer + Valgrind Tracer
      .

        Loic Ayrinhac
          - layrinhac01-creator

           Last commit:

                15 days ago

           Message: "Fix compile error and store_add cleanup"
           Project repository: low_level_programming
             Tasks directory: ai_memory_visualizer_valgrind_tracer

    Mandatory tasks

      3. Peer Review Readiness Check

        ### Objective

Prepare your submission for **cross peer evaluation** by verifying that it demonstrates **real understanding of C memory behavior**, not just correct execution or tool usage.

This task exists so you can validate your own work **before** submitting it for review.

---

### Context

Your project will be evaluated by another student through **peer cross-review**.
Likewise, you will evaluate a peer’s submission.

The evaluation is **global and final**. Individual tasks are not scored separately.

Reviewers will not inspect every detail. They will decide, in a limited time, whether your analysis shows that you **understand what is happening in memory and why**.

If your explanations do not make your understanding obvious, your score will reflect that.

---

### What Reviewers Will Focus On

Reviewers will evaluate your work based on **reasoning quality**, not presentation.

Before submitting, make sure your work clearly demonstrates the following:

#### 1. Memory Model Understanding

* You clearly distinguish **stack vs heap** memory.
* You explain **when memory becomes invalid**.
* You do not imply that stack memory survives function return.
* You explicitly state **who owns heap memory and who must free it**.

Ask yourself:

> Could someone understand the lifetime of each object by reading my explanation?

---

#### 2. Pointer & Aliasing Reasoning

* You explicitly explain when multiple pointers refer to the **same memory**.
* You correctly identify **dangling pointers** and **use-after-free** situations.
* Your explanations do not contradict themselves.

Ask yourself:

> Could I explain why a pointer is invalid without running the program again?

---

#### 3. Valgrind Interpretation

* You correctly identify **what kind of issue** Valgrind reports.
* You explain **why that issue occurs**, not just that it occurs.
* You connect Valgrind output to a specific memory misuse in the code.

Ask yourself:

> If Valgrind output were removed, would my explanation still make sense?

---

#### 4. Crash Root Cause Explanation

* You explain segmentation faults as **deterministic results**, not accidents.
* You identify **what invalid access happens and when**.
* You avoid circular explanations like “it crashes because of a segfault”.

Ask yourself:

> Could I explain this crash at a whiteboard without tools?

---

#### 5. Critical Use of AI

* You document how AI was used.
* You identify at least one **AI mistake, omission, or limitation**.
* You explain why that AI output was incorrect or incomplete.

Ask yourself:

> Did I treat AI output as a hypothesis, or as authority?

---

### What Will *Not* Be Evaluated

You will **not** be evaluated on:

* Whether the code was fixed
* Whether Valgrind reports zero errors
* Whether you used AI or not
* Writing length, verbosity, or formatting style

Only **correctness, clarity, and depth of reasoning** matter.

---

### Time Constraint Awareness

Your peer reviewer will spend **no more than ~20 minutes** reviewing your work.

If your understanding is not visible quickly and clearly, it will not be inferred.

---

### Final Self-Check (Before Submission)

Before submitting, confirm that:

* [ ] Memory lifetimes are explicitly explained
* [ ] Pointer relationships and aliasing are clear
* [ ] Valgrind findings are interpreted, not pasted
* [ ] Crashes are explained causally
* [ ] AI usage is documented and critiqued

If any of these are missing or vague, revise before submission.

---

> This task is complete when you are confident that **another student can verify your understanding without asking you questions**.

        Memory Model Understanding (0–2): Evaluates whether the student correctly distinguishes stack vs heap, explains lifetimes, and uses ownership/responsibility concepts accurately.

Full score example: Clearly states which objects are stack-allocated vs heap-allocated, when they become invalid, and who must free heap memory.

Zero score example: Says stack memory persists after a function returns, or uses vague claims like “memory gets lost” without lifetime reasoning.

        Score (2 points):
          0

        Pointer & Aliasing Reasoning (0–2): Evaluates whether the student tracks pointer values and aliasing correctly, and can explain dangling pointers/use-after-free deterministically.

Full score example: Identifies when two pointers refer to the same allocation and explains how freeing through one makes the other dangling.

Zero score example: Treats aliased pointers as independent, or cannot explain why an access is invalid after free.

        Score (2 points):
          0

        Valgrind Interpretation Accuracy (0–2): Evaluates whether the student correctly classifies Valgrind findings (leak vs invalid read/write vs uninitialized use) and connects them to specific memory events in the code.

Full score example: Maps a Valgrind ‘invalid read’ to a concrete lifetime violation and explains the chain of events.

Zero score example: Pastes Valgrind output without explaining causes, or mislabels error types.

        Score (2 points):
          0

        Crash Root Cause Analysis (0–2): Evaluates whether the student explains a segmentation fault as a deterministic outcome, identifying the invalid access and why it is invalid at that execution point.

Full score example: Identifies NULL dereference vs use-after-return vs out-of-bounds and explains the causal chain from code to crash.

Zero score example: “It crashes because of segfault” or speculative explanations without a clear root cause.

        Score (2 points):
          0

        Critical Use of AI (0–2): Evaluates whether the student treats AI output as a hypothesis, verifies it, and identifies at least one AI mistake/omission or limitation relevant to the analysis.

Full score example: Quotes an AI claim, explains why it is wrong/incomplete, and provides the corrected reasoning.

Zero score example: Accepts AI explanations as authoritative with no critique or validation.

        Score (2 points):
          0

    Additional comment