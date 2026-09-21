# OOP Fundamentals - Quick Reference

## 1. Classes & Objects

### Define a class with `__init__`
```python
class Contact:
    def __init__(self, first_name, last_name, email):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
```

### Create objects (instances)
```python
c1 = Contact("Alice", "Smith", "alice@gmail.com")
c2 = Contact("Bob", "Jones", "bob@company.org")

# Each object has its own state
print(c1.first_name)  # "Alice"
print(c2.first_name)  # "Bob"
```

## 2. Methods

### Methods that return values
```python
class Contact:
    # ...
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def email_domain(self):
        return self.email.split("@")[1]
```

### Methods that modify state
```python
class TodoList:
    def __init__(self, owner):
        self.owner = owner
        self.tasks = []

    def add_task(self, task, priority=3):
        self.tasks.append({"task": task, "priority": priority, "done": False})

    def complete_task(self, task):
        for t in self.tasks:
            if t["task"] == task:
                t["done"] = True
                return
        print(f"Task '{task}' not found")
```

### Methods with validation
```python
class FlightBooking:
    # ...
    def book(self, passenger_name):
        if self.is_full():
            print(f"Flight is full - cannot book {passenger_name}")
            return
        self.passengers.append(passenger_name)
```

### Methods calling other methods
```python
class BudgetTracker:
    # ...
    def remaining_budget(self):
        return self.monthly_budget - self.total_spent()

    def is_over_budget(self):
        return self.total_spent() > self.monthly_budget
```

## 3. Instance Attributes vs Class Attributes

### Instance attributes — unique to each object
```python
class GradeBook:
    def __init__(self, student_name, subject):
        self.student_name = student_name  # instance attribute
        self.subject = subject            # instance attribute
        self.scores = []                  # instance attribute (mutable default)
```

### Class attributes — shared by all instances
```python
class GradeBook:
    max_score = 100  # class attribute

    def __init__(self, student_name, subject):
        self.student_name = student_name
        self.scores = []

# Access via class or instance
GradeBook.max_score     # 100
gb = GradeBook("Alice", "Math")
gb.max_score            # 100
```

## 4. Default Mutable Attributes

### Always initialize mutable defaults inside `__init__`
```python
# CORRECT - each instance gets its own list
class TodoList:
    def __init__(self, owner):
        self.tasks = []

# WRONG - all instances would share the same list
class TodoList:
    def __init__(self, owner, tasks=[]):
        self.tasks = tasks
```

## 5. Computed Values & Guards

### Handle empty collections
```python
class GradeBook:
    # ...
    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def highest(self):
        return max(self.scores)
```

### Clamp values to a range
```python
def add_score(self, score):
    self.scores.append(min(max(score, 0), self.max_score))
```

## 6. Aggregation with Dicts

### Group and sum values by category
```python
class BudgetTracker:
    # ...
    def spending_by_category(self):
        by_cat = {}
        for e in self.expenses:
            cat = e["category"]
            by_cat[cat] = by_cat.get(cat, 0) + e["amount"]
        return by_cat
```

### Find max item in a list of dicts
```python
def largest_expense(self):
    return max(self.expenses, key=lambda e: e["amount"])
```

## 7. Objects in Collections

### Store objects in lists
```python
athletes = [Athlete("Carlos", "ESP"), Athlete("Liu", "CHN")]

board = Leaderboard("Long Jump")
for a in athletes:
    board.add_athlete(a)
```

### Sort objects by attribute or method
```python
def ranking(self):
    return sorted(self.athletes, key=lambda a: a.best_score(), reverse=True)
```

### Filter objects
```python
def filter_by_country(self, country):
    return [a for a in self.athletes if a.country == country]
```

### Aggregate across objects
```python
def average_best_score(self):
    bests = [a.best_score() for a in self.athletes]
    return sum(bests) / len(bests)
```

## 8. Common Patterns

### `describe()` method for readable output
```python
def describe(self):
    return f"{self.name}: {len(self.items)} items, total: ${self.total():.2f}"
```

### Formatted multi-line strings
```python
def describe(self):
    return (
        f"{self.flight_number}: {self.origin} → {self.destination}\n"
        f"  Passengers: {len(self.passengers)}/{self.capacity}\n"
        f"  Revenue: ${self.revenue():.2f}"
    )
```

### Two classes working together
```python
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        # ...

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []  # list of Song objects

    def add_song(self, song):
        self.songs.append(song)

    def longest_song(self):
        return max(self.songs, key=lambda s: s.duration)
```

## Quick OOP Cheat Sheet

| Concept | Syntax |
|---------|--------|
| Define a class | `class MyClass:` |
| Constructor | `def __init__(self, ...):` |
| Instance attribute | `self.name = name` |
| Class attribute | `class MyClass: count = 0` |
| Call a method | `obj.method()` |
| Method calling method | `self.other_method()` |
| Access attribute | `obj.attribute` |
| Sort objects | `sorted(items, key=lambda x: x.attr)` |
| Filter objects | `[x for x in items if x.attr == val]` |
| Max by attribute | `max(items, key=lambda x: x.attr)` |
| Safe dict increment | `d[k] = d.get(k, 0) + value` |
| Clamp a value | `min(max(value, lo), hi)` |
