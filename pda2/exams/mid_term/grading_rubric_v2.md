# PDA2 Midterm Exam v2 - Grading Rubric

**Total: 10 points (1 point per question)**

---

## Question 1: DateTime Parsing & Extraction (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses `pd.to_datetime()` with `format="mixed"` (or individual format strings) AND uses `.dt` accessor for all three extractions (`.dt.year`, `.dt.month`, `.dt.day_name()`) |
| **0.9** | Everything correct but uses a manual loop with `pd.to_datetime()` per element instead of vectorized (e.g., `[pd.to_datetime(d) for d in dates]`), then uses `.dt` for extraction |
| **0.8** | Uses `pd.to_datetime()` correctly AND uses `.dt` for at least two of the three extractions; minor issue on the third (e.g., uses `.dt.weekday` returning int instead of `.dt.day_name()` returning string) |
| **0.7** | Uses `pd.to_datetime()` and `.dt` for all extractions, but creates the DataFrame incorrectly (e.g., missing a column, wrong column names), or output is not displayed |
| **0.6** | Parses dates correctly but does NOT use `.dt` accessor — uses `apply()` with `lambda x: x.year` or a for-loop to extract components. Result is correct |
| **0.5** | Parses dates correctly with `pd.to_datetime()`, uses `.dt` for 1 of 3 extractions, and `apply()` or loops for the remaining two |
| **0.4** | Parses some dates but not all (e.g., fails on mixed formats, only handles one format), or only extracts 1 of the 3 required columns |
| **0.3** | Uses `datetime.strptime()` in a loop with correct format strings for each date, extracts components with `.year`, `.month`, `.strftime("%A")` — correct result but fully non-pandas approach |
| **0.2** | Attempts datetime parsing but result is incorrect (wrong dates, errors), or hardcodes the year/month values instead of extracting |
| **0.1** | Writes some code related to datetime (e.g., imports datetime, creates a DataFrame) but doesn't produce any extraction |
| **0.0** | No meaningful attempt or completely wrong approach |

**Key requirement:** `.dt` accessor usage is mandatory for full credit.

---

## Question 2: String Operations (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses `.str.strip()`, `.str.title()` (or `.str.lower().str.capitalize()`), and `.str.startswith("P")` — all chained on the Series. Filtering with boolean mask produces correct result |
| **0.9** | All `.str` methods correct, but uses `.str.contains("^P", regex=True)` instead of `.str.startswith("P")` — functionally equivalent, minor style difference |
| **0.8** | Uses `.str` methods for cleaning AND filtering, but case handling is wrong (e.g., uses `.str.upper()` or `.str.lower()` instead of `.str.title()`, so names are not in title case) |
| **0.7** | Uses `.str` methods for all operations correctly, but filtering logic is slightly off (e.g., filters before cleaning so results are wrong, or forgets to strip before checking startswith) |
| **0.6** | Uses `.str` for some operations but falls back to `apply(lambda)` for others (e.g., `.str.strip()` but `apply(lambda x: x.title())` for casing) |
| **0.5** | Uses `.str` for cleaning (strip + case) correctly, but does not filter/create the boolean column at all, or filters manually outside pandas |
| **0.4** | Uses `apply()` or for-loops for all string operations instead of `.str` accessor; result is correct but approach is fully non-vectorized |
| **0.3** | Cleans names correctly (any method) and creates a DataFrame, but no filtering attempted. Or filters correctly but names are not cleaned |
| **0.2** | Partial attempt — only does one of the three operations (strip OR case change OR filter), ignoring the rest |
| **0.1** | Creates a DataFrame from the Series but no string operations applied |
| **0.0** | No meaningful attempt |

**Key requirement:** `.str` accessor usage is mandatory for full credit.

---

