# PDA1 Mars Midterm Exam - Grading Rubric

**Exam files:**

- `mid_term_mars.ipynb`
- `mid_term_mars_solved.ipynb`

**Total: 13 points, 1 point per exercise**

If the course gradebook requires a 10-point score, scale the final result as:

```python
score_out_of_10 = raw_score / 13 * 10
```

---

## Prompt Hint Audit

The questions were checked one by one against the solved notebook. Overall, the prompts do not give away the implementation. They provide expected outputs and required data shapes, which are useful for verification, but they generally do not reveal the exact code needed.

| Exercise | Hint level | Instructor note |
|----------|------------|-----------------|
| 1 | Appropriate | Asks for extraction from `population`; expected output verifies order but does not state `.keys()` directly. |
| 2 | Intentional constraint | "Using a `for` loop" is a skill requirement, not an accidental hint. |
| 3 | Appropriate | Gives test cases and expected numeric results, but students still need to build the distance formula. |
| 4 | Appropriate | Points students to `landmarks` and prior distance logic, but does not give the indexing implementation. |
| 5 | Appropriate | Lists city and well names plus expected dictionary. It does not tell students how to loop or average. |
| 6 | Appropriate, with rule | The prompt explicitly prevents copying the expected result from Exercise 5. This is good for grading integrity. |
| 7 | Appropriate | Simple dictionary maximum problem. Expected result is verification only. |
| 8 | Intentional constraint | Requiring `distance_between_landmarks` checks function reuse, not just the final numbers. |
| 9 | Appropriate | The phrase "extracted from the original `landmarks` dictionary" guides data source, but not exact string logic. |
| 10 | Appropriate | Requires threshold comparison using previously computed distances. Expected city lists are verification. |
| 11 | Appropriate | Requires combining risk status with population. Expected total does not reveal the loop/filter logic. |
| 12 | Appropriate | Gives target output shape. Students still need to classify cities from computed distances. |
| 13 | Slightly more guided | The expected results reveal the final conclusion, but the question remains open-ended because students must compute and compare both strategies in code. Grade the reasoning and computation, not only the final plan. |

**Manual construction rule:** If the current exercise asks students to create or derive an object from existing data, manually writing the final object or expected answer earns **0 points for that exercise**. Award credit only when the submitted code computes the current result from the provided objects, from objects created in previous exercises, or from a previous expected solution object under the 25% dependency cap described below.

---

## Exercise 1: Extract City Names (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Correctly extracts the four city names from `population` and stores them in a list. |
| **0.8** | Correct city names, but result is a view or other iterable instead of a list. |
| **0.6** | Extracts the city names from `population` but with minor structural issues, such as converting through an unnecessary intermediate object. |
| **0.4** | Extracts only some city names, or includes non-city data. |
| **0.2** | Shows an attempt to access dictionary keys but does not produce the requested result. |
| **0.0** | No meaningful attempt, or manually writes the city list instead of extracting it from `population`. |

---

## Exercise 2: Total Population with a Loop (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses a `for` loop over `population` and correctly computes `10000`. |
| **0.8** | Correct total, but minor variable naming or structure issue. |
| **0.6** | Correct total using `sum(population.values())`, but does not satisfy the required `for` loop constraint. |
| **0.4** | Uses a loop but misses one city or accumulates incorrectly. |
| **0.2** | Attempts accumulation but result is mostly incorrect. |
| **0.0** | No meaningful attempt, or manually writes `10000` without computing it from `population`. |

---

## Exercise 3: Distance Function (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Defines a reusable function that correctly computes Euclidean distance between two 2D points and passes both checks. |
| **0.6** | Calculates distances correctly from the example point coordinates, but does not define a reusable function. |
| **0.4** | Function exists but formula has a minor mathematical issue, such as missing the square root. |
| **0.2** | Attempts point indexing or arithmetic but does not compute distance correctly. |
| **0.0** | No meaningful attempt, or manually returns the expected distances without computing them from the input points. |

---

## Exercise 4: Distance Between Landmarks (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Defines a reusable landmark-distance function that uses coordinates from `landmarks` and the Exercise 3 distance function. |
| **0.8** | Correct result and uses `landmarks`, but does not clearly reuse the Exercise 3 function. |
| **0.6** | Correctly calculates the two checks from the landmark coordinates, but the function is not general. |
| **0.4** | Function exists but only works for one fixed pair or has indexing mistakes. |
| **0.2** | Attempts to access landmark coordinates but does not compute valid distances. |
| **0.0** | No meaningful attempt, or manually returns the expected distances without using the landmark coordinates. |

---

## Exercise 5: Average Distance to Wells (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Builds a dictionary for all four cities with correct average distance to the three wells, computed from landmark coordinates. |
| **0.8** | Correct approach with a minor naming or structure issue. Do not deduct for rounding differences if the values are mathematically correct. |
| **0.6** | Computes correct distances but averages incorrectly, or handles only some cities/wells. |
| **0.4** | Uses nested loops or repeated calculations but result is incomplete or substantially wrong. |
| **0.0** | No meaningful attempt, or manually writes the expected dictionary without computing it from `landmarks`. |

