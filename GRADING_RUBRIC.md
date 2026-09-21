# PDA General Grading Rubric

This is the default grading policy for PDA assignments, notebooks, exams, and projects in this repository.

Use an assignment-specific rubric when one exists. If a specific rubric does not address a situation, apply this general rubric.

---

## Core Principles

- Grade the student's submitted work, not only whether it matches the solved notebook exactly.
- Award credit for equivalent correct approaches that satisfy the prompt.
- Prefer computed results over final answers. A correct-looking answer is not enough if the exercise asked students to derive it from data or previous objects.
- Give partial credit for visible correct reasoning, even when a small syntax or naming error prevents the cell from running.
- Do not give credit for manually hardcoded objects or answers when the exercise asks students to compute, extract, transform, or derive them.
- Treat `print(result)` and leaving `result` or an expression as the final line of a notebook cell as equivalent ways of displaying a result.
- Do not penalize harmless differences in dictionary order, list order, quote style, whitespace, or variable names, unless the prompt explicitly requires a specific order/name or the answer becomes ambiguous.
- Accept small floating-point differences and rounding differences when the method is mathematically correct.

---

## Standard Per-Exercise Scale

For exercises worth 1 point, use this scale unless the assignment-specific rubric defines another one.

| Score | General meaning |
|-------|-----------------|
| **1.0** | Fully correct, computed from the required inputs, and satisfies the main method/structure required by the prompt. |
| **0.8** | Correct result and mostly correct method, with a minor structure, naming, display, or formatting issue. |
| **0.6** | Substantially correct approach, but missing an important requirement, such as a required function, required loop, required pandas method, or one part of a multi-part result. |
| **0.4** | Meaningful partial attempt with recognizable logic, but incomplete, substantially wrong, or only works for part of the data. |
| **0.2** | Minimal attempt showing some relevant access, syntax, arithmetic, or control-flow idea, but no valid result. |
| **0.0** | No meaningful attempt, unrelated code, manually hardcoded final answer/object, or code that does not address the exercise. |

For exercises with different point values, scale these proportions to the exercise total.

---

## Running Student Work

When grading notebooks or scripts, execution matters.

- Run the submitted work whenever feasible.
- Record runtime errors and use them as grading evidence.
- Grade each exercise from both the visible code and the executed result.
- If a cell raises an error, grade that exercise from the visible logic and any outputs produced before the error.
- A small typo or syntax error should not automatically erase all method credit for that exercise.
- A large error that makes the intended logic unclear should normally cap the exercise at 0.4.
- Undefined variables, missing functions, or wrong function signatures should be penalized based on how much of the intended logic is still visible.

---

## Continuing After Errors

In notebooks with dependent exercises, one failed cell should not automatically block grading of all later exercises.

Recommended grading procedure:

1. Run the notebook exercise by exercise.
2. Grade the current exercise using the student's code and execution result.
3. If the exercise failed to create an object or function required by later exercises, inject the official solution object/function after grading that exercise.
4. Continue running later exercises.
5. Apply the dependency cap rules below when a later exercise succeeds only because of an injected fallback.

Injected official objects/functions are grading aids only. They do not give credit for the failed exercise.

---

## Dependency Rules

Many PDA exercises intentionally build on previous objects. Use these rules to keep grading fair.

- If an earlier exercise is wrong but the student did create an object, and a later exercise uses that student's object consistently and logically, award normal method credit for the later exercise.
- If an earlier exercise asks students to create an object/function and they do not create it, they may use a provided/expected solution object in a dependent exercise, but that dependent exercise is capped at 25% of its total value.
- If the grader injects an official fallback object/function after a failed exercise, any later exercise that can run only because of that injected fallback is capped at 25% of its total value.
- If a capped dependent exercise uses the injected fallback only as an input and then successfully creates a new student object, later exercises that use that newly created student object can receive normal method credit.
- If the later exercise is independent of the failed earlier object/function, do not apply the dependency cap.

Dependency examples:

- If Exercise n asks for a dictionary and the student creates an incorrect dictionary, Exercise n+1 can receive normal method credit if it logically uses that dictionary.
- If Exercise n asks for a dictionary and the student does not create it, then Exercise n+1 is capped at 0.25 if it uses the expected dictionary to continue.
- If Exercise n asks for a function and the function is missing due to a syntax error, the grader may inject the official function after grading Exercise n. Any later exercise that relies on that injected function is capped at 0.25.