## Question 3: Basic API Request (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses `requests.get()` with correct URL, calls `.json()`, navigates nested structure correctly (list comprehension or loop over `data["abilities"]` accessing `a["ability"]["name"]`), prints correct output matching expected format |
| **0.9** | Everything correct but output format is slightly different (e.g., prints as a numbered list instead of the expected single-line format, or uses `print(abilities)` without the count) |
| **0.8** | Correct API call and JSON parsing, navigates nested structure, but minor output issue (e.g., prints ability count wrong, or includes hidden abilities separately) |
| **0.7** | Correct API call and `.json()`, correctly identifies `data["abilities"]` but extracts with a verbose for-loop and `append()` instead of a comprehension — correct result, less elegant |
| **0.6** | Correct API call and `.json()`, but struggles with nested JSON navigation (e.g., prints `data["abilities"]` raw without extracting names, or accesses `a["name"]` instead of `a["ability"]["name"]`) |
| **0.5** | Correct API call and `.json()`, explores the data (e.g., prints keys, inspects structure) but doesn't arrive at the correct extraction of ability names |
| **0.4** | Makes API call but does not call `.json()` (e.g., tries to index `response` directly), or uses wrong endpoint/URL structure (e.g., `/pokemon-species/` instead of `/pokemon/`) |
| **0.3** | Uses `requests.get()` with correct URL and calls `.json()`, but only prints the full JSON or a top-level key (e.g., `data["name"]`) without navigating to abilities |
| **0.2** | Attempts `requests.get()` but with malformed URL, or doesn't parse the response at all (e.g., prints `response.text` raw) |
| **0.1** | Imports requests and writes a URL string but does not make the API call |
| **0.0** | No attempt or does not use `requests` library |

**Key requirements:** Must use `requests.get()`, `.json()`, and navigate nested JSON.

---

## Question 4: Regex Pattern Matching (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses `.str.extract()` with a correct regex pattern (e.g., `r"(\d+)/$"` or `r"/(\d+)/?"`) AND converts to integer. Correct IDs extracted |
| **0.9** | Uses `.str.extract()` with correct regex and correct IDs, but forgets to convert to integer (column remains as string/object dtype) |
| **0.8** | Uses `.str.extract()` with a working regex but pattern is overly broad or fragile (e.g., `r"(\d+)"` without anchoring — works here but would match wrong digits on different URLs). Conversion to int present |
| **0.7** | Uses `.str.extract()` with regex but the pattern has a minor issue requiring a small fix (e.g., escaping issue, wrong group placement), or extracts correctly but doesn't create the `pokemon_id` column name |
| **0.6** | Extracts IDs correctly but uses `.str.split("/")` or `.str.rstrip("/").str.split("/").str[-1]` instead of regex — correct result, uses `.str` but no regex |
| **0.5** | Uses `.str.extract()` with regex and extracts some IDs correctly, but pattern fails on some rows (e.g., gets `None` for some URLs due to pattern mismatch) |
| **0.4** | Uses regex via `re.findall()` or `re.search()` inside an `apply(lambda)` — works but not vectorized pandas approach |
| **0.3** | Uses `apply()` with string slicing or splitting (no `.str`, no regex) to extract IDs — correct result, fully manual approach |
| **0.2** | Attempts extraction but incorrect results, or only extracts some IDs, or extracts wrong numbers from the URLs |
| **0.1** | Creates the DataFrame from the Series but no extraction attempted |
| **0.0** | No meaningful attempt |

**Key requirement:** `.str.extract()` with regex for full credit. Using `.str` with non-regex methods (split, replace) caps at 0.6.

---

## Question 5: Basic Pokemon Class (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Defines `class Pokemon` with `__init__(self, pokemon_id)`, makes API call inside `__init__`, stores all 4 attributes (`name`, `height`, `weight`, `types` as list of type name strings). Creates instance and prints correctly |
| **0.9** | Class is fully correct, all 4 attributes stored, but `types` is extracted slightly differently (e.g., stores `["electric"]` correctly but uses a for-loop + append instead of list comprehension) |
| **0.8** | Class is correct but one attribute is slightly wrong (e.g., `types` stores full dict objects `[{"type": {"name": "electric"}}]` instead of just `["electric"]`, or stores as a single string `"electric"` instead of a list) |
| **0.7** | Class structure correct, API call works, 3 of 4 attributes stored correctly, one is missing entirely |
| **0.6** | Class structure is correct (`__init__`, `self.`), makes API call, but stores only 2 of the 4 required attributes, or doesn't correctly extract `types` from the nested JSON |
| **0.5** | Class structure correct, makes API call, but stores the entire JSON response as a single attribute (e.g., `self.data = data`) instead of individual attributes. Can access values through `self.data["name"]` but doesn't meet the requirement |
| **0.4** | Defines a class but does not make the API call inside `__init__` (e.g., takes `name`, `height`, `weight`, `types` as parameters), or missing `self` on some attributes (uses local variables instead) |
| **0.3** | Defines a class with `__init__` and `self`, but the API call is outside the class or the data is passed in manually. Shows understanding of class structure but not the API integration requirement |
| **0.2** | Attempts a class but fundamental OOP issues (no `__init__`, no `self`, or attributes defined at class level instead of instance level) |
| **0.1** | Writes a function or dictionary that fetches Pokemon data correctly but does not use a class at all |
| **0.0** | No meaningful attempt |

