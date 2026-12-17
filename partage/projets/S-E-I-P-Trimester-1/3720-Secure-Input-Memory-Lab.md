Project: Secure Input & Memory Lab
https://intranet.hbtn.io/projects/3720

## Introduction and Context

Memory safety issues remain one of the most common and critical sources of vulnerabilities in systems written in C and C++. Buffer overflows, use-after-free bugs, and memory leaks are not abstract academic problems: they are the root cause of real-world security incidents, crashes, and undefined behavior.

In this laboratory project, you will work with **intentionally vulnerable C programs** that misuse memory and input handling. Your task is to **detect**, **analyze**, and **patch** these issues using a combination of:

* Manual code inspection
* Runtime analysis with **Valgrind**
* Structured reasoning about ownership, lifetimes, and bounds
* AI-assisted explanations to articulate *why* a bug exists and *how* it was fixed

The focus of this project is **not** to write new features, but to develop the discipline required to reason about memory correctness and security. You will finish the lab by producing a concise technical report explaining the vulnerabilities found, the tools used, and the corrections applied.

This project intentionally simulates a common professional scenario: inheriting unsafe legacy code and being responsible for making it safer without changing its external behavior.

---

## Learning Objectives

By completing this project, you should be able to:

* Identify common memory safety vulnerabilities in C programs (buffer overflows, dangling pointers, leaks).
* Use Valgrind to detect invalid memory accesses and memory leaks.
* Reason precisely about pointer ownership, allocation lifetimes, and deallocation responsibilities.
* Apply safer input-handling strategies to replace insecure patterns.
* Patch memory-related bugs without introducing new regressions.
* Explain memory errors clearly, using correct technical vocabulary.
* Use AI tools critically to support analysis and documentation, not as a replacement for understanding.

---

## Resources

You are expected to consult the following resources during the lab:

* Valgrind Documentation
  [https://valgrind.org/docs/manual/manual.html](https://valgrind.org/docs/manual/manual.html)
* OWASP – C/C++ Security Considerations (General Reference)
  [https://owasp.org/www-community/attacks/](https://owasp.org/www-community/attacks/)
* CERT C Secure Coding Standard (Selected Sections)
  [https://wiki.sei.cmu.edu/confluence/display/c](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/)
* Linux manual pages (`man malloc`, `man free`, `man fgets`, `man scanf`, `man strncpy`)

AI tools may be used **only** to help explain findings and validate reasoning. Blindly applying AI-generated fixes is strongly discouraged and will likely lead to incorrect patches.

---

## Source Code

Download and use the following source code for this project: [https://github.com/hbtn-edu/secure-input-memory-lab/archive/refs/heads/main.zip](https://github.com/hbtn-edu/secure-input-memory-lab/archive/refs/heads/main.zip)

### Setup Requirements

You'll work with the provided codebase.

```
secure-input-memory-lab/
  src/
    (provided .c and .h files)
  README.md
```

Compile the program using strict warnings.

```
-std=gnu89 -Wall -Wextra -Werror -pedantic -g
```

Use `-fsanitize=address` as optional exploration

---

This lab is intentionally uncomfortable. If you feel uncertain while reasoning about memory, that is expected and appropriate.
What matters is whether you can **systematically reduce uncertainty** using tools, careful analysis, and precise thinking.

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Vulnerable Code Familiarization (Baseline & Risk Identification)
                  Memory Error Detection with Valgrind (Evidence & Classification)
                  Unsafe Input & Buffer Overflow Analysis (Exploitability Reasoning + Safer Design Plan)
                  Dangling Pointers & Memory Lifetime Analysis (Ownership, Scope, and Validity)
                  Patching and Hardening (Fixes + Regression Proof)
                  AI-Assisted Commentary (Validate Reasoning, Not Code)
                  Final Integrative Evaluation

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Vulnerable Code Familiarization (Baseline & Risk Identification)

    ### Context

Memory vulnerabilities in C often exist long before any tool reports them. Programs may compile successfully, run without crashing, and still rely on unsafe assumptions about input size, memory ownership, or pointer lifetime.

Before using dynamic analysis tools, you must first understand:

* What the program does
* Where input enters the system
* How data flows between modules
* Which invariants are assumed but not enforced

This task focuses on disciplined observation and reasoning using the **provided base bundle only**.

You will compile and execute the program, inspect the source code carefully, and analyze potential risk areas. You will **not** modify the code in this task.

Your understanding will be evaluated through a multiple-choice quiz.

---

### Objective

You will:

* Compile the provided C programs using strict compiler warnings.
* Execute them with controlled baseline inputs.
* Analyze the code to identify and document likely memory- and input-related risk areas without drawing premature conclusions.

---

### Relevant CERT Sections:

- EXP33-C – Do not read uninitialized memory
- EXP34-C – Do not dereference null pointers
- ENV30-C – Do not rely on unspecified behavior

---

### Instructions

1. Compile the program using strict warnings.

2. Execute it with:
	* A normal expected input
	* A boundary-style input (short input, empty input, or unusually long input)

> You are not expected to stress or break the program yet.

3. Read all source files carefully.

4. Identify:
	* All input sources
	* All stack-allocated buffers
	* All dynamic allocations
	* Where pointers are passed across functions

5. Think about:
	* Whether input size is enforced
	* Whether ownership is clearly defined
	* Whether assumptions are explicit or implicit

You are encouraged to:

* Trace how `username` is read and propagated.
* Compare buffer sizes to possible input lengths.
* Ask: *What condition would violate this assumption?*
* Ask: *Who owns this memory?*

You must not:

* Modify the code.
* Patch anything.
* Run Valgrind yet.

### Hints

* Compiler warnings often correlate with real defects, even if execution appears correct.
* If you cannot clearly justify *why* something is risky, do not list it.
* Ambiguity in ownership or bounds is more important than stylistic issues.

      Score of the task

              7

            /7

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Which function is the primary entry point for external user-controlled data?

                        My answers:

                                    read_username

                        Question 2:
                          (1 point)

                          Correct

                      In the base bundle, which of the following best describes the stack buffer used during input reading?

                        My answers:

                                    Its size is fixed and independent of input length

                        Question 3:
                          (1 point)

                          Correct

                      If the user enters a string longer than the stack buffer used in input reading, which of the following is the most accurate outcome?

                        My answers:

                                    Memory outside the buffer may be overwritten

                        Question 4:
                          (1 point)

                          Correct

                      After `session_create` stores the `username` pointer inside the session structure, what important design question arises?

                        My answers:

                                    Which component is responsible for freeing the memory

                        Question 5:
                          (1 point)

                          Correct

                      If two different parts of the program both assume they are responsible for freeing the same pointer, what risk is introduced?

                        My answers:

                                    Double-free

                        Question 6:
                          (1 point)

                          Correct

                      Why is running the program successfully with a short username insufficient to conclude that input handling is safe?

                        My answers:

                                    Because successful execution does not test boundary conditions

                        Question 7:
                          (1 point)

                          Correct

                      In the base bundle, what makes the input handling especially risky before any dynamic analysis?

                        My answers:

                                    Input size is not explicitly bounded

        ×
        Students who are done with "0. Vulnerable Code Familiarization (Baseline & Risk Identification)"

      1. Memory Error Detection with Valgrind (Evidence & Classification)

    ## Memory Error Detection with Valgrind (Evidence & Classification)

### Context

Many memory bugs in C do not immediately crash the program. Instead, they silently corrupt memory and only manifest under specific execution paths. Dynamic analysis tools like **Valgrind (Memcheck)** instrument the program at runtime to detect:

* Invalid reads and writes
* Use-after-free
* Use of uninitialized memory
* Memory leaks

This task is about transforming raw Valgrind output into structured reasoning. You are not fixing anything yet. You are learning to:

* Interpret error categories correctly
* Separate primary errors from cascaded ones
* Correlate stack traces to source code
* Understand leak severity levels

---

### Relevant CERT Sections:

- MEM30-C – Do not access freed memory
- MEM31-C – Free dynamically allocated memory exactly once
- MEM35-C – Allocate sufficient memory for an object
- EXP33-C – Do not read uninitialized memory

---

### Instructions

Using the provided codebase, perform the following steps:

1. Compile the program with debug symbols enabled.
2. Run the program under Valgrind using **Memcheck** with options that maximize debugging value.
3. Execute at least:

     * One normal input
     * One boundary-style input (longer input than typical use)
4. Observe:

     * The first invalid access reported
     * Whether memory leaks are reported
     * Whether any use-after-free appears
     * The stack traces for each reported issue
5. Identify:

     * The category of each issue
     * Which source file and function is referenced
     * Whether the error appears input-dependent

You must not:

* Modify the code
* Silence Valgrind
* Change program logic
* Patch anything

You are encouraged to:

* Compare baseline vs boundary input behavior
* Look at the *first* invalid access before analyzing secondary errors
* Trace stack traces back to specific lines

---

### Hints

* If Valgrind output is noisy, focus on the **first** invalid access error in the log; later errors may be downstream effects.
* “Still reachable” memory is not always a bug; “definitely lost” usually is.
* If a crash occurs without Valgrind, rerun under Valgrind with the same input to capture the stack trace.

      Score of the task

              8

            /8

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      When Valgrind reports:

> “Invalid write of size 1”

What does this most directly indicate?

                        My answers:

                                    The program wrote outside the bounds of a valid memory region

                        Question 2:
                          (1 point)

                          Correct

                      If multiple memory errors appear in one execution, what is the most correct debugging strategy?

                        My answers:

                                    Focus on the first invalid access reported and retest

                        Question 3:
                          (1 point)

                          Correct

                      Valgrind reports:

> “Invalid read” occurring after `free()` was called on the same pointer.

Which category best describes this?

                        My answers:

                                    USEAFTERFREE

                        Question 4:
                          (1 point)

                          Correct

                      If Valgrind reports “Definitely lost: 32 bytes in 1 blocks,” what does this mean?

                        My answers:

                                    Memory was allocated but no pointer remains to free it

                        Question 5:
                          (1 point)

                          Correct

                      If a boundary input produces an “Invalid write” but the normal input does not, what is the most reasonable interpretation?

                        My answers:

                                    The error is likely input-size dependent

                        Question 6:
                          (1 point)

                          Correct

                      If Valgrind reports “Still reachable” memory at exit, which statement is most accurate?

                        My answers:

                                    It may or may not indicate a real issue depending on ownership design

                        Question 7:
                          (1 point)

                          Correct

                      If Valgrind shows an invalid read inside `printf` but the stack trace points to user code earlier, what is the most likely explanation?

                        My answers:

                                    The invalid read originated earlier and propagated to printf

                        Question 8:
                          (1 point)

                          Correct

                      If Valgrind reports no errors for tested inputs, what is the safest conclusion?

                        My answers:

                                    The tested execution paths showed no detected errors

         Get a sandbox

        ×
        Students who are done with "1. Memory Error Detection with Valgrind (Evidence & Classification)"

    ×Recommended Sandboxes

      2. Unsafe Input & Buffer Overflow Analysis (Exploitability Reasoning + Safer Design Plan)

    ### Context

Buffer overflows arise from violated invariants — specifically when:

```
maximum_possible_input_size > buffer_capacity
```

In C, safety depends on:

* Explicit bounds enforcement
* Correct null termination guarantees
* Matching allocation sizes to validated lengths
* Understanding where overflow occurs (stack vs heap)
* Identifying when corruption occurs before subsequent logic executes

In this task, you must reason about the base bundle’s input path and determine precisely:

* Where overflow is possible
* Under what numeric condition
* Whether the risk exists before heap allocation
* What invariants are missing

You must not modify the code.

This task focuses on **unsafe input paths and overflow risk** through evidence-driven reasoning. You will not patch yet.
Instead, you will produce a precise analysis and a clear hardening plan that you will implement later.

---

#### Relevant CERT Sections:

- ARR30-C – Do not form or use out-of-bounds pointers or array subscripts
- ARR37-C – Ensure that array indices are within valid range
- STR31-C – Ensure storage for strings includes space for the null terminator
- FIO42-C – Ensure input functions do not result in buffer overflows

---

### Instructions

1. Identify every stack-allocated buffer involved in input handling.
2. Determine its exact size.
3. Analyze how input is read and stored.
4. Identify numeric overflow boundaries.
5. Determine whether heap allocation plays any protective role.
6. Evaluate whether safety depends on assumptions or enforced invariants.

---

### Hints

* Reason using invariants: “buffer size is X; input may be unbounded; overflow when …”
* If a Valgrind log reports an invalid write, treat it as evidence, then locate the specific code path and condition.
* If you cannot derive a numeric bound from the code, state that and explain why.

      Score of the task

              9

            /9

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      Assume the program declares:

```c
char buffer[32];
scanf("%s", buffer);
```

Which statement most precisely defines when stack overflow becomes possible?

                        My answers:

                                    When input length >= 32 characters

                        Question 2:
                          (1 point)

                          Correct

                      **Select all correct options.**

For the stack overflow to actually corrupt adjacent memory, which conditions must hold?

                        My answers:

                                    The input function does not limit width

                                    The user provides input length >= buffer size

                                    There are writable objects adjacent in the stack frame

                        Question 3:
                          (1 point)

                          Correct

                      The program copies the stack buffer into heap memory using:

```c
username = malloc(strlen(buffer) + 1);
strcpy(username, buffer);
```

Why does this not mitigate the primary overflow risk?

                        My answers:

                                    Because corruption may have already occurred during input reading

                        Question 4:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which invariants must be enforced to guarantee safe stack-based string input?

                        My answers:

                                    Maximum input length <= buffer_size − 1

                                    Input is validated before writing into buffer

                                    Null terminator is guaranteed inside buffer bounds

                                    Width specifier matches buffer_size − 1

                        Question 5:
                          (1 point)

                          Correct

                      If overflow only occurs when the input exceeds a fixed threshold, the vulnerability is best described as:

                        My answers:

                                    Input-size-dependent

                        Question 6:
                          (1 point)

                          Correct

                      **Select all correct options.**

If a stack overflow occurs in this program, which outcomes are technically possible?

                        My answers:

                                    Silent corruption of local variables

                                    Corruption of function return address

                                    Modification of pointer values later used in heap logic

                        Question 7:
                          (1 point)

                          Correct

                      Why is testing only short inputs insufficient to validate input safety?

                        My answers:

                                    Because short inputs do not exercise the size invariant boundary

                        Question 8:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which design changes would eliminate the overflow risk without altering program behavior?

                        My answers:

                                    Using a width specifier in the input function

                                    Validating input length before writing

                                    Allocating input dynamically based on validated length

                        Question 9:
                          (1 point)

                          Correct

                      Which statement most accurately describes the relationship between stack overflow and heap allocation in this program?

                        My answers:

                                    Stack overflow risk exists independently of heap logic

         Get a sandbox

        ×
        Students who are done with "2. Unsafe Input & Buffer Overflow Analysis (Exploitability Reasoning + Safer Design Plan)"

    ×Recommended Sandboxes

      3. Dangling Pointers & Memory Lifetime Analysis (Ownership, Scope, and Validity)

    ### Context

Not all memory errors are caused by overflow. Some of the most dangerous bugs arise when:

* Memory is freed too early
* Memory is freed by the wrong owner
* A pointer remains accessible after its lifetime ends
* Ownership rules are implicit instead of explicit

These bugs may not crash immediately. They may:

* Corrupt unrelated logic
* Appear only under specific execution paths
* Be detected only by dynamic analysis

In this task, you will analyze the **base bundle** to reason about:

* Who owns dynamically allocated memory
* When memory becomes invalid
* Whether multiple components assume ownership
* Whether a pointer is used after being freed

You must not modify the code.

---

### Relevant CERT Sections:

- MEM30-C – Do not access freed memory
- MEM31-C – Free dynamically allocated memory exactly once
- MEM34-C – Only free memory allocated dynamically
- EXP39-C – Do not access objects through incompatible pointer types

---

### Instructions

Using the base bundle:

1. Identify every dynamic allocation (`malloc`).
2. Determine which function performs each allocation.
3. Identify where each allocated object is freed.
4. Trace pointer propagation across modules.
5. Determine:
	* Whether ownership is clearly defined
	* Whether double-free is possible
	* Whether use-after-free is possible
	* Whether lifetime depends on call order

You are encouraged to ask:

* Who allocates this memory?
* Who frees it?
* Is ownership transferred explicitly or implicitly?
* What happens if call order changes?
* What happens if one function assumes ownership but another also frees?

---

### Hints (non-solutions)

* If two functions both believe they own the same allocation, that is already a bug—even if it “works.”
* A pointer does not need to be dereferenced to be dangerous; merely being accessible after free is a design flaw.
* Error paths are often where ownership assumptions break first.

      Score of the task

              10

            /10

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      If a pointer is allocated in one function, stored inside a struct, and then freed in a different function without clearly transferring ownership, what design flaw is present?

                        My answers:

                                    Ownership ambiguity

                        Question 2:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which conditions can lead to a double-free in the base bundle design?

                        My answers:

                                    A function frees memory it did not allocate

                                    Ownership is not explicitly defined

                                    Both main and another module free the same dynamically allocated pointer

                        Question 3:
                          (1 point)

                          Correct

                      If a pointer is freed inside `session_destroy`, but the original pointer is later accessed in `main`, what category of bug is this?

                        My answers:

                                    USEAFTERFREE

                        Question 4:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which statements are true about pointer lifetime?

                        My answers:

                                    A pointer copied into multiple variables creates shared ownership risk

                                    A pointer becomes invalid immediately after free() is called on it

                        Question 5:
                          (1 point)

                          Correct

                      If two modules both believe they are responsible for freeing the same allocation, what is the most accurate characterization?

                        My answers:

                                    Undefined behavior risk

                        Question 6:
                          (1 point)

                          Correct

                      **Select all correct options.**

In the base bundle’s structure, use-after-free becomes possible when:

                        My answers:

                                    The original pointer is used after the struct is destroyed

                                    Call order allows access after destruction

                                    A pointer stored in a struct is freed during struct destruction

                        Question 7:
                          (1 point)

                          Correct

                      Which principle most reliably prevents dangling pointer errors?

                        My answers:

                                    The allocator defines and documents ownership responsibility

                        Question 8:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which behaviors increase the likelihood of subtle lifetime bugs?

                        My answers:

                                    Sharing raw pointers across modules

                                    Implicit ownership transfer

                                    Freeing memory in multiple conditional branches

                                    Failing to define destruction order

                        Question 9:
                          (1 point)

                          Correct

                      If a pointer is freed inside a destroy function but not set to `NULL`, what remains true?

                        My answers:

                                    The pointer is invalid, even if its value appears unchanged

                        Question 10:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which design strategies eliminate ownership ambiguity?

                        My answers:

                                    Ensuring only the allocator frees the memory

                                    Explicitly documenting which function frees allocated memory

                                    Avoiding shared mutable ownership

        ×
        Students who are done with "3. Dangling Pointers & Memory Lifetime Analysis (Ownership, Scope, and Validity)"

      4. Patching and Hardening (Fixes + Regression Proof)

    ### Context

Analysis is only valuable if it leads to correct, stable changes. In C, “fixing” a bug can easily introduce new ones: changing ownership rules can cause double frees, tightening input validation can break expected behavior, and silencing Valgrind without understanding the root cause often leaves vulnerabilities in place.

Fixing memory issues is not about silencing tools — it is about enforcing **explicit safety rules**.

A correct patch must:

* Enforce size invariants
* Define and respect ownership
* Prevent use-after-free
* Avoid introducing new defects
* Preserve intended behavior

A weak patch:

* Adds random `free()` calls
* Enlarges buffers without enforcing limits
* Fixes symptoms but not root causes
* Breaks valid execution paths

In this task, you must modify the **base bundle** to eliminate:

* Stack overflow risk
* Ownership ambiguity
* Use-after-free or double-free potential

You must then:

1. Recompile the program.
2. Re-run the same input cases as before.
3. Re-run Valgrind.
4. Confirm that the previous memory errors are eliminated.
5. Ensure no new memory errors were introduced.

---

---

### Relevant CERT Sections:

- MEM35-C – Allocate sufficient memory for an object
- STR31-C – Guarantee space for string data and terminator
- ERR33-C – Detect and handle standard library errors
- FIO37-C – Do not assume input functions read complete lines

---

### Instructions

1. Implement bounded input handling.
2. Enforce a consistent ownership rule.
3. Ensure exactly one component frees each allocation.
4. Re-run Valgrind with previous inputs.
5. Confirm behavior remains correct.

You must not:

* Remove functionality.
* Silence Valgrind artificially.
* Ignore new warnings.
* Introduce defensive code without reasoning.

---

### Hints

* Prefer explicit lengths and validated conversions over assumptions.
* If Valgrind still reports errors, locate the earliest one in the log and fix causes, not symptoms.

      Score of the task

              10

            /10

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      A correct fix for the stack overflow in the base bundle must primarily enforce:

                        My answers:

                                    Explicit input length bounds

                        Question 2:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which changes enforce a size invariant rather than merely reducing risk?

                        My answers:

                                    Adding a width specifier matching buffer size − 1

                                    Validating input length before copying

                                    Dynamically allocating input after validating length

                        Question 3:
                          (1 point)

                          Correct

                      If ownership ambiguity caused a double-free risk, the correct hardening principle is:

                        My answers:

                                    Ensure exactly one clearly defined owner frees each allocation

                        Question 4:
                          (1 point)

                          Correct

                      **Select all correct options.**

After patching, proper verification requires:

                        My answers:

                                    Running the same test inputs as before

                                    Ensuring behavior remains functionally correct

                                    Comparing Valgrind results before and after

                                    Checking for new memory errors

                        Question 5:
                          (1 point)

                          Correct

                      If a patch removes a use-after-free but introduces a memory leak, what does this indicate?

                        My answers:

                                    Ownership rules are still inconsistent

                        Question 6:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which actions are examples of tool-driven (incorrect) patching rather than rule-driven patching?

                        My answers:

                                    Adding free() calls until Valgrind reports no leaks

                                    Removing calls to destroy functions

                                    Enlarging buffers without adding bounds

                        Question 7:
                          (1 point)

                          Correct

                      Why must the same input cases be used before and after patching?

                        My answers:

                                    To confirm behavior remains consistent and comparable

                        Question 8:
                          (1 point)

                          Correct

                      **Select all correct options.**

A strong hardening patch should satisfy which properties?

                        My answers:

                                    Eliminates previous memory errors under tested inputs

                                    Preserves intended functional behavior

                                    Introduces no new invalid accesses

                                    Removes dynamic allocation entirely

                        Question 9:
                          (1 point)

                          Correct

                      If Valgrind still reports an “Invalid read” after patching, the correct next action is:

                        My answers:

                                    Investigate the first reported invalid access

                        Question 10:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which statements best describe the goal of hardening in this task?

                        My answers:

                                    Replace unsafe assumptions with enforced invariants

                                    Make ownership explicit

                                    Eliminate undefined behavior under tested inputs

        ×
        Students who are done with "4. Patching and Hardening (Fixes + Regression Proof)"

      5. AI-Assisted Commentary (Validate Reasoning, Not Code)

    ## AI-Assisted Commentary (Validate Reasoning, Not Code)

### Context

AI tools can:

* Summarize memory errors
* Suggest explanations
* Propose design improvements

They can also:

* Hallucinate root causes
* Overstate exploitability
* Suggest incorrect fixes
* Ignore evidence

In memory safety work, **confidence is not correctness**.

This task evaluates whether you can:

* Provide AI with structured evidence
* Ask precise technical questions
* Detect unsupported or incorrect claims
* Validate AI output against real logs and code

---

### Relevant CERT Sections:

- ENV30-C – Do not rely on unspecified behavior
- EXP33-C – Do not read uninitialized memory
- MEM30-C – Do not access freed memory

---

### Instructions

Using your patched version of the base bundle:

1. Select one memory issue you identified earlier.
2. Extract:

     * A short Valgrind snippet (not the entire log)
     * The relevant source file and function
     * The triggering input condition
3. Provide this information to an AI tool.
4. Ask the AI to:

     * Explain the root cause
     * Classify the memory issue
     * Identify residual risks after patching
5. Evaluate the AI response:

     * Which claims match evidence?
     * Which claims are unsupported?
     * Which claims are incorrect?
     * Did the AI overgeneralize?

You must not:

* Blindly apply AI suggestions.
* Accept exploitability claims without evidence.
* Provide incomplete context and blame AI for confusion.

---

### Hints

* AI responses tend to be strongest when you provide: error category, stack trace lines, and the minimal code context.
* If the AI gives generic advice (“use safer functions”), downgrade it unless it maps clearly to your evidence.
* Treat confident statements without citations to your evidence as suspect by default.

      Score of the task

              10

            /10

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      If an AI states, “This vulnerability allows arbitrary code execution,” but your evidence only shows an input-dependent overflow without control-flow analysis, what is the correct response?

                        My answers:

                                    Reject the claim as unsupported by provided evidence

                        Question 2:
                          (1 point)

                          Correct

                      **Select all correct options.**

A technically strong AI explanation should:

                        My answers:

                                    Reference the specific Valgrind category provided

                                    Identify exact file:function locations

                                    Distinguish between confirmed and hypothetical behavior

                                    Align with the stack trace evidence

                        Question 3:
                          (1 point)

                          Correct

                      If AI correctly identifies a use-after-free but incorrectly attributes it to the wrong function, this should be classified as:

                        My answers:

                                    Partially correct

                        Question 4:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which behaviors indicate unsafe AI usage?

                        My answers:

                                    Accepting AI explanations without checking logs

                                    Applying suggested fixes without verifying ownership rules

                                    Providing incomplete context to AI

                        Question 5:
                          (1 point)

                          Correct

                      Why must AI claims be validated against actual execution evidence?

                        My answers:

                                    Because AI explanations are probabilistic, not authoritative

                        Question 6:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which statements reflect proper AI-assisted engineering practice?

                        My answers:

                                    Treat AI responses as hypotheses

                                    Reject AI claims lacking evidence

                                    Use AI to generate structured questions

                                    Verify AI reasoning against stack traces

                        Question 7:
                          (1 point)

                          Correct

                      If AI suggests “replace all dynamic allocation with global variables” to avoid memory bugs, the most accurate evaluation is:

                        My answers:

                                    Conceptually flawed simplification

                        Question 8:
                          (1 point)

                          Correct

                      **Select all correct options.**

Which risks are specific to AI usage in memory safety analysis?

                        My answers:

                                    Hallucinated exploit scenarios

                                    Overgeneralized security impact claims

                                    Confident but incorrect root-cause explanations

                                    Incorrect classification of Valgrind categories

                        Question 9:
                          (1 point)

                          Correct

                      What is the safest default stance toward AI-generated technical claims?

                        My answers:

                                    Treat as unverified until validated

                        Question 10:
                          (1 point)

                          Correct

                      **Select all correct options.**

A student demonstrates mature AI-assisted reasoning when they:

                        My answers:

                                    Identify unsupported claims explicitly

                                    Reject vague or exaggerated language

                                    Distinguish evidence-based conclusions from speculation

                                    Confirm claims using actual logs

         Get a sandbox

        ×
        Students who are done with "5. AI-Assisted Commentary (Validate Reasoning, Not Code)"

    ×Recommended Sandboxes

      6. Final Integrative Evaluation

    ### Context

This laboratory focused on:

* Buffer overflow invariants
* Input validation boundaries
* Memory ownership and lifetime
* Use-after-free and double-free reasoning
* Leak classification
* Valgrind interpretation
* Rule-based patching
* Critical evaluation of AI explanations

The goal of this final evaluation is to measure **conceptual mastery and transfer ability**, not recall of the specific base bundle.

You will analyze new code snippets and scenarios that require applying the principles learned throughout the lab.

This evaluation replaces the traditional final written report.

---

### Evaluation Format

* Team-based (max. 2 students)
* Multiple-choice (single and multiple selection)
* Code snippets and scenario-based questions
* Concept integration across all lab topics
* Automatically graded
* No manual review

---

### Time Constraints

* Each question has an individual time limit (90–120 seconds depending on complexity).
* Once time expires, the question is locked.
* Once you submit an answer, you **cannot return to the question**.
* There is no total quiz time limit — timing is enforced per question.

The time limit is intentionally designed to:

* Allow careful reading and discussion
* Prevent external research
* Prevent use of AI tools
* Encourage conceptual fluency

---

### Allowed and Prohibited Actions

#### Allowed

* Discussion between the two team members assigned to this submission.
* Use of personal notes created during the lab.
* Careful reasoning and elimination of options.

#### Prohibited

* Using AI tools (ChatGPT, Copilot, etc.)
* Searching online resources (Google, StackOverflow, etc.)
* Consulting other teams
* Sharing answers between teams
* Copying content from external materials
* Reproducing prior quiz questions or distributing them

Violation of these rules invalidates the evaluation.

---

### Scope of the Questions

The questions may include:

* Small C code snippets
* Valgrind output excerpts
* Ownership scenarios
* Patch comparison cases
* Input validation reasoning
* Leak category interpretation
* AI claim evaluation scenarios

Questions are **not tied to the exact base bundle**, but rely on the same conceptual foundations.

You must apply principles, not memorize patterns.

---

### Expectations

You are expected to:

* Identify violated invariants
* Reason about stack vs heap behavior
* Recognize lifetime violations
* Distinguish between root causes and symptoms
* Evaluate patch quality
* Detect overgeneralized or unsupported claims
* Interpret Valgrind categories precisely

You are not expected to:

* Write code
* Patch snippets
* Produce exploit payloads
* Recall exact memory addresses

---

### Strategic Advice

Because you cannot return to previous questions:

* Read carefully.
* Identify the invariant being tested.
* Eliminate clearly incorrect options.
* Discuss reasoning explicitly with your teammate.
* Commit confidently once the reasoning is sound.

Avoid guessing based on familiarity — reason based on principles.

---

### Evaluation Objective

This assessment measures whether you can:

* Transfer memory safety concepts to unseen code
* Think under mild time pressure
* Defend reasoning through discussion
* Apply invariant-based thinking consistently

A strong performance indicates readiness for more advanced systems and security work.

      Score of the task

              36

            /50

              pts

              72.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      ```c
char buf[16];
scanf("%s", buf);
```

Which condition produces overflow?

                        My answers:

                                    Input length >= 16

                        Question 2:
                          (1 point)

                          Incorrect

                      ```c
char *p = malloc(32);
strncpy(p, input, 32);
printf("%s", p);
```

Which issues may exist?
**Select all correct options.**

                        My answers:

                                    Missing null-termination

                                    Leak

                                    Potential read beyond allocation

                          Correct answer:

                                    Missing null-termination

                                    Potential read beyond allocation

                        Question 3:
                          (1 point)

                          Incorrect

                      ```c
char *f() {
    char tmp[20];
    fgets(tmp, sizeof(tmp), stdin);
    return tmp;
}
```

Primary issue?

                        My answers:

                                    Returning pointer to invalid stack memory

                          Correct answer:

                        Question 4:
                          (1 point)

                          Incorrect

                      Which actions enforce a true size invariant?
**Select all correct options.**

                        My answers:

                                    Using malloc without validation

                                    Adding width specifier in input

                                    Validating length before copy

                          Correct answer:

                                    Adding width specifier in input

                                    Allocating after validating input length

                                    Validating length before copy

                        Question 5:
                          (1 point)

                          Correct

                      ```c
char *p = malloc(16);
free(p);
printf("%s", p);
```

Bug category?

                        My answers:

                                    Use-after-free

                        Question 6:
                          (1 point)

                          Correct

                      Two modules both call `free()` on the same pointer. Possible outcomes?
**Select all correct options.**

                        My answers:

                                    Double-free

                                    Silent corruption

                                    Undefined behavior

                        Question 7:
                          (1 point)

                          Incorrect

                      Valgrind reports:

```
Invalid read of size 4
Address 0x0 is not stack'd, malloc'd or (recently) free'd
```

Most precise cause?

                        My answers:

                                    Heap overflow

                          Correct answer:

                                    Null pointer dereference

                        Question 8:
                          (1 point)

                          Correct

                      Which properties characterize use-after-free?
**Select all correct options.**

                        My answers:

                                    Pointer was freed

                                    Pointer still accessible

                                    Access after free

                        Question 9:
                          (1 point)

                          Correct

                      Increasing a buffer from 32 to 128 without input validation:

                        My answers:

                                    Reduces probability but does not enforce invariant

                        Question 10:
                          (1 point)

                          Correct

                      Which leak categories usually represent real ownership problems?
**Select all correct options.**

                        My answers:

                                    Definitely lost

                                    Possibly lost

                                    Indirectly lost

                        Question 11:
                          (1 point)

                          Correct

                      ```c
char *p = malloc(10);
strcpy(p, "0123456789");
```

Most accurate issue?

                        My answers:

                                    Off-by-one overflow

                        Question 12:
                          (1 point)

                          Correct

                      Which reduce lifetime bugs?
**Select all correct options.**

                        My answers:

                                    Clear ownership definition

                                    Destruction order consistency

                                    Only allocator frees memory

                        Question 13:
                          (1 point)

                          Incorrect

                      Valgrind shows:

```
Address 0x... is 0 bytes after a block of size 16 alloc'd
```

Meaning?

                        My answers:

                                    Writing exactly at end boundary

                          Correct answer:

                                    Writing one element past boundary

                        Question 14:
                          (1 point)

                          Correct

                      Which statements are true about stack overflow?
**Select all correct options.**

                        My answers:

                                    May corrupt local variables

                                    May silently alter pointer values

                                    May corrupt return address

                        Question 15:
                          (1 point)

                          Correct

                      AI claims:

“This leak allows arbitrary code execution.”

Best classification?

                        My answers:

                                    Overstated

                        Question 16:
                          (1 point)

                          Correct

                      Which are signs of rule-driven patching?
**Select all correct options.**

                        My answers:

                                    Enforcing ownership invariant

                                    Preserving functional behavior

                                    Validating input bounds

                        Question 17:
                          (1 point)

                          Correct

                      If a function stores a pointer internally but caller frees it immediately after, what is required for safety?

                        My answers:

                                    Clear transfer of ownership

                        Question 18:
                          (1 point)

                          Correct

                      Which make AI explanations unreliable?
**Select all correct options.**

                        My answers:

                                    Lack of provided evidence

                                    Unsupported exploit claims

                                    Overconfident language

                                    Generic advice

                        Question 19:
                          (1 point)

                          Correct

                      ```c
char buf[8];
memcpy(buf, input, 8);
```

Primary invariant required for safety?

                        My answers:

                                    input length <= 8

                        Question 20:
                          (1 point)

                          Incorrect

                      Which are valid ways to prevent double-free?
**Select all correct options.**

                        My answers:

                                    Set pointer to NULL after free

                                    Define single owner

                                    Avoid sharing raw pointers

                                    Track ownership explicitly

                          Correct answer:

                                    Define single owner

                                    Avoid sharing raw pointers

                                    Track ownership explicitly

                        Question 21:
                          (1 point)

                          Correct

                      If first invalid access in Valgrind causes later cascading errors, what is correct debugging approach?

                        My answers:

                                    Fix first reported invalid access

                        Question 22:
                          (1 point)

                          Incorrect

                      Which scenarios may produce undefined behavior?
**Select all correct options.**

                        My answers:

                                    Double-free

                                    Leak at program exit

                                    Use-after-free

                                    Stack overflow

                          Correct answer:

                                    Double-free

                                    Use-after-free

                                    Stack overflow

                        Question 23:
                          (1 point)

                          Correct

                      Why does absence of Valgrind errors not prove correctness?

                        My answers:

                                    Untested paths may still contain bugs

                        Question 24:
                          (1 point)

                          Correct

                      Which represent violated invariants?
**Select all correct options.**

                        My answers:

                                    Input length exceeds buffer capacity

                                    Pointer used after free

                                    Ownership not defined

                                    Allocation freed twice

                        Question 25:
                          (1 point)

                          Correct

                      The core principle underlying secure memory management in this lab is:

                        My answers:

                                    Replace assumptions with enforced invariants

         Get a sandbox

        ×
        Students who are done with "6. Final Integrative Evaluation"

    ×Recommended Sandboxes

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

              0. Vulnerable Code Familiarization (Baseline & Risk Identification)

                  7/7

              1. Memory Error Detection with Valgrind (Evidence & Classification)

                  8/8

              2. Unsafe Input & Buffer Overflow Analysis (Exploitability Reasoning + Safer Design Plan)

                  9/9

              3. Dangling Pointers & Memory Lifetime Analysis (Ownership, Scope, and Validity)

                  10/10

              4. Patching and Hardening (Fixes + Regression Proof)

                  10/10

              5. AI-Assisted Commentary (Validate Reasoning, Not Code)

                  10/10

              6. Final Integrative Evaluation

                  36/50

        ×Recommended User container