---

## Exercise 6: Best and Worst Water Access (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses the computed Exercise 5 dictionary to identify both best-access cities and the worst-access city. |
| **0.8** | Correct best and worst cities, but output structure is unclear or one tie is handled awkwardly. |
| **0.6** | Correctly finds either the best-access cities or the worst-access city, but not both. |
| **0.4** | Uses min/max logic but applies it to the wrong object or misses the tie between `Marsdrid` and `Ironforge`. |
| **0.25 max** | Exercise 5 did not create a usable dictionary, so the student uses the expected Exercise 5 dictionary as the input for this exercise. |
| **0.0** | No meaningful attempt, or manually writes the final best/worst city answer without applying min/max logic. |

---

## Exercise 7: Largest Population (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Correctly identifies `Churroland` from the `population` dictionary. |
| **0.8** | Correct result with a minor variable naming or structure issue. |
| **0.6** | Uses max-like logic but returns the population value instead of the city name, or vice versa. |
| **0.4** | Iterates through `population` but has a logic issue that prevents identifying the correct city. |
| **0.2** | Attempts dictionary iteration but does not identify the correct city. |
| **0.0** | No meaningful attempt, or manually writes `Churroland` without computing it from `population`. |

---

## Exercise 8: Distance to Volcano (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Creates a dictionary for all four cities and correctly computes distance to `Volcano` using `distance_between_landmarks`. |
| **0.8** | Correct distances but minor naming or structure issue. Do not deduct for rounding differences if the values are mathematically correct. |
| **0.6** | Correct distances but does not use the required Exercise 4 function. |
| **0.4** | Computes distances for only some cities, or includes non-city landmarks. |
| **0.25 max** | Exercise 4 did not create a usable landmark-distance function, so the student uses the expected Exercise 4 function only to continue. |
| **0.0** | No meaningful attempt, or manually writes the expected dictionary without computing it from `landmarks`. |

---

## Exercise 9: Extract Wells (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Extracts well names from `landmarks` and returns both the list of wells and `number_of_wells`. |
| **0.8** | Correct wells and count, but output structure differs slightly from the requested dictionary. |
| **0.6** | Correct wells but missing the count, or correct count but missing the list. |
| **0.4** | Uses string matching or dictionary iteration but includes wrong landmarks or misses wells. |
| **0.0** | No meaningful attempt, or manually writes the well list/count without extracting from `landmarks`. |

---

## Exercise 10: Cities at Risk for Two Radii (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Correctly identifies at-risk cities for both 75 km and 110 km using volcano distances. |
| **0.8** | Correct city groups with minor output structure or ordering issue. |
| **0.6** | Correctly solves one radius but not the other. |
| **0.4** | Uses threshold logic but applies the wrong comparison or wrong distance object. |
| **0.25 max** | Exercise 8 did not create a usable volcano-distance dictionary, so the student uses the expected Exercise 8 dictionary as the input for this exercise. |
| **0.0** | No meaningful attempt, or manually writes the expected city lists without computing them from volcano distances. |

---

## Exercise 11: Population to Evacuate at 90 km (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Correctly identifies cities within 90 km and sums their populations to get `5000`. |
| **0.8** | Correct logic and cities, but minor variable naming or structure issue. |
| **0.6** | Correctly identifies at-risk cities but sums populations incorrectly, or sums correctly for a slightly wrong city set. |
| **0.4** | Uses threshold comparison but does not combine it correctly with `population`. |
| **0.25 max** | Exercise 8 did not create a usable volcano-distance dictionary, so the student uses the expected Exercise 8 dictionary as the input for this exercise. |
| **0.0** | No meaningful attempt, or manually writes `5000` without computing it from volcano distances and `population`. |

---

## Exercise 12: Keep and Evacuate Groups (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Correctly creates a dictionary with `keep` and `evacuate` lists for the 90 km radius. |
| **0.8** | Correct classification but minor output structure, ordering, or naming issue. |
| **0.6** | Correctly identifies one group but not both. |
| **0.4** | Applies threshold logic but uses wrong radius or wrong distance object. |
| **0.25 max** | Exercise 8 did not create a usable volcano-distance dictionary, so the student uses the expected Exercise 8 dictionary as the input for this exercise. |
| **0.0** | No meaningful attempt, or manually writes the expected dictionary without computing it from volcano distances. |

---

## Exercise 13: Evacuation Plan (1 point)

This is an open-ended exercise. Award full credit for any solid, code-backed evacuation result that uses the provided difficulty idea and makes a defensible decision, even if the structure or final explanation differs from the solved notebook.