**Key requirements:** Proper class definition, `__init__` with `self`, instance attributes, API integration.

---

## Question 6: DateTime + Groupby (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Converts to datetime with `pd.to_datetime()`, extracts year with `.dt.year`, uses `.groupby("year")["base_stat_total"].mean()`, finds max with `.idxmax()` / `.max()`. Correct result (1996, 313.67) |
| **0.9** | All steps correct and result is correct, but finds the max year in a roundabout way (e.g., sorts the groupby result and takes the first/last row, or iterates over the groupby result) |
| **0.8** | All steps correct but uses `nlargest(1)` or `sort_values().iloc[-1]` instead of `idxmax()`, or minor formatting difference in output (e.g., prints 313.666... without rounding) |
| **0.7** | Groupby and mean correct, `.dt.year` used, but does NOT find/report the max year — only displays the full grouped table without identifying 1996 |
| **0.6** | Groupby and mean are correct, but does NOT use `.dt.year` (e.g., uses `apply()`, string slicing `str[:4]`, or manually extracts year from the date strings). Correct result |
| **0.5** | Uses `pd.to_datetime()` and `.dt.year` correctly, attempts groupby but uses wrong aggregation (e.g., `.sum()` or `.count()` instead of `.mean()`), or groups by wrong column |
| **0.4** | Converts to datetime and extracts year, but no groupby — computes mean manually or uses a for-loop to calculate averages per year |
| **0.3** | Skips datetime conversion entirely but uses string slicing to extract year, then performs groupby with correct mean — correct result, no datetime usage |
| **0.2** | Attempts the problem but only completes 1 of the 3 main steps (parse, group, find max), or uses for-loops for everything with incorrect result |
| **0.1** | Loads the DataFrame and attempts `pd.to_datetime()` but doesn't proceed further |
| **0.0** | No meaningful attempt |

**Key requirements:** `pd.to_datetime()`, `.dt.year`, `.groupby().mean()`.

---

## Question 7: Regex Extraction from Text (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Uses `.str.extract()` with a regex pattern using named groups `(?P<name>...)` or positional groups to extract power, accuracy, and type. Extracts move_name (before colon). Converts numeric columns. All 5 rows correct |
| **0.9** | Uses `.str.extract()` with correct regex for all fields, correct results, but does not convert power/accuracy to numeric (remain as strings) |
| **0.8** | Uses `.str.extract()` for power, accuracy, and type correctly, but extracts move_name with `.str.split(":")` instead of regex — mixing approaches, mostly regex |
| **0.7** | Uses `.str.extract()` with regex but only captures 3 of the 4 required fields (e.g., gets power, accuracy, type but forgets move_name). Captured fields are correct |
| **0.6** | Extracts all 4 fields correctly but uses `.str.split()` / `.str.replace()` chains entirely instead of regex — correct result, good `.str` usage but no regex |
| **0.5** | Uses `.str.extract()` with regex to get some fields, but pattern is partially wrong (e.g., captures power and accuracy but regex fails on type, or named groups are malformed) |
| **0.4** | Uses regex via `re.findall()` or `apply()` with `re.search()` instead of `.str.extract()` — works but not the vectorized pandas approach |
| **0.3** | Uses `apply()` with custom parsing logic (string slicing, splitting) to extract all fields — correct result, no `.str` and no regex |
| **0.2** | Extracts 1-2 fields correctly but the rest are missing or wrong |
| **0.1** | Creates a DataFrame from the Series but no extraction logic attempted |
| **0.0** | No meaningful attempt |

