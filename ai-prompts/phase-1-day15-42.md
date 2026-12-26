# Phase 1 AI Prompts (Days 15–42)

Each prompt is copy-paste ready. Replace `<placeholders>`.

---

## How to use

- Paste the prompt for the day you're studying into ChatGPT / Claude / Gemini / Copilot / Cursor / Antigravity.
- Replace `<placeholders>` with your specifics.
- If output is too generic, add: "Ask me clarifying questions before answering."
- Always **review** AI output; it can be wrong, outdated, or unsafe.

---

## Day 15 — Install, Syntax & Data Types

```
You are a Python tutor mentoring a Java/C# developer.

Explain Python installation and syntax basics in ~200 words: how to install Python 3.11+, create a venv, and write a first script. Include a table: Java/C# concept | Python equivalent | Example. Cover: dynamic typing, no semicolons/braces, indentation-based blocks, type() function. Then give me a hands-on exercise: install Python, create venv, write a script with variables of 5 types, and print types. Provide expected output but not the full script.
```

## Day 16 — Control Flow

```
You are a Python tutor mentoring a Java/C# developer.

Explain Python control flow (if/elif/else, for, while, break/continue, range) in ~200 words with a comparison table: Java/C# | Python. Include a short example (loop 1–10, print even/odd). Then give me an exercise: write a script that loops 1–20, prints "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both, else the number. Provide expected output for 1–15, not the full script.
```

## Day 17 — Functions

```
You are a Python tutor mentoring a Java/C# developer.

Explain Python functions in ~200 words: def, parameters, return, default args, *args, **kwargs, lambda. Include a table: Java/C# | Python | Example. Then give me an exercise: write a function calculate_pass_rate(passed, total) with edge-case handling (total=0), and a function that accepts *args and returns their sum. Provide expected outputs, not the full script.
```

## Day 18 — Lists and Tuples

```
You are a Python tutor mentoring a Java/C# developer.

Explain lists and tuples in ~200 words: mutability, indexing, slicing, common methods (append, insert, remove, sort), tuple unpacking. Include a table: Java/C# collection | Python | Mutability. Then give me an exercise: create a list of 5 test names, append, remove, slice [1:3], and create a tuple of coordinates. Provide expected outputs, not the full script.
```

## Day 19 — Dictionaries and Sets

```
You are a Python tutor mentoring a Java/C# developer.

Explain dicts and sets in ~200 words: key-value pairs, .get(), .items(), .keys(), .values(), set operations (union, intersection, difference), comprehensions. Include a table: Java/C# | Python. Then give me an exercise: create a bug dict with id/title/severity, safely get a missing key, create a set of unique browsers, and demonstrate set intersection. Provide expected outputs, not the full script.
```

## Day 20 — Strings and Text Processing

```
You are a Python tutor mentoring a Java/C# developer.

Explain Python strings in ~200 words: methods (strip, upper, lower, split, join, replace, format), f-strings, slicing, and basic regex (re module). Include a table: Java/C# string method | Python equivalent. Then give me an exercise: parse "  Bug: Login fails on Chrome  " — strip, uppercase, extract browser name, and use regex to find an email in a sentence. Provide expected outputs, not the full script.
```

## Day 21 — File I/O and JSON

```
You are a Python tutor mentoring a Java/C# developer.

Explain file I/O and JSON in ~200 words: open() modes (r/w/a), with statement (context manager), json.dump/load/dumps/loads, encoding. Include a table: Java/C# | Python. Then give me an exercise: write a dict to results.json with indent=2, read it back, and print a nested value. Provide expected output, not the full script.
```

## Day 22 — Classes and Objects

```
You are a Python tutor mentoring a Java/C# developer.

Explain OOP classes in ~200 words: class, __init__, self (vs this), methods, attributes, __str__/__repr__, properties. Include a table: Java/C# | Python. Then give me an exercise: create a TestCase class with name, priority, status; a run() method that sets status="Passed"; instantiate and print. Provide expected output, not the full script.
```

## Day 23 — Inheritance and Polymorphism

```
You are a Python tutor mentoring a Java/C# developer.

Explain inheritance and polymorphism in ~200 words: class inheritance, super(), method overriding, multiple inheritance (MRO), abstract base classes (ABC). Include a table: Java/C# | Python. Then give me an exercise: create BasePage with click(locator), LoginPage(BasePage) with login(user,pwd) that calls click. Provide expected output, not the full script.
```