| Score | Criteria |
|-------|----------|
| **1.0** | Produces a solid, code-backed evacuation result using the difficulty idea and relevant cities. Full credit is allowed for either the solved split plan or another clearly justified computed result. |
| **0.8** | Good computed result and reasonable conclusion, but one intermediate dictionary/value or part of the explanation is incomplete. |
| **0.6** | Correctly computes one strategy and makes a reasonable comparison, but the other strategy is incomplete or partially wrong. |
| **0.4** | Uses the difficulty formula and relevant cities, but comparison logic or closest-city selection is incorrect. |
| **0.25 max** | A required previous object, such as the Exercise 12 `keep`/`evacuate` classification, was not created, so the student uses the expected object only to continue. |
| **0.0** | No meaningful attempt, or gives the correct final plan without code-backed computation. |

---

## Global Grading Guidelines

- Award credit for equivalent correct approaches, not only for matching the solved notebook exactly.
- Treat printing a result and evaluating a variable/expression as equivalent. For example, `print(total_population)` and leaving `total_population` as the final line of a cell both count as showing the result.
- Small floating-point differences are acceptable when the method is correct.
- Dictionary/list order should not matter unless the answer becomes ambiguous.
- Run notebooks exercise by exercise. If one exercise raises an error, record the error and grade that exercise from the visible code/result, but do not let that error stop the rest of the notebook from being evaluated.
- After grading an exercise that failed to create a required downstream object or function, the grader may inject the official solution object/function only to allow later cells to run. This injected fallback is a grading tool, not credit for the failed exercise.
- If an earlier exercise is wrong but the student did create an object, and a later exercise uses that student's object consistently and logically, award normal method credit for the later exercise.
- If an earlier exercise asks the student to create an object/function and they do not create it, and a later exercise can run only because the grader injected the official solution object/function, the dependent exercise is capped at **25% of its total grade**.
- If a dependent exercise is capped because it used an injected fallback but then successfully creates a new object of its own, later exercises that use that newly created student object can receive normal method credit.
- If the student did create the required object/function under a clearly equivalent name, and a later exercise fails only because of a small naming typo or singular/plural mismatch, grade the later exercise for its visible logic. This is **not** an official fallback and should **not** trigger the 25% dependency cap.
- When the intended object/function is clear, the grader may create a temporary alias to the student's own object/function so subsequent cells can run. This alias preserves the student's work; it is different from injecting the official solution.
- If code does not run because of a small typo, award partial credit for the visible logic.
- If code depends on variables that were never defined and the intended logic is unclear, cap that exercise at 0.4.
- If the student manually creates an object that the exercise asks them to derive from existing data, award 0 for that exercise even if the object matches the expected result.
- If a solution uses AI-style overengineering or advanced tools not covered in PDA1, grade the result normally unless there is an academic integrity concern, then follow the course policy.

**Dependency examples:**

- If Exercise 5 creates `dict_distance_to_wells` incorrectly, but Exercise 6 uses that incorrect dictionary logically to find min/max access, grade Exercise 6 for method.
- If Exercise 5 does not create `dict_distance_to_wells`, and the student copies the expected Exercise 5 dictionary only so they can solve Exercise 6, Exercise 6 is capped at **0.25 points**.
- If Exercise 4 has a syntax error and does not create `distance_between_landmarks`, inject the official `distance_between_landmarks` function before running Exercise 5 and Exercise 8. Grade those later exercises from the student's logic, but cap them at **0.25 points** when their successful execution depends on the injected function.
- If Exercise 8 correctly creates the volcano-distance dictionary as `distance_to_volcanoes`, but Exercise 10 refers to `distance_to_volcano`, treat this as a naming typo. Grade Exercise 10's threshold logic for method credit, and create a temporary alias so Exercises 11-13 can be evaluated from the student's own object.
- If Exercise 8 does not create `dict_distance_to_volcano`, and the student copies the expected volcano-distance dictionary to solve Exercises 10, 11, 12, or 13, each dependent exercise that uses that copied object is capped at **0.25 points**.

---

## Grading Summary

| Exercise | Topic | Full-credit requirement |
|----------|-------|-------------------------|
| 1 | Dictionaries | Extract city names from `population` into a list |
| 2 | Loops | Sum population with a `for` loop |
| 3 | Functions | Reusable Euclidean distance function |
| 4 | Functions and dictionaries | Landmark distance function using `landmarks` |
| 5 | Nested loops | Average city-to-well distances |
| 6 | Min/max | Best and worst water access from computed averages |
| 7 | Dictionary maximum | City with largest population |
| 8 | Function reuse | City-to-volcano distance dictionary |
| 9 | String/dictionary filtering | Extract wells and count them |
| 10 | Conditionals | Cities at risk for 75 km and 110 km |
| 11 | Filtering and aggregation | Population to evacuate for 90 km |
| 12 | Classification | Keep/evacuate dictionary for 90 km |
| 13 | Open-ended modeling | Compare evacuation strategies using difficulty formula |
