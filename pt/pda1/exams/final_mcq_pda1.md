# PT PDA1 Final Multiple Choice Test

**Format:** 20 questions, 4 options each.  
**Coverage:** 10 basic Python questions and 10 Pandas questions.  
**Question types:** 15 single-answer questions and 5 multiple-answer questions.  
**Intended difficulty:** Moderate, targeting an average score around 6/10 with meaningful spread.

## Student Version

### Basic Python

1. What is the result of the following expression?

```python
17 // 3 + 17 % 3
```

A. `5`  
B. `6`  
C. `7`  
D. `8`

2. What is the value of `result`?

```python
text = "Data Analysis"
result = text[5:13].lower()
```

A. `"data"`  
B. `"analysis"`  
C. `"Analysis"`  
D. `"nalysis"`

3. Which expression evaluates to `True`?

A. `bool("")`  
B. `bool("False")`  
C. `5 == "5"`  
D. `not (3 < 10)`

4. Select all options that modify a list in place.

A. `my_list.append("new")`  
B. `sorted(my_list)`  
C. `my_list.sort()`  
D. `"hello".replace("h", "H")`

5. What is the result?

```python
scores = {"Ana": 8, "Ben": 6}
scores.get("Carla", 0) + scores["Ana"]
```

A. `0`  
B. `6`  
C. `8`  
D. This raises a `KeyError`

6. What is the result of this expression?

```python
len(set("banana"))
```

A. `3`  
B. `4`  
C. `5`  
D. `6`

7. Select all expressions that evaluate to the value shown.

A. `list(range(1, 6, 2)) == [1, 3, 5]`  
B. `list(range(5)) == [1, 2, 3, 4, 5]`  
C. `list(zip(["a", "b"], [1, 2, 3])) == [("a", 1), ("b", 2)]`  
D. `list(enumerate(["x", "y"])) == [(1, "x"), (2, "y")]`

8. What is the final value of `total`?

```python
numbers = [1, 2, 3, 4]
total = 0

for n in numbers:
    if n % 2 == 0:
        continue
    total += n
```

A. `3`  
B. `4`  
C. `6`  
D. `10`

9. What is the result?

```python
def power(base, exponent=2):
    return base ** exponent

power(3) + power(2, 3)
```

A. `12`  
B. `17`  
C. `25`  
D. This raises a `TypeError`

10. Select all true statements about functions.

A. A function without a `return` statement returns `None`.  
B. Keyword arguments can be passed in a different order than the function definition.  
C. Default argument values are used when the caller does not provide that argument.  
D. Positional arguments can always be placed after keyword arguments.

### Pandas

11. What is the result?

```python
import pandas as pd

s = pd.Series([10, 20, 30])
s.mean()
```

A. `10`  
B. `20`  
C. `30`  
D. `60`

12. What is `df.shape`?

```python
df = pd.DataFrame({
    "name": ["Ana", "Ben", "Carla"],
    "score": [8, 6, 9]
})
```

A. `(2, 3)`  
B. `(3, 2)`  
C. `(3,)`  
D. `(6,)`

13. Which command correctly reads a semicolon-separated CSV file into a DataFrame?

A. `pd.read_csv("animals.csv", sep=";")`  
B. `pd.read_json("animals.csv", sep=";")`  
C. `pd.DataFrame("animals.csv", sep=";")`  
D. `pd.read_csv("animals.csv", delimiter="json")`

14. Given this DataFrame, select all options that return the value `20`.

```python
df = pd.DataFrame(
    {"x": [10, 20, 30], "y": [1, 2, 3]},
    index=["a", "b", "c"]
)
```

A. `df.loc["b", "x"]`  
B. `df.iloc[1, 0]`  
C. `df["x"].loc["b"]`  
D. `df.loc[1, "x"]`

15. Which expression filters rows where `age` is greater than 30 and `city` is `"Madrid"`?

A. `df[df["age"] > 30 and df["city"] == "Madrid"]`  
B. `df[(df["age"] > 30) & (df["city"] == "Madrid")]`  
C. `df[df["age"] > 30, df["city"] == "Madrid"]`  
D. `df[(df["age"] > 30) + (df["city"] == "Madrid")]`

16. What value will be in `df.loc[0, "minutes_played"]`?

```python
df = pd.DataFrame({"msPlayed": [120000, 30000]})
df["minutes_played"] = df["msPlayed"] / 60000
```

A. `0.5`  
B. `2.0`  
C. `30`  
D. `120`

17. What is the result?

```python
sales = pd.DataFrame({
    "store": ["A", "B", "A"],
    "quantity": [2, 5, 3]
})

sales.groupby("store")["quantity"].sum().loc["A"]
```

A. `2`  
B. `3`  
C. `5`  
D. `10`

18. Select all valid Pandas expressions based on the course notebooks.

A. `sales["product"].value_counts()`  
B. `sales.groupby("store").agg({"revenue": "mean", "quantity": "sum"})`  
C. `sales.groupby("store")["revenue"].sum().sort_values(ascending=False)`  
D. `sales.group_by("store")["revenue"].sum()`

19. Which expression returns only the `artistName` and `trackName` columns for rows where `msPlayed` is greater than `60000`?

A. `spotify[spotify["msPlayed"] > 60000][["artistName", "trackName"]]`  
B. `spotify.loc[spotify["msPlayed"] > 60000, ["artistName", "trackName"]]`  
C. `spotify[["artistName", "trackName"]].loc[spotify["msPlayed"] > 60000]`  
D. All of the above

20. What is the result?

```python
plays = pd.DataFrame({
    "artist": ["A", "A", "B"],
    "ms": [100, 200, 300]
})

plays.groupby("artist")["ms"].mean().sort_values(ascending=False).index[0]
```

A. `"A"`  
B. `"B"`  
C. `150`  
D. `300`

## Answer Key

| Q | Type | Correct answer(s) | Topic | Intended difficulty |
|---|------|-------------------|-------|---------------------|
| 1 | MC | C | Arithmetic operators | Low |
| 2 | MC | B | String slicing and methods | Medium |
| 3 | MC | B | Boolean conversion and comparison | Medium |
| 4 | MA | A, C | List mutability and methods | Medium |
| 5 | MC | C | Dictionaries and `.get()` | Medium |
| 6 | MC | A | Sets and uniqueness | Low |
| 7 | MA | A, C | `range()`, `zip()`, `enumerate()` | Medium |
| 8 | MC | B | Loops and `continue` | Medium |
| 9 | MC | B | Functions and default arguments | Medium |
| 10 | MA | A, B, C | Function return values and arguments | Medium |
| 11 | MC | B | Pandas Series methods | Low |
| 12 | MC | B | DataFrame shape | Low |
| 13 | MC | A | Reading CSV files | Low |
| 14 | MA | A, B, C | `.loc`, `.iloc`, column selection | Medium |
| 15 | MC | B | Boolean filtering with multiple conditions | High |
| 16 | MC | B | Computed columns | Medium |
| 17 | MC | C | `groupby()` and `.sum()` | Medium |
| 18 | MA | A, B, C | `value_counts()`, `.agg()`, sorting | High |
| 19 | MC | D | Filtering and selecting columns | Medium |
| 20 | MC | B | `groupby()`, mean, sorting, index | High |

