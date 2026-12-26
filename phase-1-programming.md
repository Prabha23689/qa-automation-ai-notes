# Phase 1 — Programming Refresher: Java/C# → Python (Days 15–42)

> **Goal:** Refresh your Java/C# basics and pivot to Python for AI-driven QA.  
> **Time:** ~1.5 hrs/day weekdays, 3 hrs/day weekends.

---

## Day 15 — Python Setup & Syntax Basics

**Topic:** Python installation, syntax, variables, data types.

**Learning Objectives:**
- Install Python, set up venv, write first script
- Understand dynamic typing (no `int x = 5`)

**Practice:**
```python
# hello.py
name = "QA Engineer"
age = 25
skills = ["Python", "Java", "C#"]
print(f"Hello {name}, you know {len(skills)} languages")
```

**Self-Check:**
1. Q: How is Python typing different from Java? → A: Dynamic (no type declarations needed)
2. Q: What is a venv? → A: Isolated Python environment (like a project-specific JDK)

---

## Day 16 — Control Flow: if/else, loops

**Topic:** Conditionals, for/while loops, break/continue.

**Practice:**
```python
for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
```

**Self-Check:**
1. Q: Python's equivalent of Java's `for (int i=0; i<10; i++)`? → A: `for i in range(10):`

---

## Day 17 — Functions