**Key requirement:** `.str.extract()` with regex for full credit. Named groups are a bonus indicator of mastery but not required.

---

## Question 8: API Error Handling + Data Enrichment (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Defines both functions. `fetch_pokemon()` uses `try/except` with a specific exception (e.g., `requests.exceptions.RequestException` or `requests.exceptions.ConnectionError`), checks status code, returns JSON or `None`. `fetch_pokemon_enriched()` calls `fetch_pokemon()`, fetches species data, returns dict with all 4 keys including `is_legendary`. Works correctly for all 3 test IDs |
| **0.9** | Both functions correct, specific exception caught, but status code check uses a non-standard approach (e.g., `response.raise_for_status()` inside try/except instead of explicit `if status_code == 200`). Fully functional |
| **0.8** | Both functions work correctly, but `try/except` catches generic `Exception` instead of a specific exception type. Status code check present. Function composition correct |
| **0.7** | Both functions work correctly with error handling, but `fetch_pokemon_enriched` does NOT reuse `fetch_pokemon` — makes its own separate API call for basic data. Duplicated logic but functional |
| **0.6** | Writes both functions, `fetch_pokemon` handles errors correctly, but `fetch_pokemon_enriched` is incomplete (e.g., doesn't fetch species data, missing `is_legendary`). Or writes a single combined function that does everything |
| **0.5** | Both functions defined and make correct API calls for valid IDs, but error handling only covers one case: either `try/except` OR status code check, not both. Crashes or gives wrong result for edge case (ID 9999) |
| **0.4** | Makes API calls and handles the valid cases correctly (IDs 25, 150), returns correct data, but no error handling at all (no try/except, no status code check) — crashes on ID 9999 |
| **0.3** | Writes one function that fetches basic Pokemon data with some error handling, but no enrichment (no species data, no `is_legendary`). Or writes both functions but they don't return values properly (e.g., prints instead of returning) |
| **0.2** | Attempts API calls but functions are structurally incomplete (e.g., no return value, parameters don't match usage, `None` case not handled leading to crashes) |
| **0.1** | Defines function signatures and makes an API call but doesn't complete the logic |
| **0.0** | No meaningful attempt |

**Key requirements:** Two functions, `try/except` with specific exception, status code checking, function composition, correct handling of non-existent Pokemon.

---

## Question 9: Expanding Pokemon Class (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Adds `get_bmi()` method with correct formula (`weight / height**2`) and `describe()` method with correct f-string including `"/".join(self.types)` and `{bmi:.2f}`. Creates all 3 instances, identifies Snorlax as highest BMI |
| **0.9** | Both methods correct and working, creates all 3 instances, but doesn't identify the highest BMI Pokemon (doesn't compare across instances, only prints descriptions) |
| **0.8** | Both methods defined and work, BMI formula correct, but `describe()` format differs from expected (e.g., doesn't join types with "/", or doesn't format BMI to 2 decimals) |
| **0.7** | Both methods defined, `describe()` is correct, but `get_bmi()` has wrong formula (e.g., `weight / height` without squaring, or `height / weight`). Logic of using methods is correct |
| **0.6** | One method is fully correct, the other is missing entirely. Or `get_bmi()` works but `describe()` doesn't call `get_bmi()` (recalculates BMI inline or hardcodes it) |
| **0.5** | Both methods exist and show correct structure (`def method(self)`), but both have issues (e.g., wrong formula AND wrong string format). Demonstrates understanding of method syntax |
| **0.4** | Methods are defined but don't use `self` correctly (e.g., `get_bmi(name, height, weight)` taking parameters instead of using `self.height`, `self.weight`) |
| **0.3** | Only one method defined and it works correctly, the other is not attempted. Or both are attempted inside the class but one crashes |
| **0.2** | Attempts to add functionality but as standalone functions outside the class instead of as methods |
| **0.1** | Copies the Pokemon class from Q5 but doesn't add any new methods |
| **0.0** | No meaningful attempt |

**Key requirements:** Methods using `self`, correct BMI formula, proper string formatting in `describe()`.

---

## Question 10: Inheritance (1 point)

| Score | Criteria |
|-------|----------|
| **1.0** | Creates a child class that inherits from `Pokemon`, uses `super().__init__(pokemon_id)` in `__init__`, adds 2 new attributes (stored with `self.`), adds 2 new methods (using `self`). Demonstrates working instance with printed output |
| **0.9** | Correct inheritance, `super().__init__()`, 2 new attributes, 2 new methods, but one method is trivial (e.g., a simple getter that just returns `self.attribute` without additional logic) |
| **0.8** | Correct inheritance and `super().__init__()`, has 2+2 but one new attribute is not meaningfully different from parent attributes (e.g., duplicates `self.name` in a different form) |
| **0.7** | Correct inheritance and `super().__init__()`, but only 1 new attribute + 2 new methods, or 2 new attributes + 1 new method. The ones present are well-implemented |
| **0.6** | Inherits from `Pokemon` and uses `super().__init__()`, but is missing either all new attributes OR all new methods (has only one category). Or uses `Pokemon.__init__(self, pokemon_id)` instead of `super()` — works but less Pythonic |
| **0.5** | Correct inheritance syntax and `super()`, adds 1 new attribute and 1 new method. Partial but shows understanding of extending a class |
| **0.4** | Creates a child class with inheritance syntax (`class Child(Pokemon)`) but does NOT call `super().__init__()`, causing parent attributes to be missing or redefined manually. Or redefines all parent attributes from scratch (defeating the purpose of inheritance) |
| **0.3** | Creates a child class with `super().__init__()` working, but no new attributes or methods added — essentially an empty subclass. Shows understanding of inheritance mechanics but doesn't extend |
| **0.2** | Attempts a new class but no inheritance relationship (doesn't use `class Child(Parent)` syntax), or creates composition instead of inheritance (stores a Pokemon instance as an attribute) |
| **0.1** | Creates a standalone class unrelated to Pokemon, or copies the Pokemon class and renames it without inheriting |
| **0.0** | No meaningful attempt |

**Key requirements:** Inheritance syntax, `super().__init__()`, 2 new attributes, 2 new methods.

---

## Grading Summary Table

| Question | Topic | Key "Must-Have" for Full Credit |
|----------|-------|-------------------------------|
| Q1 | DateTime Parsing | `.dt` accessor |
| Q2 | String Operations | `.str` accessor |
| Q3 | Basic API Request | `requests.get()` + `.json()` + nested navigation |
| Q4 | Regex Extraction | `.str.extract()` with regex |
| Q5 | Basic Class | `class`, `__init__`, `self`, instance attributes |
| Q6 | DateTime + Groupby | `.dt.year` + `.groupby().mean()` |
| Q7 | Regex from Text | `.str.extract()` with regex pattern |
| Q8 | API Error Handling | `try/except` (specific), status codes, two functions |
| Q9 | Expanding Class | Methods with `self`, correct logic |
| Q10 | Inheritance | `super().__init__()`, 2 attrs + 2 methods |

## General Deductions (applied after per-question scoring)

- **-0.1** per question: Code runs but has unnecessary imports, dead code, or leftover debugging prints
- **-0.1** per question: Output is correct but doesn't match the expected format specified in the question
- **-0.1** per question: Code works but has poor variable naming that hinders readability (e.g., `x`, `a`, `df2`)
- **-0.2** per question: Hardcoded values instead of computed (e.g., typing `"pikachu"` instead of extracting `data["name"]` from API)
- **No deduction**: Minor style differences (single vs double quotes, f-strings vs `.format()`, extra blank lines) are acceptable and should not be penalized

## General Bonuses (informational, do not exceed 1.0 per question)

These are NOT added to the score but can be noted as positive indicators when a student is borderline between two grades:

- Uses named regex groups `(?P<name>...)` in Q4/Q7
- Adds `response.raise_for_status()` or checks `response.ok` in API questions
- Uses method chaining fluently (e.g., `df["col"].str.strip().str.title()`)
- Adds type hints to class methods or function signatures
- Uses docstrings in classes or functions

## Academic Integrity Note

- **Automatic 0 on exam**: Copy-pasted code from AI assistants (detected by style analysis, identical non-trivial patterns across students, or presence of AI-typical patterns like overly verbose docstrings, excessive error handling not taught in class, or code patterns that don't match the student's demonstrated level)