## Day 24 — Exception Handling

```
You are a Python tutor mentoring a Java/C# developer.

Explain exception handling in ~200 words: try/except/else/finally, raising exceptions, custom exceptions (class X(Exception)), exception chaining. Include a table: Java/C# | Python. Then give me an exercise: write divide(a,b) handling ZeroDivisionError, and a custom TestFailureError. Provide expected output, not the full script.
```

## Day 25 — Modules and Packages

```
You are a Python tutor mentoring a Java/C# developer.

Explain modules and packages in ~200 words: import, from...import, as, __name__=="__main__", __init__.py, package structure. Include a table: Java/C# (package/import) | Python. Then give me an exercise: create utils.py with add(a,b), main.py that imports and calls it, and a guard so utils.py runs standalone. Provide expected output, not the full script.
```

## Day 26 — List Comprehensions and Generators

```
You are a Python tutor mentoring a Java/C# developer.

Explain list comprehensions and generators in ~200 words: [expr for x in iterable if cond], generator expressions, yield, lazy evaluation, memory differences. Include a table: Java/C# | Python. Then give me an exercise: create a list of squares 0–9 via comprehension, filter evens, and create a generator of squares; show type/size difference. Provide expected output, not the full script.
```

## Day 27 — Decorators and Context Managers

```
You are a Python tutor mentoring a Java/C# developer.

Explain decorators and context managers in ~200 words: decorator syntax (@), wrapping functions, functools.wraps, context managers (__enter__/__exit__), with statement, contextlib. Include a table: Java/C# (AOP/IDisposable) | Python. Then give me an exercise: write a @log_test decorator that prints "Running X" and "Done: result", and a context manager that opens/closes a file. Provide expected output, not the full script.
```

## Day 28 — Type Hints and Dataclasses

```
You are a Python tutor mentoring a Java/C# developer.

Explain type hints and dataclasses in ~200 words: annotations (int, str, List, Optional), dataclass decorator, field defaults, __repr__/__eq__ auto-generated, mypy basics. Include a table: Java/C# | Python. Then give me an exercise: create a @dataclass TestResult with name, status, duration; annotate a function with types; run mypy. Provide expected output, not the full script.
```

## Day 29 — requests Library (REST APIs)

```
You are a Python tutor mentoring a Java/C# developer.

Explain the requests library in ~200 words: GET/POST/PUT/DELETE, Response (status_code, json(), text, headers), params, json=, headers, timeout, error handling. Include a table: Java/C# (HttpClient) | Python (requests). Then give me an exercise: GET a user from JSONPlaceholder, assert status 200, print name; POST a user, assert 201. Provide expected output, not the full script.
```

## Day 30 — Git Basics

```
You are a Git tutor mentoring a Java/C# developer.

Explain Git basics in ~200 words: init, clone, status, add, commit, push, pull, branch, checkout, merge, .gitignore. Include a table: Concept | Command | Note. Then give me an exercise: init a repo, add files, commit, create a feature branch, push to remote. Provide the exact command sequence and expected output, not a tutorial.
```

## Day 31 — Virtual Environments and pip

```
You are a Python tooling tutor mentoring a Java/C# developer.

Explain venv and pip in ~200 words: python -m venv, activation (Windows/macOS), pip install, requirements.txt, pip freeze, pip install -r. Include a table: Java/C# (Maven/Gradle/NuGet) | Python. Then give me an exercise: create venv, install pytest+playwright, freeze to requirements.txt, recreate venv from requirements. Provide exact commands and expected output, not a tutorial.
```

## Day 32 — pytest Basics

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest basics in ~200 words: test file naming (test_*.py / *_test.py), test function naming (test_*), assert statement, running (pytest -v, -k, -x), markers. Include a table: JUnit/TestNG | pytest. Then give me an exercise: write 3 tests (addition, string upper, list append) in test_math.py and run with -v. Provide expected output, not the full script.
```

## Day 33 — pytest Fixtures

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest fixtures in ~200 words: @pytest.fixture, setup/teardown via yield, scopes (function/class/module/session), conftest.py, autouse. Include a table: JUnit @BeforeEach/@AfterEach | pytest fixture. Then give me an exercise: write a fixture that returns a sample user dict, use it in 2 tests, and a fixture with teardown that prints cleanup. Provide expected output, not the full script.
```

