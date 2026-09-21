# PDA2 Final Exam v3 — Grading Rubric

**Total: 10 points (2 points per exercise)**

**Submission: only the module `name_lastname.py`**

---

## Exercise 1: Generate Satellite Sensor Data (2.0 points)

*Exercise says: set the seed, generate 4 arrays from specified distributions, return a DataFrame with correct column names including sequential `satellite_id`.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | Seed not set or set incorrectly — results are not reproducible across runs |
| **-0.5** | Wrong distribution type or wrong parameters for any column (e.g., uses uniform instead of normal for temperature, or wrong mean/std/range) |
| **-0.5** | Does not return a proper DataFrame with the correct column names |
| **-0.5** | `satellite_id` column missing or not sequential integers from 1 to n |

---

## Exercise 2: Normalize & Enrich (2.0 points)

*Exercise says: apply min-max and z-score formulas (given), add a categorical column with specified thresholds, all without Python loops.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | Min-max normalization formula incorrect or missing (result should range from 0 to 1) |
| **-0.5** | Z-score standardization formula incorrect or missing (result should have mean ≈ 0, std ≈ 1) |
| **-0.5** | Uses Python `for` loops or `.apply()` with a lambda instead of vectorized column operations (exercise explicitly requires no loops) |
| **-0.5** | `signal_quality` categorical column missing, or thresholds are wrong (should be: < -1 → "low", > 1 → "high", otherwise → "normal") |

---

## Exercise 3: Filtering & Aggregation (2.0 points)

*Exercise says: filter rows exceeding the 75th percentile, compute per-group averages, compute mean/std/min/max in a single aggregation operation.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | 75th percentile not computed from the data (hardcoded or missing) — instructions state values must be computed, not hardcoded |
| **-0.5** | Filtering uses a `for` loop or `iterrows()` instead of vectorized operations — instructions state to avoid loops over rows |
| **-0.5** | Per-group averages by `signal_quality` missing or incorrect |
| **-0.5** | Multi-function aggregation missing — does not compute mean, std, min, max together in a single operation (exercise explicitly says "not four separate ones") |

---

## Exercise 4: Weighted Scoring & Ranking (2.0 points)

*Exercise says: extract columns as a 2D numeric array, compute weighted score in a single vectorized operation (not a loop), add rank column, sort by rank.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | Does not extract columns as a 2D numeric array (matrix) — exercise explicitly requires this |
| **-0.5** | Weighted score computed with a Python loop instead of a single vectorized operation — exercise explicitly says "not with a loop" |
| **-0.5** | `rank` column missing or incorrect — exercise specifies 1 = highest score |
| **-0.5** | DataFrame not sorted by rank, or `weighted_score` / `rank` columns missing |

---

## Exercise 5: Multi-Mission Comparison (2.0 points)

*Exercise says: reuse `generate_sensor_data`, add `mission_id`, combine vertically, compute per-mission averages, identify best mission. Return a dictionary with 3 specified keys.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | Does not reuse `generate_sensor_data` from Exercise 1 — exercise explicitly says "by calling your `generate_sensor_data` function" |
| **-0.5** | Datasets not combined into a single DataFrame vertically, or `mission_id` column missing |
| **-0.5** | Per-mission average comparison missing or incorrect |
| **-0.5** | Best mission not identified, or dictionary missing required keys (`combined_df`, `mission_comparison`, `best_mission`) |

---

## `__main__` Guard & File Naming (deducted from total)

*Instructions say: module must include an `if __name__ == "__main__":` guard that demos all 5 functions; file must be named `name_lastname.py`.*

| Deduction | Criteria |
|-----------|----------|
| **-0.5** | `if __name__ == "__main__":` guard missing or doesn't demo all 5 functions when the script is run |
| **-0.5** | Module not named with the `name_lastname.py` pattern |

---

## Grading Summary Table

| Exercise | Topic | Key "Must-Have" for Full Credit |
|----------|-------|-------------------------------|
| Ex 1 | Data Generation | Correct distributions + DataFrame construction |
| Ex 2 | Normalization | Vectorized min-max and z-score formulas + categorical column |
| Ex 3 | Filtering & Aggregation | Computed percentile filtering + groupby + single multi-function aggregation |
| Ex 4 | Weighted Scoring | 2D array extraction + vectorized weighted score + ranking |
| Ex 5 | Multi-Mission | Function reuse + vertical concat + groupby comparison |
| Guard | `__main__` + naming | Guard demos all functions; module named `name_lastname.py` |

---

## Academic Integrity Note

- **Automatic 0 on exam**: Copy-pasted code from AI assistants (detected by style analysis, identical non-trivial patterns across students, or presence of AI-typical patterns like overly verbose docstrings, excessive error handling not taught in class, or code patterns that don't match the student's demonstrated level)
- **Automatic 0 on exam**: Sharing code with other students during the exam