**Topic:** Defining functions, parameters, return values, default args, *args/**kwargs.

**Practice:**
```python
def calculate_pass_rate(passed, total):
    if total == 0:
        return 0
    return (passed / total) * 100

print(calculate_pass_rate(85, 100))  # 85.0
```

**Self-Check:**
1. Q: How do you define a function? → A: `def function_name(params):`
2. Q: What is *args? → A: Variable number of positional arguments

---

## Day 18 — Data Structures: Lists & Tuples

**Topic:** Lists (mutable), tuples (immutable), list methods, slicing.

**Practice:**
```python
tests = ["login", "checkout", "search"]
tests.append("logout")
tests[0] = "login_v2"
print(tests[1:3])  # ['checkout', 'search']
coords = (10, 20)  # tuple - immutable
```

**Self-Check:**
1. Q: List vs Tuple? → A: List mutable, tuple immutable
2. Q: Slicing `lst[1:4]` returns? → A: Elements at index 1,2,3

---

## Day 19 — Dictionaries & Sets

**Topic:** Dicts (key-value), sets (unique), comprehensions.

**Practice:**
```python
bug = {"id": 101, "title": "Login fails", "severity": "High"}
print(bug["title"])
unique_browsers = {"Chrome", "Firefox", "Chrome"}  # {'Chrome', 'Firefox'}
```

**Self-Check:**
1. Q: How to get a value safely? → A: `dict.get("key", default)`
2. Q: Set vs List? → A: Set = unique, unordered; List = ordered, allows duplicates

---

## Day 20 — String Manipulation

**Topic:** String methods, f-strings, slicing, regex basics.

**Practice:**
```python
text = "  Bug: Login fails on Chrome  "
print(text.strip().upper())
print(f"Browser: {text.split()[-1]}")
import re
emails = re.findall(r'\S+@\S+', "contact: qa@test.com")
```

**Self-Check:**
1. Q: f-string syntax? → A: `f"Hello {name}"`
2. Q: How to split a string? → A: `str.split(delimiter)`

---

## Day 21 — File I/O & JSON

**Topic:** Reading/writing files; JSON handling.

**Practice:**
```python
import json
data = {"tests": [{"name": "login", "status": "pass"}]}
with open("results.json", "w") as f:
    json.dump(data, f, indent=2)
with open("results.json") as f:
    loaded = json.load(f)
```

**Self-Check:**
1. Q: Why use `with` statement? → A: Auto-closes file (context manager)
2. Q: json.load vs json.loads? → A: load = from file; loads = from string

---

## Day 22 — OOP: Classes & Objects

**Topic:** Classes, __init__, methods, attributes (Java/C# → Python).

**Practice:**
```python
class TestCase:
    def __init__(self, name, priority="Medium"):
        self.name = name
        self.priority = priority
        self.status = "Not Run"
    def run(self):
        self.status = "Passed"
        return f"{self.name}: {self.status}"

tc = TestCase("Login Test", "High")
print(tc.run())
```

**Self-Check:**
1. Q: What is `self`? → A: Reference to current instance (like `this` in Java/C#)
2. Q: Constructor name? → A: `__init__`

---

## Day 23 — OOP: Inheritance & Polymorphism

**Topic:** Inheritance, method overriding, super().

**Practice:**
```python
class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def click(self, locator):
        print(f"Clicking {locator}")

class LoginPage(BasePage):
    def login(self, user, pwd):
        self.click("#username")
        print(f"Logging in as {user}")
```

**Self-Check:**
1. Q: How to call parent constructor? → A: `super().__init__(...)`
2. Q: Method overriding? → A: Redefine method in child class with same name

---

## Day 24 — Exception Handling

**Topic:** try/except/finally, raising exceptions, custom exceptions.

**Practice:**
```python
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    finally:
        print("Cleanup done")

class TestFailureError(Exception):
    pass
```

**Self-Check:**
1. Q: Python's catch block? → A: `except`
2. Q: finally block purpose? → A: Always runs (cleanup)

---

## Day 25 — Modules & Packages

**Topic:** import, from...import, creating modules, __name__ == "__main__".

**Practice:**
```python
# utils.py
def add(a, b): return a + b

# main.py
from utils import add
print(add(2, 3))

if __name__ == "__main__":
    print("Running as script")
```

**Self-Check:**
1. Q: Difference between `import x` and `from x import y`? → A: First imports module; second imports specific name

---

## Day 26 — List Comprehensions & Generators

**Topic:** Concise list creation; generator expressions.

**Practice:**
```python
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
gen = (x**2 for x in range(10))  # generator
```

**Self-Check:**
1. Q: List comp vs generator? → A: List comp creates full list in memory; generator is lazy

---

## Day 27 — Decorators & Context Managers

**Topic:** @decorator syntax; `with` statement; creating context managers.

**Practice:**
```python
def log_test(func):
    def wrapper(*args, **kwargs):
        print(f"Running {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Done: {result}")
        return result
    return wrapper

@log_test
def test_login():
    return "PASS"

test_login()
```

**Self-Check:**
1. Q: What is a decorator? → A: Function that wraps another function to add behavior

---

## Day 28 — Type Hints & Dataclasses

**Topic:** Type annotations; @dataclass for cleaner classes.

**Practice:**
```python
from dataclasses import dataclass
from typing import List

@dataclass
class TestResult:
    name: str
    status: str
    duration: float

r = TestResult("login", "pass", 1.2)
print(r)
```

**Self-Check:**
1. Q: Purpose of type hints? → A: Documentation + IDE support + static checking (mypy)

---

## Day 29 — Working with APIs: requests library

**Topic:** HTTP requests, JSON parsing, status codes.

**Practice:**
```python
import requests
resp = requests.get("https://jsonplaceholder.typicode.com/users/1")
print(resp.status_code)
print(resp.json()["name"])
```

**Self-Check:**
1. Q: requests.get returns? → A: Response object
2. Q: How to get JSON body? → A: `resp.json()`

---

## Day 30 — Git Basics

**Topic:** clone, status, add, commit, push, pull, branch.

**Practice:**
```bash
git init
git add .
git commit -m "Initial commit"
git branch feature-tests
git checkout feature-tests
git push origin feature-tests
```

**Self-Check:**
1. Q: Difference between git fetch and git pull? → A: fetch downloads; pull = fetch + merge

---

## Day 31 — Virtual Environments & pip

**Topic:** venv, pip install, requirements.txt, pip freeze.

**Practice:**
```bash
python -m venv venv
# Windows: venv\Scripts\activate
pip install pytest playwright
pip freeze > requirements.txt
pip install -r requirements.txt
```

**Self-Check:**
1. Q: Why use venv? → A: Isolate dependencies per project

---

## Day 32 — pytest Basics

**Topic:** Writing tests, assertions, running, fixtures.

**Practice:**
```python
# test_math.py
def test_addition():
    assert 2 + 2 == 4

def test_string():
    assert "qa".upper() == "QA"

# Run: pytest -v
```

**Self-Check:**
1. Q: pytest test file naming? → A: Must start with `test_` or end with `_test.py`
2. Q: Assertion syntax? → A: `assert condition`

---

## Day 33 — pytest Fixtures

**Topic:** Fixtures for setup/teardown, scope.

**Practice:**
```python
import pytest

@pytest.fixture
def sample_user():
    return {"name": "test", "role": "admin"}

def test_user_name(sample_user):
    assert sample_user["name"] == "test"
```

**Self-Check:**
1. Q: Fixture scopes? → A: function (default), class, module, session

---

## Day 34 — pytest Parametrize

**Topic:** Running same test with multiple inputs.

**Practice:**
```python
import pytest

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
])
def test_add(a, b, expected):
    assert a + b == expected
```

**Self-Check:**
1. Q: Benefit of parametrize? → A: DRY — one test, many inputs

---

## Day 35 — Java/C# → Python Cheat Sheet

**Topic:** Side-by-side comparison.

**Practice:** Create your own cheat sheet comparing:
- Class declaration
- Method definition
- List/Array
- Dict/Map
- Exception handling
- Loops
- String interpolation

**Self-Check:** Can you write a small class in both Java and Python from memory?

---

## Day 36 — Mini Project: CSV → JSON Converter

**Topic:** Combine file I/O, JSON, functions, CLI args.

**Practice:**
- Build a CLI tool: `python converter.py input.csv output.json`
- Read CSV, filter rows by a column value, write JSON

**Self-Check:** Does it handle missing files gracefully?

---

## Day 37 — Mini Project: API Data Fetcher

**Topic:** Use requests to fetch and process API data.

**Practice:**
- Fetch 10 users from JSONPlaceholder
- Filter users by city, save to CSV
- Add error handling for network failures

---

## Day 38 — Code Quality: Linting & Formatting

**Topic:** black, flake8, ruff; pre-commit hooks.

**Practice:**
```bash
pip install black ruff
black my_script.py
ruff check my_script.py
```

**Self-Check:** What does `black` do? → A: Auto-formats Python code (opinionated)

---

## Day 39 — Debugging in Python

**Topic:** pdb, VS Code debugger, print debugging.

**Practice:**
- Use `breakpoint()` in a script
- Step through with VS Code debugger

---

## Day 40 — Reading Other People's Code

**Topic:** Navigating open-source test projects.

**Practice:**
- Clone a popular Playwright Python repo (e.g., microsoft/playwright-python)
- Read 2 test files; note patterns (POM, fixtures, conftest)

---

## Day 41 — Review Week

**Topic:** Consolidate Phase 1.

**Practice:**
- Re-solve 5 earlier problems without notes
- Refactor your mini projects

---

## Day 42 — Phase 1 Assessment

**Topic:** Self-assessment quiz (25 questions).

**Practice:**
- Build a small Python package with 2 modules + tests
- All tests must pass with pytest

**Milestone:** ✅ You can write a Python script that reads data, processes it, and writes output — and explain how it maps to Java/C#.

---

## 📌 Phase 1 Key Takeaways
- Python syntax is lighter than Java/C# but concepts are the same (OOP, exceptions, collections)
- `pytest` is the standard test runner — learn fixtures and parametrize well
- Always use `venv` + `requirements.txt`
- Use `black`/`ruff` for code quality
- Your Java/C# OOP knowledge is a superpower — leverage it

---
*Next: [Phase 2 — Test Frameworks](phase-2-frameworks.md)*