## Day 34 — pytest Parametrize

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest parametrize in ~200 words: @pytest.mark.parametrize, multiple params, ids, indirect, combining with fixtures. Include a table: TestNG @DataProvider | pytest parametrize. Then give me an exercise: parametrize a test_add(a,b,expected) with 5 cases including negatives, and a parametrized test with ids. Provide expected output (5 passed), not the full script.
```

## Day 35 — Java/C# to Python Cheat Sheet

```
You are a programming tutor mentoring a Java/C# developer learning Python.

Create a comprehensive cheat sheet in ~300 words: side-by-side for class declaration, method, list/array, dict/map, exception handling, loops, string interpolation, null/None, boolean, equality (== vs is), imports, access modifiers. Format as a markdown table: Concept | Java/C# | Python. Then give me a mini exercise: write a small class in both Java and Python from memory and compare.
```

## Day 36 — Mini Project: CSV to JSON Converter

```
You are a Python coding mentor mentoring a Java/C# developer.

Help me build a CLI tool: python converter.py input.csv output.json that reads CSV, optionally filters by a column value, and writes JSON. Include: argparse for args, csv module, json module, error handling for missing files, --filter column=value. Provide a code skeleton (functions + main guard), the expected CLI usage, and 3 test cases. Do not write the full implementation.
```

## Day 37 — Mini Project: API Data Fetcher

```
You are a Python coding mentor mentoring a Java/C# developer.

Help me build an API data fetcher: fetch users from JSONPlaceholder, filter by city, save to CSV, with error handling (network, HTTP status, empty results) and logging. Include: requests with timeout, retry on 5xx, CSV writing, CLI args. Provide a code skeleton and 3 test scenarios. Do not write the full implementation.
```

## Day 38 — Code Quality: Linting and Formatting

```
You are a Python tooling tutor mentoring a Java/C# developer.

Explain Python code quality tools in ~200 words: black (formatter), ruff (linter+formatter), flake8 (linter), mypy (type checker), pre-commit hooks. Include a table: Tool | Purpose | Command. Then give me an exercise: install black+ruff, format a messy script, run ruff check, fix issues. Provide exact commands and expected output, not a tutorial.
```

## Day 39 — Debugging

```
You are a Python debugging tutor mentoring a Java/C# developer.

Explain debugging in ~200 words: print debugging, breakpoint() (pdb), VS Code debugger (launch config, breakpoints, watch), logging module, and common pitfalls. Include a table: Java/C# (IDE debugger) | Python. Then give me an exercise: use breakpoint() in a script, step through with pdb, and configure VS Code launch.json. Provide commands and expected behavior, not a full tutorial.
```

## Day 40 — Reading Open-Source Test Code

```
You are a QA mentor mentoring a Java/C# developer learning Python.

Explain how to read open-source test code effectively in ~200 words: where to look (conftest, pages, tests), patterns (POM, fixtures, parametrize), and note-taking. Then give me an exercise: clone microsoft/playwright-python (or a popular pytest project), read 2 test files, and note 5 patterns (POM, fixtures, conftest, parametrize, assertions). Provide a checklist for reading, not a tutorial.
```

## Day 41 — Review Week

```
You are a Python/QA review coach mentoring a Java/C# developer.

Plan a review week (Day 41) in ~200 words: re-solve 5 earlier exercises without notes, refactor mini projects (CSV converter, API fetcher), improve naming/docs/tests. Include a checklist: what to verify (tests pass, lint clean, type hints, README). Then give me a 5-day mini plan and a self-assessment rubric (1–5) for: syntax, OOP, pytest, Git, debugging.
```

## Day 42 — Phase 1 Assessment

```
You are a Phase 1 examiner. I know basic Java and C# and some manual QA; I'm learning Python.

Ask me 25 questions one at a time on Python fundamentals (syntax, types, control flow, functions, collections, strings, files/JSON, OOP, exceptions, modules, comprehensions, decorators, type hints, requests, Git, venv, pytest basics/fixtures/parametrize). Give brief feedback after each; at the end give a score and a personalized study list. Start with question 1.
```

---

## Universal follow-ups

- `Explain that again more simply, with a Java/C# code analogy.`
- `Give me 3 more examples of the same concept.`
- `What are common mistakes beginners make here?`
- `Give me a 5-question quiz on just this topic.`
- `Act as a strict reviewer: what's wrong or weak in this answer?`

---
*Updated: December 2026*
