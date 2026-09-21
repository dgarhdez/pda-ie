# Midterm Exam v2 - Context

## Files Created
- `midterm_exam_v2.ipynb` - Student version (empty code cells)
- `midterm_exam_v2_solved.ipynb` - Instructor version (with solutions)

## Exam Structure

**Time:** 1 hour | **Points:** 10 (1 per question) | **Pass:** 9/10

### Topics Covered
1. DateTime parsing & extraction
2. String operations
3. APIs (Pokemon API)
4. Regex pattern matching
5. OOP (classes)
6. Error handling

---

## Questions Summary

### Q1: DateTime Parsing & Extraction
Parse mixed-format date strings into datetime, extract year/month/day_of_week.

### Q2: String Operations
Clean messy Pokemon names (strip whitespace, title case), filter names starting with "P".

### Q3: Basic API Request
Fetch Pikachu from API, print ability count and names.
**Expected:** `Pikachu has 2 abilities: ['static', 'lightning-rod']`

### Q4: Regex Pattern Matching
Extract Pokemon ID from URLs using regex into numeric column.
**Expected IDs:** `25, 1, 150, 6, 132`

### Q5: Basic Pokemon Class
Create `Pokemon` class that fetches from API and stores `name`, `height`, `weight`, `types`.
**Expected:** `name='pikachu'`, `height=4`, `weight=60`, `types=['electric']`

### Q6: DateTime + Groupby
Parse dates, group by year, find year with highest average base stat total.
**Expected:** `1996` with average BST of `313.67`

### Q7: Regex Extraction from Text
Extract move stats (power, accuracy, type, move_name) from text using regex.

### Q8: API Error Handling + Data Enrichment
Two functions:
- `fetch_pokemon(pokemon_id)` - with specific exception handling (e.g., `except RequestException as e`)
- `fetch_pokemon_enriched(pokemon_id)` - adds `is_legendary` from species endpoint

### Q9: Expanding the Pokemon Class
Add `bmi()` and `describe()` methods to Q5's class.
**Expected highest BMI:** Snorlax with BMI `10.43`

### Q10: Integration Challenge
Create Pokemon objects for IDs 1-10, validate names with regex, filter BMI > 3, create sorted DataFrame.

---

## Pokemon API Reference

Base URL: `https://pokeapi.co/api/v2/`

| Endpoint | Description |
|----------|-------------|
| `/pokemon/{id_or_name}` | Basic Pokemon data |
| `/pokemon-species/{id}` | Species info (is_legendary) |

### Response Structure
```python
{
    "name": "pikachu",
    "id": 25,
    "height": 4,      # decimeters
    "weight": 60,     # hectograms
    "types": [{"type": {"name": "electric"}}],
    "abilities": [{"ability": {"name": "static"}}]
}
```

---

## Design Decisions

### Question Writing Principles
1. State the goal, not the steps
2. Don't reveal methods/techniques - students should know what to use
3. Only hint at concepts NOT taught in class
4. Explicitly mention required techniques (regex, string methods, etc.) in question body
5. Add expected output for questions with short verifiable answers

### OOP Progression
- Q5: Basic class with API fetch in constructor
- Q9: Expand with methods (bmi, describe)
- Q10: Use expanded class in integration challenge

### BMI Thresholds
- Q9: Uses Snorlax (ID 143) which has BMI 10.43
- Q10: Changed from BMI > 10 to BMI > 3 (Pokemon 1-10 all have BMI < 4)