---

## Hardcoding and Manual Construction

Hardcoding is the most important general deduction.

Award 0 for the current exercise when:

- The exercise asks students to extract values from a provided object, but the student manually writes the final list, dictionary, scalar, or answer.
- The exercise asks students to compute from data, but the student types the expected result directly.
- The exercise asks students to call an API, read a file, transform a DataFrame, or use a previous object, but the submitted code bypasses that process with copied final data.

Do not count these as hardcoding:

- Defining the initial data that the prompt explicitly provides.
- Writing constants that are part of the problem statement, such as a threshold, radius, target year, or column name.
- Writing short labels for output, dictionary keys requested by the prompt, or display text.
- Using expected values only as checks, as long as the answer is also computed from the required data.

---

## Output and Formatting

- Correct values can be displayed with `print()`, final-cell expression evaluation, a DataFrame/Series display, or a clearly named variable.
- Do not deduct for list or dictionary order unless the exercise specifically asks for sorted output or the order changes the meaning.
- Do not deduct for rounding differences if the exact unrounded value or a mathematically equivalent rounded value is produced.
- Minor output-format mismatches should usually cost at most 0.1 to 0.2 unless the format is a core part of the task.
- If the code computes the correct result but never displays or stores it clearly, give partial credit rather than full credit.

---

## Method Requirements

Some prompts require a specific method or construct, such as:

- Use a `for` loop.
- Define a function with a specific name/signature.
- Use a previous function.
- Use pandas vectorized methods.
- Use regex.
- Use an API request instead of local data.
- Build a class or method.

When a method is explicitly required:

- Full credit requires satisfying the method requirement.
- A correct result using another method can still receive substantial partial credit, usually 0.6 to 0.8 depending on the importance of the requirement.
- A correct result that bypasses the intended skill entirely should not receive full credit.
- If the required method is central to the exercise, cap non-compliant solutions at 0.6 unless the assignment-specific rubric says otherwise.

---

## Open-Ended Questions

Open-ended questions should be graded for defensible, code-backed reasoning rather than exact match to the solved notebook.

Award full credit when:

- The student uses the required data and concepts.
- The result is computed in code.
- The conclusion is reasonable and supported by the computation.

Award partial credit when:

- Only one strategy or scenario is computed.
- The comparison is incomplete.
- The final conclusion is plausible but not fully supported by code.
- Runtime errors affect display or final comparison but the core computation is visible.

Award 0 when:

- The final answer is stated without code-backed computation.
- The code does not address the modeling question.
- The answer is entirely copied from the expected result.

---

## Projects and Larger Assignments

For larger projects, grade each criterion independently and then apply the same general rules.

Common criteria include:

- Correctness of the main functionality.
- Use of required libraries, APIs, files, models, or data structures.
- Data processing quality.
- Interface/dashboard/report quality.
- Code organization and readability.
- Reproducibility and deployment, when relevant.
- Documentation and README quality.

Runtime behavior matters for projects:

- A project that does not launch or crashes immediately cannot receive full credit, even if some code looks correct.
- If the main workflow runs but one feature is broken, grade the working parts normally and penalize the broken feature.
- Missing dependencies, missing files, or incorrect paths should be penalized according to how much they block evaluation.

---

## Academic Integrity

Follow the course policy for academic integrity. In general:

- Code sharing, copied submissions, or use of prohibited AI tools can result in an automatic 0 for the assignment or exam.
- Identical non-trivial code patterns across students should be investigated.
- Very advanced or overengineered code should not be penalized automatically, but it can be noted if it raises an integrity concern or does not match the assignment constraints.
- If academic integrity is unclear, grade the technical work separately and flag the concern for instructor review.

---

## Grading Comments

When producing student feedback, prefer concise, specific summaries.

A good summary includes:

- Total grade.
- Exercises or criteria with lost points.
- The main reason for each deduction.
- Runtime errors when they materially affected the grade.
- Dependency caps or hardcoding penalties when applied.

Example format:

```text
Student Name: 72.0/100. Ex3: function has a formula error; Ex5: average dictionary is partial; Ex8: capped because it depends on injected previous function; Ex11-12: no meaningful answer.
```

For perfect or near-perfect work:

```text
Student Name: 100.0/100. No issues.
```
