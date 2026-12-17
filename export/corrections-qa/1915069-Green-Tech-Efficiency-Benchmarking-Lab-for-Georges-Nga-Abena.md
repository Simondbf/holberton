Manual correction of Green Tech Efficiency & Benchmarking Lab for Georges Nga Abena
https://intranet.hbtn.io/corrections/1915069/correct

QA review sheet - "Green Tech Efficiency & Benchmarking Lab"

      You are QA reviewing: Georges Nga Abena
      for the project Green Tech Efficiency & Benchmarking Lab
      .

        Georges Nga Abena
          - georgespro777

           Last commit:

                20 days ago

           Message: "Add lists.h"
           Project repository: low_level_programming
             Tasks directory: benchmarking

    Mandatory tasks

      3. Written Report

        ### Objective

Explain your measurements and conclusions using evidence and clear reasoning.

### Instructions

Create a Markdown document named:

```
green_efficiency_analysis.md
```

Length constraints:

* Minimum: 400 words
* Maximum: 700 words

The file must include the following titled sections:

* **Measurement Methodology**
* **Observed Performance Differences**
* **Relation Between Runtime and Energy Consumption**
* **Limitations of the Experiment**
* **Practical Engineering Takeaway**

All claims must be grounded in your recorded outputs from the provided programs. Speculative statements without measurement support are not acceptable.

### Expected Outcome

* One Markdown file meeting length requirements.
* Explicit references to measured execution times.
* At least one clear limitation stated.

  Files in Github:

      green_efficiency_analysis.md:
      Georges Nga Abena

        Baseline Program Executed and Measured

Description
The student executed the baseline benchmarking program multiple times and recorded real execution outputs.
Evidence includes concrete timing values obtained from actual runs, not estimated or fabricated numbers.

Examples:

Acceptable: three execution outputs with similar but non-identical timings.
Not acceptable: a single run or no concrete values shown.

        Score (2 points):
          0

        Algorithmic Comparison Executed and Recorded

Description
The student executed the comparison program and reported execution times for both provided implementations.
Both implementations must be shown to produce the same result, and both timings must be present.

Examples:

Acceptable: table or text showing both execution times and averages.
Not acceptable: reporting only one implementation or omitting results.

        Score (2 points):
          0

        Instrumentation Output Format Compliance

Description
The instrumented program produces exactly four timing outputs, in the correct order and format, with no extra output.

Required labels:

TOTAL seconds
BUILD_DATA seconds
PROCESS seconds
REDUCE seconds

Examples:

Acceptable: exact labels and numeric values.
Not acceptable: missing lines, reordered output, or additional prints.

        Score (2 points):
          0

        Internal Consistency of Timing Measurements

Description
The reported timing values are internally consistent:

All values are non-negative.
TOTAL time is greater than or equal to each sub-measurement.
Values are plausible given the program behavior.

Examples:

Acceptable: TOTAL ≥ BUILD_DATA, PROCESS, REDUCE.
Not acceptable: negative values or TOTAL smaller than a sub-measurement.

        Score (2 points):
          0

        Understanding of Algorithmic Performance Differences

Description
The student correctly explains why one implementation is slower than the other, based on code structure and repeated work.

Examples:

Acceptable: mentions nested loops or repeated operations.
Not acceptable: attributes differences to compiler quality, hardware myths, or vague statements.

        Score (3 points):
          0

        Correct Use of Runtime as Energy Proxy

Description
The student correctly explains that execution time is used as an indirect indicator of energy consumption, not a direct measurement.

Examples:

Acceptable: “longer runtime implies longer CPU activity.”
Not acceptable: claiming measurement of watts, power draw, or real energy usage.

        Score (3 points):
          0

        Quality of Measurement Methodology Explanation

Description
The student explains how measurements were taken, including number of runs, averaging, and general procedure.

Examples:

Acceptable: mentions repeated runs and averaging.
Not acceptable: vague statements with no methodological detail.

        Score (3 points):
          0

        Awareness of Experimental Limitations

Description
The student explicitly acknowledges at least one valid limitation of the experiment.

Examples:

Acceptable: OS scheduling noise, timing resolution, environment dependence.
Not acceptable: no limitations mentioned.

        Score (2 points):
          0

        Report Structure and Evidence Usage

Description
The written report follows the required structure, stays within length limits, and explicitly references the student’s own measurements.

Examples:

Acceptable: all required sections present with numeric references.
Not acceptable: missing sections or purely opinion-based content.

        Score (4 points):
          0

    Additional comment