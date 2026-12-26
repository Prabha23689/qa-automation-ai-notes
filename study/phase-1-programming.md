# Phase 1 — Programming Refresher: Java/C# → Python (Days 15–42)

> Python 3.11+ and pytest 8. Every day follows the same five headings: 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes. Roughly 1.5 h on weekdays, ~3 h on weekends.

## Day 15 — Install, Syntax & Data Types

### 📖 Learn

Python 3.11+ is dynamically typed and indentation-based: you write `name = "QA"` and the type exists only at runtime. In Java (`String name = "QA";`) or C# (`string name = "QA";`) you declare the type; in Python you don't, and there is no `public`, no semicolons, and no braces. Blocks are defined by indentation (4 spaces), so bad indentation is a `SyntaxError`, not a style complaint.

Core types you will use daily: `int` (arbitrary precision — no 32-bit overflow), `float` (IEEE-754 double, so `0.1 + 0.2 != 0.3`), `bool` (`True`/`False` — capitalised), `str` (immutable, Unicode) and `None` (Python's `null`; C# `null`, Java `null`, but `None` is the one "no value" object). Containers: `list`, `tuple`, `dict`, `set` (days 18–19). Type hints like `bug_id: int = 101` are annotations, not enforcement — Java/C# would reject `bug_id = "101"` at compile time, while Python runs it and tools like mypy/ruff flag it later.

```python
bug_id: int = 101
title: str = "Login fails on Chrome"
severity = "High"              # inferred str
print(f"BUG-{bug_id}: {title} [{severity}]")
print(type(severity))          # <class 'str'>
print(0.1 + 0.2)               # 0.30000000000000004
```

Mapping to what you already know: `class` → page object class, `this` → `self`, `try/catch` → `try/except`, `ArrayList` → `list`, `Dictionary` → `dict`, Maven/Gradle → venv+pip, NuGet → pip.

### 🧪 Hands-on (~1.5 h)

1. Install Python 3.11+ (python.org, tick "Add python.exe to PATH", or `winget install Python.Python.3.12`). Check `python --version` → `Python 3.12.x`.
2. Create a project folder and an isolated environment (venv+pip is covered properly on Day 31, but you need it now):
```
mkdir qa-automation-ai-notes\day15
cd qa-automation-ai-notes\day15
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`. Your prompt should now start with `(.venv)`.
3. Create `day15_types.py` with the example above, plus:
```python
count = 3
count = "three"          # legal in Python; a compile error in Java/C#
print(count, type(count))
```
4. Run `python day15_types.py`.

**Correct result:** `BUG-101: Login fails on Chrome [High]`, `<class 'str'>`, `0.30000000000000004`, then `three <class 'str'>`. If you get a `SyntaxError`, check indentation; if `python` opens the Microsoft Store, the installer's PATH option was missed.

**Deliverable:** `day15_types.py` committed to your repo folder plus a 5-line note file.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 15: install, syntax and data types.

Task: Teach me Python syntax and core data types (int, float, bool, str, None) using Java/C# comparisons, including the dynamic-typing trap where a variable changes type. Include one tiny runnable example and the exact commands to create a venv on Windows and run a script.

Output format: short prose with a small table (Concept | Java/C# | Python), then the code block, then 3 check questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. Why does `0.1 + 0.2` print `0.30000000000000004`, and how should an assertion handle it? — Floats are binary doubles; compare with `round(actual, 10)` or `math.isclose()` instead of `==`.
2. What replaces Java's `this` inside an instance method? — `self`, passed explicitly as the first parameter.
3. Do type hints enforce anything at runtime? — No; they are annotations checked by static tools (mypy/pyright/ruff) or ignored by the interpreter.

### 📝 Notes to write

- Python has no type declarations and no semicolons; indentation defines blocks — consistent 4 spaces.
- `None` is the default return value and the "no value" singleton; check with `is None`, not `== None`.
- `int` has no fixed width; `float` is a double and loses precision for money (use `decimal` later).
- venv keeps project packages isolated, like a per-project JDK/Gradle setup.

## Day 16 — Control Flow: conditionals and loops

### 📖 Learn

Use `if` / `elif` / `else` (not `else if`) and `match` (Python 3.10+, structural pattern matching) for multi-way branches. Indentation decides the block. Truthiness is broader than in Java/C#: `0`, `""`, `[]`, `{}`, `set()`, `None` are falsy; non-zero numbers, non-empty strings/lists/dicts and most objects are truthy. Write explicit comparisons in assertions (`if len(bugs) == 0`) so failures read clearly.

`for` walks any iterable (list, string, dict keys, file lines) and gives no index by default — use `enumerate(items)` for index+value or `zip(a, b)` to pair two lists. There is no C-style `for (int i = 0; i < n; i++)`; use `range(n)` (0…n-1), `range(1, 11)` (1…10) and `range(0, n, 2)` (step). `while` repeats while a condition holds and needs its own counter update, otherwise it loops forever. `break` exits the innermost loop; `continue` jumps to the next iteration. Java/C# enhanced `for` → `for item in items`.

```python
for case in ["PASS", "FAIL", "SKIP"]:
    if case == "PASS":
        print("green")
    elif case == "FAIL":
        print("red")
    else:
        print("grey")

i = 0
while i < 3:
    print(i)
    i += 1
```

Java's `switch` → `if/elif` chain or `match`; the ternary `a if cond else b` replaces `cond ? a : b`.

### 🧪 Hands-on (~1.5 h)

Create `day16_flow.py` that:

1. Holds `statuses = ["PASS", "FAIL", "PASS", "SKIP", "FAIL"]`.
2. Uses a `for` loop with `enumerate` to print `0: PASS` style lines, printing `FAIL` as `red` and everything else as `grey`.
3. Uses a `while` loop to find the index of the first `"FAIL"` and prints `first failure at index 1` (or `none` if absent).
4. Prints a summary: total, failures, passes.

Expected output shape:
```
0: PASS -> green
1: FAIL -> red
2: PASS -> green
3: SKIP -> grey
4: FAIL -> red
first failure at index 1
total=5 failures=2 passes=2
```
Run `python day16_flow.py`. If your output prints `5` inside the while loop or never stops, the counter update is missing.

**Deliverable:** `day16_flow.py` + notes listing when you'd choose `for` vs `while` in a test script (usually `for` over known data, `while` for retries/timeouts).

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 16: control flow — if/elif/else, for/while, break/continue, range/enumerate/zip.

Task: Explain Python control flow for someone coming from Java/C#, showing how for-loops replace C-style loops and enhanced for, and when a while loop fits retry/timeout logic. Give one tiny runnable example that counts PASS/FAIL/SKIP statuses.

Output format: brief prose, one code block with expected output, then 3 quiz questions with short answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. What does `range(1, 11)` produce? — Integers 1 through 10; the stop value is excluded.
2. Difference between `break` and `continue`? — `break` leaves the loop entirely; `continue` skips the rest of this iteration and moves to the next.
3. How do you get both index and value in a `for` loop? — `for i, item in enumerate(items):`

### 📝 Notes to write

- `range` stop is exclusive; `range(start, stop, step)`.
- Falsy values: `None`, `False`, `0`, `""`, `[]`, `{}`, `set()` — be explicit in assertions.
- `while` needs a terminating update; guard loops with a max-retry count in tests.
- `enumerate` and `zip` remove most manual index arithmetic.

## Day 17 — Functions, arguments and scope

### 📖 Learn

Define with `def`, name descriptively, and return explicitly (implicitly `None`). Parameters can be positional, keyword, or defaulted: `def pass_rate(passed, total, label="suite")`. Call with keywords for clarity (`pass_rate(total=20, passed=15)`). `*args` collects extra positional args as a tuple; `**kwargs` collects extra keyword args as a dict — useful for helper wrappers, not for everyday test logic.

The classic trap: a mutable default is created once and shared across calls, so `def add(item, bucket=[])` accumulates items between calls. Use `None` as the default and create the list inside the function.

No overloading: Java/C# overloads by parameter list, Python picks one implementation and dispatches at runtime on what you write. Use defaults, `*args`, or separate names instead. `void` becomes no `return` (or `return None`). A docstring (`"""Return pass rate."""`) is the function's documentation and shows in help(). Scope: variables assigned inside a function are local; use parameters instead of `global`, which is rare in test code. `lambda x: x * 2` is a one-line function for short keys/sorts.

```python
def pass_rate(passed: int, total: int, *, label: str = "suite") -> float:
    if total == 0:
        return 0.0
    rate = passed / total * 100
    print(f"[{label}] {rate:.1f}%")
    return rate

print(pass_rate(18, 20))
print(pass_rate(total=20, passed=15, label="checkout"))
```

`*` before `label` makes it keyword-only, preventing positional misuse.

### 🧪 Hands-on (~1.5 h)

1. Create `day17_functions.py` with `pass_rate(passed, total, label="suite")` as above.
2. Add `count_status(*statuses)` that returns a dict of counts (`{"PASS": 2, "FAIL": 1}`) using a loop and `counts[status] = counts.get(status, 0) + 1`.
3. Add `safe_div(a, b)` returning `0.0` when `b == 0` (you'll make this raise properly on Day 24 — for now, guard it).
4. Call each three ways: positional, keyword, and with the mutable-default trap demonstrated:
```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item("a"))   # ['a']
print(add_item("b"))   # ['a', 'b']  <- shared default, the bug
```
5. Run `python day17_functions.py`.

Expected: two percentage lines (`[suite] 90.0%`, `[checkout] 75.0%`), a counts dict, `0.0` for the divide, and the shared-bucket output above.

**Deliverable:** `day17_functions.py` + a note on why mutable defaults are dangerous.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 17: functions, parameters, defaults, *args/**kwargs, scope, and the mutable-default argument trap.

Task: Explain Python functions compared to Java/C# methods (no overloading, keyword-only args, return None), then show a small reusable test-helper function with a default argument and the safe None-sentinel pattern.

Output format: short prose, one runnable code block with expected output, one "common bug" callout, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. Why is `def f(x, bucket=[])` risky? — The list is created once at definition time and shared by every call that omits `bucket`.
2. What does a function without `return` give you? — `None`.
3. How do you force an argument to be passed by name? — Put it after a `*` (keyword-only) or use keyword arguments at the call site.

### 📝 Notes to write

- Default values must be immutable (None, numbers, strings, tuples) or created inside the function.
- Keyword arguments make test helper calls readable: `check(response, expected_status=200)`.
- `print` inside helpers is okay for learning; prefer returning values and letting tests assert.
- `lambda` is for tiny throwaway functions, e.g. `sorted(items, key=lambda b: b["severity"])`.

## Day 18 — Lists and tuples

### 📖 Learn

A `list` is an ordered, mutable sequence: `bugs = ["login", "checkout"]`. Use `append` (one item), `extend` (many), `insert(index, item)`, `remove(value)` (first match, raises `ValueError` if absent), `pop()` (last, or `pop(i)`), `index`, `count`, `sort()` (in place, returns `None`) and `reverse()` (in place). `sorted(bugs)` returns a new sorted list and leaves the original alone — a classic Java/C# reflex bug is `bugs = bugs.sort()`, which makes `bugs` become `None`.

Slicing `bugs[1:3]` returns a new list (indices 1, 2; stop excluded); negative indices count from the end (`bugs[-1]` is the last item); `bugs[:2]` and `bugs[2:]` are common. `+` concatenates and `*` repeats, both producing new lists. `in` checks membership. Java `ArrayList` → `list` with `add`/`get`/`size` becoming `append`/`[i]`/`len()`; C# `List<T>` maps almost one-to-one.

A `tuple` is an immutable sequence: `coords = (10, 20)`. Use it for fixed records (bug id + severity) and as a dict key when its contents are hashable. Unpack with `first, last = bugs[0], bugs[-1]`, and `a, b = b, a` swaps without a temp variable. Java arrays are fixed-length, so a tuple is closer to a small immutable value object; C# `ValueTuple` is the nearest habit.

```python
bugs = ["login", "checkout"]
bugs.append("search")
bugs.insert(0, "smoke")
print(bugs[0], bugs[-1], len(bugs))
print(bugs[1:3])
bugs.sort()
print(bugs)
fixed = tuple(bugs)
print(fixed, type(fixed))
```

### 🧪 Hands-on (~1.5 h)

Create `day18_lists.py`:

1. Start with `bugs = ["login", "checkout", "search"]`.
2. `append("payment")`, `insert(0, "smoke")`, then print the first, last, length, and the slice `bugs[1:3]`.
3. Sort a copy with `sorted(bugs, reverse=True)` and print both the original and the sorted copy to prove the original is unchanged.
4. Demonstrate `bugs.sort()` then print `type(bugs.sort())` to see `NoneType`.
5. Create `env = ("windows", "chrome", "120")` and unpack it into three variables; print them.
6. Run `python day18_lists.py`.

Expected result: first `smoke`, last `payment`, length `5`, slice `['checkout', 'search']`, the descending list, then `None` for the sort return type, and `windows chrome 120`.

**Deliverable:** `day18_lists.py` + a note on `sort()` vs `sorted()`.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 18: lists and tuples — mutability, append/insert/remove/pop, sort vs sorted, slicing, negative indices, unpacking, and when to use a tuple.

Task: Explain list and tuple use in test-data handling (lists for collections you mutate, tuples for fixed records/keys), and highlight the `sort()` returns None trap. Include one tiny runnable example with expected output.

Output format: short prose, one code block, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. What does `x = lst.sort()` do? — It sorts `lst` in place and assigns `None` to `x`.
2. How do you get the last element of a list? — `lst[-1]`.
3. When is a tuple the better choice than a list? — When the data must not change (fixed record, dict key, function return of multiple values).

### 📝 Notes to write

- `sort()` mutates and returns `None`; `sorted()` returns a new list.
- Slicing never mutates: `lst[a:b]` is a copy; `lst[a:b] = [...]` does mutate.
- Tuples are immutable and hashable if contents are hashable — good for fixed env/coordinates.
- Prefer `len()` and indexing over `size()`/`length()` calls from Java/C# habits.

## Day 19 — Dictionaries and sets

### 📖 Learn

A `dict` maps hashable keys to values: `bug = {"id": 101, "title": "Login fails", "severity": "High"}`. Insertion order is preserved (guaranteed since 3.7), so iterating keeps the order you wrote. `d["title"]` raises `KeyError` when missing; `d.get("owner", "unassigned")` returns the default instead. `in` checks keys, not values. Use `d.items()` for key/value loops, `d.keys()`/`d.values()` when you only need one, `d.update({...})` to merge, `del d["k"]` or `d.pop("k", None)` to remove. Keys must be hashable — strings, ints, tuples; a list key raises `TypeError`. Build one with `dict([("a", 1), ("b", 2)])` or `dict(zip(keys, values))`.

A `set` holds unique, unordered elements: `{"chrome", "firefox", "chrome"}` has two items. Use `add`, `discard` (no error if missing), `union` (`|`), `intersection` (`&`), `difference` (`-`). Membership is O(1) on average, so sets beat lists for duplicate detection and "does this browser exist" checks. Iteration order of a set is not something to rely on in assertions — sort it (`sorted(s)`) when output matters. Java `HashMap`/`HashSet` → `dict`/`set` (Java maps had no order guarantee pre-8), C# `Dictionary`/`HashSet` → the same names.

```python
bugs = {"id": 101, "title": "Login fails", "severity": "High"}
print(bugs["title"], bugs.get("owner", "unassigned"))
bugs["owner"] = "qa-1"
for key, value in bugs.items():
    print(f"{key}={value}")

browsers = {"chrome", "firefox", "chrome"}
print(len(browsers), sorted(browsers))
print({"chrome", "edge"} | {"firefox"})
```

`collections.Counter` (stdlib) is the go-to for counting items in a list — you'll use it for severity tallies.

### 🧪 Hands-on (~1.5 h)

Create `day19_dicts.py`:

1. Build `bugs` as above, add `owner`, print a value from `items()` and a missing key via `.get()`.
2. Create `severities = ["High", "Low", "High", "Medium", "High"]` and count with a plain dict loop (not `Counter` yet) — print the result.
3. Create `browsers_a = {"chrome", "firefox"}` and `browsers_b = {"firefox", "edge"}`; print union, intersection, difference.
4. Try `bugs[[1]]` (list key) and note the `TypeError: unhashable type: 'list'`.
5. Run `python day19_dicts.py`.

Expected result: `Login fails unassigned`, then `id=101` etc., then `{'High': 3, 'Low': 1, 'Medium': 1}`, then `{'chrome','firefox','edge'}`, `{'firefox'}`, `{'chrome'}`, and the `TypeError` traceback on the last step (expected — read the last line).

**Deliverable:** `day19_dicts.py` + a note on when to reach for a set instead of a list.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 19: dicts and sets — key/value access, .get vs [], .items(), hashability, sets for uniqueness and fast membership, union/intersection/difference.

Task: Explain dicts and sets for bug/test-data handling, with Java/C# map and set comparisons, and show a small severity-counting example using a plain dict loop.

Output format: short prose, one runnable code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. What's the safe way to read a possibly missing key? — `d.get(key, default)`; `d[key]` raises `KeyError`.
2. Why can't a list be a dict key? — Lists are mutable/unhashable; keys must be hashable.
3. Which is faster for "is this browser in 10k known values?" — a set lookup (average O(1)) versus a list scan (O(n)).

### 📝 Notes to write

- `.get()` avoids crashes on missing fields from messy APIs — very useful for JSON responses.
- Sets are for uniqueness and membership, not order; sort before printing/asserting.
- `Counter` from `collections` is the shortcut for frequency counts.
- Dict keys must be hashable; lists/dicts as keys raise `TypeError`.
## Day 20 — Strings and text processing

### 📖 Learn

`str` is immutable: every "modification" returns a new string. Core methods: `strip()`/`lstrip()`/`rstrip()` (whitespace), `upper()`, `lower()`, `title()`, `replace(old, new, count)`, `split(sep=None, maxsplit)` (no separator splits on any run of whitespace and drops empty pieces — handy for log lines), `join()` (the reverse: `" | ".join(parts)`), `startswith()`/`endswith()`, `find()` (returns `-1`, unlike `index()` which raises) and `in` for substring checks. Slicing works like lists: `text[0:3]`, `text[::-1]` reverses, `text[-4:]` takes the last four. f-strings are the formatting tool: `f"{value:.2f}"`, `f"{value:>10}"`, `f"{value:,}"` for thousands separators, and `!r` for repr-style quoting. Java's `String.format`/`C#` interpolation → f-strings; `StringBuilder` → build a list and `join`.

Practical QA use: normalising test data (`"  Bug: Login FAILS "` → `"bug: login fails"`), parsing assertion messages, splitting log lines (`line.split()` then index fields), and extracting values with regex (`re.findall(r"\d+", text)`). Raw strings `r"\d+"` stop backslashes being escape sequences. `re.search`/`re.match`/`re.fullmatch` differ in anchoring: `match` anchors at the start, `fullmatch` must consume the whole string — prefer `fullmatch` for validation. `re.sub(pattern, replacement, text)` rewrites. Use `re.IGNORECASE` where case shouldn't matter.

```python
line = "  [2026-12-26 09:15:02] LOGIN failed for qa@example.com  "
parts = line.split()
print(parts[0], parts[-1])
print(line.strip().lower().replace("login", "sign-in"))
import re
print(re.findall(r"\S+@\S+", line))
print(re.fullmatch(r"\d+", "101") is not None)
```

Watch out: `+`/`+=` in a loop is slow for large text; `join` a list instead. `str.strip()` with no args strips all whitespace, including tabs/newlines.

### 🧪 Hands-on (~1.5 h)

Create `day20_strings.py`:

1. Store the log line above, split it, print token count and the token containing `@` (use a loop or a comprehension — comprehensions are Day 29, so use a loop now).
2. Normalise a list of bug titles into lowercase, stripped, hyphenated form using `replace` per space (loop; no regex yet) and print them.
3. Extract all numeric tokens from `"Retries: 3, timeout: 5000ms, status 200"` with `re.findall(r"\d+", ...)` and print them plus their sum via a loop.
4. Demonstrate `find` vs `index`: print `line.find("missing")` (`-1`) and catch the exception from `line.index("missing")` in a `try/except` (Day 24) or just comment it out — simpler: print both and note the difference.
5. Run `python day20_strings.py`.

Expected: token count 8-ish, `['qa@example.com']`, normalised titles, `['3', '5000', '200']`, sum `5203`, and `-1` for the missing search.

**Deliverable:** `day20_strings.py` + notes on `split()` vs `split(" ")` (the latter keeps empty strings and is usually wrong for free text).

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 20: strings — methods, slicing, f-strings, and regex basics (re.findall/fullmatch/sub, raw strings, IGNORECASE).

Task: Explain Python string handling for test-data and log parsing compared with Java/C# strings, including why split() with no separator differs from split(" "), and give one tiny runnable example with expected output. Also warn about the mutable-default/regex pitfalls that bite beginners (e.g. re.IGNORECASE, fullmatch vs match).

Output format: short prose, one code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. `line.split(" ")` vs `line.split()` on `"a  b"`? — The first gives `['a', '', 'b']`; the second gives `['a', 'b']`.
2. Which string method raises when not found, `find` or `index`? — `index` raises `ValueError`; `find` returns `-1`.
3. What does `f"{0.1+0.2:.2f}"` print? — `0.30` (rounding for display only).

### 📝 Notes to write

- Strings are immutable; `.replace()`/`.strip()` return new strings — assign the result.
- `split()` with no separator is whitespace-tolerant and drops empties; `split(" ")` does not.
- f-strings with format specs (`:.2f`, `:,`, `>10`) replace `String.Format`/`ToString("N2")`.
- `fullmatch` for validation, `search`/`findall` for extraction; always use raw strings for regex.

## Day 21 — File I/O and JSON

### 📖 Learn

Python handles files with `open(path, mode, encoding="utf-8")`: modes are `r` (read, default), `w` (write/truncate), `a` (append), `x` (exclusive create, fails if exists), plus `b` for binary and `+` for read/write. Always pass `encoding="utf-8"` — the default is platform-dependent (cp1252 on many Windows setups), which corrupts non-ASCII bug titles. The best pattern is a context manager (`with open(...) as f:`), which closes the file even if an exception occurs; that's Day 32 territory but use it from Day 21.

Reading: `f.read()` whole text, `f.readline()` one line, `f.readlines()` list of lines (keeps `\n`), or iterate `for line in f:` (memory-friendly). Writing: `f.write(text)` needs your own newline; `print(..., file=f)` adds one. `pathlib.Path` is the modern path API: `Path("data")/"bugs.json"`, `.exists()`, `.read_text(encoding="utf-8")`, `.write_text(text, encoding="utf-8")`, `.parent`.

JSON: `json.loads(text)` parses a string, `json.dumps(obj, indent=2, ensure_ascii=False)` produces text; `json.load(f)`/`json.dump(obj, f, indent=2)` work on file objects. Keys become `str`, JSON `null` → `None`, `true/false` → `True/False`, numbers stay numeric; tuples come back as lists, so round-tripping is not always type-identical. `ensure_ascii=False` keeps Unicode readable on Windows consoles. `json.load` on malformed JSON raises `json.JSONDecodeError` (a subclass of `ValueError`) — that's your "bad file" signal.

```python
import json
from pathlib import Path

path = Path("bugs.json")
bug = {"id": 101, "title": "Login fails", "severity": "High"}
path.write_text(json.dumps(bug, indent=2, ensure_ascii=False), encoding="utf-8")

data = json.loads(path.read_text(encoding="utf-8"))
print(data["severity"], type(data["id"]))
```

Java `File`/`BufferedReader` → `open()`/`with`; Jackson/Gson → `json` stdlib; C# `Newtonsoft.Json` → same. JSON is text; "pretty print" is `indent=2`.

### 🧪 Hands-on (~1.5 h)

Create a folder `data/` and `day21_json.py`:

1. Write `data/bugs.json` containing a list of three bug dicts (id, title, severity) using `json.dump(..., indent=2)`.
2. Read it back with `json.load`, print `len()`, and print the title of the item with the highest `id` using a loop (no comprehensions yet).
3. Append a fourth bug and rewrite the file.
4. Read a deliberately broken file (`data/broken.json` with a trailing comma) inside `try/except` and print `type(e).__name__` — expect `JSONDecodeError`.
5. Also write a plain text file `data/report.txt` with three lines using `print(..., file=f)` in a `with` block, then read it back line by line and print with `line.strip()`.
6. Run `python day21_json.py` from the project root so relative paths resolve.

Expected result: `3`, the max id's title, a rewritten file with four entries, `JSONDecodeError` printed, and three stripped lines. If you get `FileNotFoundError`, your working directory differs from where `data/` lives — check `Path.cwd()`.

**Deliverable:** `day21_json.py` + `data/bugs.json` + notes on `load` vs `loads` and `dump` vs `dumps`.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 21: file I/O and JSON — open modes, with/context managers, encoding, pathlib, json.load/loads/dump/dumps, JSON-to-Python type mapping, and JSONDecodeError.

Task: Explain reading/writing JSON test data files for QA, with the load vs loads and dump vs dumps distinction, and show a small example that writes a list of bugs and reads it back. Include the Windows encoding caveat and how to detect a malformed file.

Output format: short prose, one runnable code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. `json.load(f)` vs `json.loads(s)`? — File object vs string; the `s` versions take text.
2. Why specify `encoding="utf-8"`? — The default encoding is platform-dependent; explicit UTF-8 avoids mojibake on Windows.
3. What does a JSON `null` become in Python? — `None`.

### 📝 Notes to write

- `with open(...)` guarantees closure; avoid leaving files open in loops.
- `json.dump`→file, `json.dumps`→string; same for load/loads.
- JSON objects map to dicts; arrays to lists; null→None; no tuples/keys other than strings.
- Write test data as JSON (or CSV on Day 28), commit fixtures, and keep paths relative to the project root.

## Day 22 — Classes and objects (OOP basics)

### 📖 Learn

A class is a blueprint; an object is an instance. `class Bug:` defines it; `__init__` is the initialiser (Java/C# constructor) and runs when you call `Bug(...)`. Attributes go on `self`, which is the instance (Java/C# `this`), passed explicitly as the first parameter. Methods are functions defined in the class body and called as `bug.title` for data or `bug.describe()` for behaviour.

```python
class Bug:
    def __init__(self, bug_id: int, title: str, severity: str = "Medium"):
        self.bug_id = bug_id
        self.title = title
        self.severity = severity

    def describe(self) -> str:
        return f"BUG-{self.bug_id}: {self.title} ({self.severity})"

bug = Bug(101, "Login fails", "High")
print(bug.describe())
```

`__str__` controls `print(bug)`'s output (Java/C# `toString()`); `__repr__` is the developer-facing version, often shown in lists/errors. Class attributes are shared across instances; instance attributes belong to one object — confusing the two is a common bug (a mutable class-level list is shared). Properties (`@property`) give computed/read-only attributes; setters use `@name.setter`. Java/C# fields → instance attributes; `public`/`private` conventions: no underscore = public, one leading `_` = internal by convention, two (`__x`) triggers name mangling (use `_x` in practice). There are no getters/setters required — plain attributes are Pythonic; add `@property` when you need validation or computation. `dataclasses` (Day 32) removes the boilerplate.

Inheritance/polymorphism come next (Day 23); for now: one class, clear responsibilities — a `Bug` object holds data, a `BugReporter` class might hold behaviour. Keep classes small and testable; that's what makes pytest useful.

### 🧪 Hands-on (~1.5 h)

Create `day22_oop.py`:

1. Define `Bug` with `__init__(self, bug_id, title, severity="Medium")`, `describe()`, and `__str__` returning the same string.
2. Add `is_critical(self) -> bool` returning `True` when severity is `"Critical"`.
3. Create three `Bug` objects (one Critical, one Low), print each with `print(bug)` and `print(bug.describe())`, and count critical ones with a loop.
4. Show a class attribute `seen = 0` incremented in `__init__` (`Bug.seen += 1`), then print `Bug.seen` and `bug.seen` after creating two objects — explain why they agree here but would diverge if set on an instance.
5. Run `python day22_oop.py`.

Expected: three description lines, a count of `1`, and `Bug.seen` / `bug.seen` both `2`.

**Deliverable:** `day22_oop.py` + notes on `self`, `__init__`, and when a class beats a dict (behaviour vs data).

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 22: classes and objects — class vs instance, __init__, self, methods, __str__/__repr__, class vs instance attributes, properties.

Task: Explain Python classes for QA modelling (e.g. a Bug or TestResult object) compared with Java/C# classes and constructors, and show a small example with expected output. Mention when a plain dict is enough instead of a class.

Output format: short prose, one runnable code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. What is `self`? — The instance the method was called on; passed explicitly, like `this` but not implicit.
2. Difference between `__init__` and `__str__`? — `__init__` initialises state on creation; `__str__` returns the text shown by `print()`.
3. Why is a mutable class attribute dangerous? — It is shared by all instances, so one object's mutation changes the others.

### 📝 Notes to write

- `self` is explicit; omit it and you get a `TypeError` about a missing argument.
- `__init__` returns nothing (no `return value`); `__str__` returns a string or you get a `TypeError`.
- Use classes for behaviour + state together; use dicts/records for plain data (dataclasses later).
- Keep one concept per class; test classes with pytest (Day 35+).

## Day 23 — Inheritance and polymorphism

### 📖 Learn

`class CriticalBug(Bug):` inherits attributes/methods from `Bug`; override with a method of the same name. `super().__init__(...)` calls the parent initialiser — without it, the child may miss its fields. `isinstance(bug, Bug)` is True for subclasses (Java `instanceof`, C# `is`). Polymorphism: call the same method name on different objects and each behaves appropriately — that's why a loop over mixed objects works without `if type == ...` chains.

```python
class Bug:
    def __init__(self, bug_id, title, severity="Medium"):
        self.bug_id, self.title, self.severity = bug_id, title, severity

    def describe(self):
        return f"BUG-{self.bug_id}: {self.title}"

class CriticalBug(Bug):
    def __init__(self, bug_id, title):
        super().__init__(bug_id, title, "Critical")

    def describe(self):
        return f"[CRITICAL] " + super().describe()

for bug in (Bug(1, "Flaky"), CriticalBug(2, "Data loss")):
    print(bug.describe())
```

Output: `BUG-1: Flaky`, `[CRITICAL] BUG-2: Data loss`. The loop is the polymorphism: one call site, two behaviours.

`abc.ABC` + `@abstractmethod` (standard library) defines a contract a subclass must implement — closer to an interface/abstract class than to Python duck typing. Duck typing: "if it has the method, it works" — Python doesn't require a shared base. Composition (holding other objects, e.g. `Reporter(bugs=[...])`) is often preferred deep in hierarchies; favour it over deep inheritance trees. Method resolution order (MRO) decides which parent implementation wins in multiple inheritance: `Bug.__mro__` / `ClassName.mro()`; keep multiple inheritance rare. `super()` in multiple inheritance follows the MRO, not literally "the parent".

Java `extends` → class inheritance; `implements`/interface → `abc`/duck typing; `@Override` → not needed (typo'd method names silently don't override, so a test that expects the parent's behaviour may reveal it).

### 🧪 Hands-on (~1.5 h)

Create `day23_inheritance.py`:

1. Define `Bug` with `describe()` and `severity`.
2. Define `CriticalBug(Bug)` overriding `describe()` with a `[CRITICAL]` prefix and calling `super().describe()`.
3. Define `DuplicateBug(Bug)` overriding `describe()` to append `" (duplicate)"`.
4. Build a list of two `Bug`s and one `CriticalBug`, loop and print `describe()` for each — prove the override is per object.
5. Print `isinstance(CriticalBug(1, "x"), Bug)` (True) and `type(CriticalBug(1, "x")) is Bug` (False).
6. Try calling `CriticalBug.describe` on a `Bug` instance? (skip — instead print `Bug.describe.__qualname__` and `CriticalBug.describe.__qualname__` to see the override).
7. Run `python day23_inheritance.py`.

Expected: three lines with the right prefixes, `True`, `False`, and two different qualnames.

**Deliverable:** `day23_inheritance.py` + notes on `super()`, override, and when composition beats inheritance.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 23: inheritance and polymorphism — subclassing, super().__init__, overriding methods, isinstance, MRO, abc/abstractmethod, and composition vs inheritance.

Task: Explain inheritance/polymorphism for QA test hierarchies (e.g. BasePage/BaseTest or Bug/CriticalBug) compared with Java/C# extends and interfaces, with a tiny runnable example and expected output. Mention the MRO and when to prefer composition.

Output format: short prose, one runnable code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. Why call `super().__init__(...)` in a child? — To run the parent's initialiser so inherited fields are set.
2. Does `isinstance(child, Parent)` return True? — Yes; subclasses are instances of the parent.
3. Preferred alternative to a deep inheritance tree? — Composition (objects holding other objects) with a few small base classes.

### 📝 Notes to write

- Overriding without `super().__init__` leaves fields unset → `AttributeError` later.
- Typo'd override names don't error; check `__qualname__`/behaviour if a change "doesn't take".
- Use `abc.ABC`/`@abstractmethod` when you need a compile-time-ish contract; duck typing otherwise.
- Prefer composition for "has-a" relationships; inheritance for "is-a".

## Day 24 — Exception handling

### 📖 Learn

`try` / `except` / `else` / `finally`: run the risky code in `try`, handle specific errors in `except`, run `else` only if no exception occurred, and always run `finally` (cleanup, close, reset state). Catch specific exceptions, not bare `except:` — a bare catch hides `KeyboardInterrupt`, `SyntaxError` and real bugs, and in tests it can mask a genuine failure. Common ones: `ValueError` (bad literal/conversion), `TypeError` (wrong type), `KeyError`/`IndexError` (missing key/index), `FileNotFoundError`/`PermissionError`, `json.JSONDecodeError`, `requests` exceptions later (`requests.ConnectionError`, `requests.Timeout`, and the umbrella `requests.RequestException`).

`raise` re-raises or signals failure: `raise ValueError(f"total must be > 0, got {total}")`. Custom exceptions: `class BugDataError(Exception): pass` — useful for helpers that should be clearly wrong at a specific layer. `e` (or `as exc`) gives the object; `str(exc)` is the message; `exc.args` holds args. `traceback.format_exc()` / `logging.exception(...)` preserves the stack for logs. In pytest, you usually don't catch — you assert that a call raises (`pytest.raises`, Day 36). But library helpers, parsers and retry loops need handling.

Java/C# mapping: `try/catch` → `try/except`, `throw` → `raise`, custom exception classes → subclass `Exception`, `finally` → `finally` (same), checked exceptions → not enforced; Python won't make you handle them, so document them.

```python
def pass_rate(passed: int, total: int) -> float:
    if total <= 0:
        raise ValueError(f"total must be > 0, got {total}")
    return passed / total * 100

try:
    print(pass_rate(1, 0))
except ValueError as exc:
    print("caught:", exc)
finally:
    print("done")
```

Never swallow exceptions in test helpers without recording them — a `pass` turns a real failure into a silent flake. Retry logic should be explicit (count, delay, which exceptions) and bounded.

### 🧪 Hands-on (~1.5 h)

Create `day24_exceptions.py`:

1. Define `parse_severity(text)` that maps `"high"`→`"High"`, `"low"`→`"Low"`, else raises `ValueError(f"unknown severity: {text}")`.
2. Loop over `["High", "low", "critical"]`, calling it inside `try/except ValueError as exc` and printing either the normalised value or `ERROR: {exc}`.
3. Write a `safe_load(path)` that returns `None` on `FileNotFoundError` and re-raises other errors (`raise` bare) — demonstrate with a missing file and a directory path.
4. Demonstrate `finally` with a fake resource: open a real file, close it in `finally`, and print `f.closed` (True after).
5. Run `python day24_exceptions.py`, then intentionally comment out the `except` for one call and observe the traceback (then restore it).
6. Run `python day24_exceptions.py` and confirm no unhandled traceback remains in the final version.

Expected: normalised values for the first two, `ERROR: unknown severity: critical`, `None` for the missing file, and `closed=True`.

**Deliverable:** `day24_exceptions.py` + a note on which exceptions your test helpers should catch vs let propagate.

### 🤖 AI Prompt

```
You are a senior Python engineer and QA coach.

Context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile testing. This is Day 24: exception handling — try/except/else/finally, specific vs bare except, raise, custom exceptions, and when to catch vs let errors propagate in test helpers.

Task: Explain Python exception handling compared with Java/C# try/catch and throw, including why bare except is dangerous in tests, and show a small example with expected output. Include one custom exception and one retry/timeout pattern sketch.

Output format: short prose, one runnable code block with expected output, then 3 quiz questions with answers. Keep it under 300 words.

Ask me clarifying questions first if anything is ambiguous; otherwise start teaching.
```

### ✅ Self-check

1. Why avoid a bare `except:`? — It swallows everything, including `KeyboardInterrupt` and programming errors, hiding real failures.
2. What runs whether or not an exception occurs? — The `finally` block.
3. How do you re-raise the current exception? — Bare `raise`.

### 📝 Notes to write

- Catch the narrowest exception that makes sense; let programming errors surface.
- `else` runs only on success — useful to keep `try` small.
- Custom exceptions make helper failures explicit and testable.
- In pytest, prefer `pytest.raises` over manual try/except assertions (Day 36).

---

# 📅 DAY 25 — Modules and Packages

## 📖 Learn

Modules are single `.py` files; packages are folders with `__init__.py`. Use `import`, `from...import`, `as`. The `__name__ == "__main__"` guard lets a file be both importable and runnable.

Java/C# mapping: `package`/`namespace` → folder; `import` → `import`/`using`; classpath → `sys.path`/PYTHONPATH.

## 🧪 Hands-on

1. Create `utils.py` with `add(a, b)` and a `__main__` guard that runs a demo.
2. Create `main.py` that imports `utils` and calls `add`.
3. Run both: `python utils.py` and `python main.py`.
4. Create a package `qa/` with `__init__.py` and `helpers.py`; import from it.

**Correct result:** both run; package import works.

## 🤖 AI Prompt

```
You are a Python tutor mentoring a Java/C# developer.

Explain modules and packages in ~200 words: import/from...import/as, __name__=="__main__" guard, __init__.py, package structure. Include a table: Java/C# (package/import) | Python. Then give me an exercise: create utils.py with add(), main.py importing it, a __main__ guard, and a qa/ package. Provide the file contents skeleton and expected output, not the full implementation.
```

## ✅ Self-check

1. What does `__name__ == "__main__"` guard? *(Runs only when executed directly, not imported)*
2. Why `__init__.py`? *(Marks folder as a package)*
3. Difference `import x` vs `from x import y`? *(Module vs specific name)*

## 📝 Notes to write

- My module/package structure:
- Guard behavior:
- Import style I prefer:

---

# 📅 DAY 26 — List Comprehensions and Generators

## 📖 Learn

List comprehensions: `[expr for x in iterable if cond]` — concise, readable. Generator expressions: `(expr for x in iterable)` — lazy, memory-efficient. `yield` creates generator functions.

Java/C# mapping: LINQ `Select/Where` → comprehensions; `IEnumerable` lazy → generators; `yield return` → `yield`.

## 🧪 Hands-on

1. Create a list of squares 0–9 via comprehension.
2. Filter evens from 0–19 via comprehension.
3. Create a generator of squares; print type and iterate.
4. Compare memory: `sys.getsizeof` on list vs generator for 1M items.

**Correct result:** comprehension list has 10 items; generator is lazy; memory difference visible.

## 🤖 AI Prompt

```
You are a Python tutor mentoring a Java/C# developer.

Explain list comprehensions and generators in ~200 words: [expr for x in iterable if cond], generator expressions, yield, lazy evaluation, memory differences. Include a table: Java/C# (LINQ/yield) | Python. Then give me an exercise: create squares list via comprehension, filter evens, create a generator, and compare memory with sys.getsizeof for 1M items. Provide expected output, not the full script.
```

## ✅ Self-check

1. When to use a generator? *(Large/infinite data, memory efficiency)*
2. Difference list comp vs generator expr? *(Brackets vs parentheses; eager vs lazy)*
3. What does `yield` do? *(Pauses function, returns value, resumes on next() call)*

## 📝 Notes to write

- My comprehensions:
- Generator experiment:
- Memory comparison:

---

# 📅 DAY 27 — Decorators and Context Managers

## 📖 Learn

Decorators: functions that wrap other functions to add behavior (`@decorator`). Context managers: `with` statement for setup/teardown (file handling, DB connections). `__enter__`/`__exit__` or `@contextmanager`.

Java/C# mapping: AOP/attributes → decorators; `IDisposable`/`using` → context managers; `try/finally` → `with`.

## 🧪 Hands-on

1. Write a `@log_test` decorator that prints "Running X" and "Done: result".
2. Apply it to a test function.
3. Write a context manager that opens/closes a file (or use `@contextmanager`).
4. Use `with` to read a file.

**Correct result:** decorator logs; context manager cleans up.

## 🤖 AI Prompt

```
You are a Python tutor mentoring a Java/C# developer.

Explain decorators and context managers in ~200 words: decorator syntax (@), wrapping functions, functools.wraps, context managers (__enter__/__exit__), with statement, contextlib. Include a table: Java/C# (AOP/IDisposable) | Python. Then give me an exercise: write a @log_test decorator that prints "Running X" and "Done: result", and a context manager that opens/closes a file. Provide expected output, not the full script.
```

## ✅ Self-check

1. What does `@` syntax do? *(Wraps the function below it)*
2. Why use `functools.wraps`? *(Preserves original function metadata)*
3. What does `with` guarantee? *(Cleanup runs even on exception)*

## 📝 Notes to write

- My decorator:
- My context manager:
- When I'd use each:

---

# 📅 DAY 28 — Type Hints and Dataclasses

## 📖 Learn

Type hints: annotations like `def f(x: int) -> str:`. Not enforced at runtime but used by IDEs and `mypy`. Dataclasses: `@dataclass` auto-generates `__init__`, `__repr__`, `__eq__`.

Java/C# mapping: explicit types → hints; POJO/record → dataclass; `record` (C# 9+) → dataclass.

## 🧪 Hands-on

1. Create a `@dataclass TestResult` with name, status, duration.
2. Annotate a function with types (`List[str]`, `Optional[int]`).
3. Run `mypy` on the file; fix any errors.
4. Print a dataclass instance (shows auto `__repr__`).

**Correct result:** mypy passes; dataclass prints nicely.

## 🤖 AI Prompt

```
You are a Python tutor mentoring a Java/C# developer.

Explain type hints and dataclasses in ~200 words: annotations (int, str, List, Optional), dataclass decorator, field defaults, __repr__/__eq__ auto-generated, mypy basics. Include a table: Java/C# | Python. Then give me an exercise: create a @dataclass TestResult with name, status, duration; annotate a function with types; run mypy. Provide expected output, not the full script.
```

## ✅ Self-check

1. Are type hints enforced at runtime? *(No — static analysis only)*
2. What does `@dataclass` generate? *(\_\_init\_\_, \_\_repr\_\_, \_\_eq\_\_)*
3. Why use mypy? *(Catch type errors before runtime)*

## 📝 Notes to write

- My dataclass:
- mypy results:
- Type hint patterns I'll use:

---

# 📅 DAY 29 — requests Library (REST APIs)

## 📖 Learn

`requests` is the standard HTTP library. Methods: `get`, `post`, `put`, `delete`, `patch`. Response: `status_code`, `json()`, `text`, `headers`, `raise_for_status()`. Pass data via `params`, `json=`, `data=`, `headers=`. Use `timeout=`.

Java/C# mapping: `HttpClient`/`RestTemplate` → `requests`; `response.getBody()` → `resp.json()`.

## 🧪 Hands-on

1. GET a user from JSONPlaceholder; assert status 200; print name.
2. POST a new user; assert 201; print id.
3. Add `timeout=5` and `raise_for_status()`.
4. Handle a 404 gracefully.

**Correct result:** 2 successful calls; 404 handled.

## 🤖 AI Prompt

```
You are a Python tutor mentoring a Java/C# developer.

Explain the requests library in ~200 words: GET/POST/PUT/DELETE, Response (status_code, json(), text, headers), params, json=, headers, timeout, error handling. Include a table: Java/C# (HttpClient) | Python (requests). Then give me an exercise: GET a user from JSONPlaceholder, assert status 200, print name; POST a user, assert 201. Provide expected output, not the full script.
```

## ✅ Self-check

1. How to get JSON body? *(resp.json())*
2. What does `raise_for_status()` do? *(Raises HTTPError on 4xx/5xx)*
3. Why set timeout? *(Avoid hanging forever)*

## 📝 Notes to write

- My GET/POST code:
- Error handling approach:
- Timeout value I'll use:

---

# 📅 DAY 30 — Git Basics

## 📖 Learn

Git: distributed version control. Key commands: `init`, `clone`, `status`, `add`, `commit`, `push`, `pull`, `branch`, `checkout`, `merge`, `log`, `diff`. `.gitignore` excludes files. Branches enable parallel work; PRs enable review.

Java/C# mapping: same Git; Maven/Gradle project structure → same.

## 🧪 Hands-on

1. `git init` in a new folder.
2. Add files, `git add .`, `git commit -m "initial"`.
3. Create branch `feature-tests`, switch, make a commit.
4. Push to GitHub (create remote first).
5. Open a PR.

**Correct result:** repo on GitHub with main + feature branch.

## 🤖 AI Prompt

```
You are a Git tutor mentoring a Java/C# developer.

Explain Git basics in ~200 words: init, clone, status, add, commit, push, pull, branch, checkout, merge, log, diff. Include a table: Concept | Command | Note. Then give me an exercise: init a repo, add files, commit, create a feature branch, push to remote. Provide the exact command sequence and expected output, not a tutorial.
```

## ✅ Self-check

1. Difference `git fetch` vs `git pull`? *(fetch downloads; pull = fetch + merge)*
2. How to create and switch branch? *(git checkout -b name or git switch -c name)*
3. What is `.gitignore` for? *(Exclude files from tracking)*

## 📝 Notes to write

- My Git workflow:
- Branch naming convention:
- First PR I opened:

---

# 📅 DAY 31 — Virtual Environments and pip

## 📖 Learn

`venv` creates isolated Python environments. `pip` installs packages. `requirements.txt` pins dependencies. Always use venv per project; never install globally for project work.

Java/C# mapping: Maven/Gradle dependencies → pip; `pom.xml`/`build.gradle` → `requirements.txt`; JDK version → Python version.

## 🧪 Hands-on

1. `python -m venv venv`
2. Activate: Windows `venv\Scripts\activate`; macOS/Linux `source venv/bin/activate`.
3. `pip install pytest playwright`
4. `pip freeze > requirements.txt`
5. Delete venv, recreate, `pip install -r requirements.txt`.

**Correct result:** clean reproducible install.

## 🤖 AI Prompt

```
You are a Python tooling tutor mentoring a Java/C# developer.

Explain venv and pip in ~200 words: python -m venv, activation (Windows/macOS), pip install, requirements.txt, pip freeze, pip install -r. Include a table: Java/C# (Maven/Gradle/NuGet) | Python. Then give me an exercise: create venv, install pytest+playwright, freeze to requirements.txt, recreate venv from requirements. Provide exact commands and expected output, not a tutorial.
```

## ✅ Self-check

1. Why use venv? *(Isolate dependencies per project)*
2. How to recreate env? *(pip install -r requirements.txt)*
3. Windows activation command? *(venv\Scripts\activate)*

## 📝 Notes to write

- My venv setup:
- requirements.txt contents:
- Reproducibility verified:

---

# 📅 DAY 32 — pytest Basics

## 📖 Learn

pytest is the standard Python test runner. Test files: `test_*.py` or `*_test.py`. Test functions: `test_*`. Assertions: plain `assert`. Run: `pytest`, `pytest -v`, `pytest -k "keyword"`, `pytest -x` (stop on first failure). Markers: `@pytest.mark.skip`, `slow`, custom.

Java/C# mapping: JUnit/TestNG → pytest; `@Test` → `test_` prefix; `assertEquals` → `assert`.

## 🧪 Hands-on

1. Create `test_math.py` with 3 tests: addition, string upper, list append.
2. Run `pytest -v`.
3. Run `pytest -k "add"` to filter.
4. Add a failing test; run with `-x`.

**Correct result:** 3 pass; filter works; `-x` stops early.

## 🤖 AI Prompt

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest basics in ~200 words: test file naming (test_*.py / *_test.py), test function naming (test_*), assert statement, running (pytest -v, -k, -x), markers. Include a table: JUnit/TestNG | pytest. Then give me an exercise: write 3 tests (addition, string upper, list append) in test_math.py and run with -v. Provide expected output, not the full script.
```

## ✅ Self-check

1. Test file naming rule? *(Must start with test_ or end with _test.py)*
2. How to run only matching tests? *(pytest -k "keyword")*
3. Assertion syntax? *(assert condition)*

## 📝 Notes to write

- My 3 tests:
- pytest -v output:
- Filter experiment:

---

# 📅 DAY 33 — pytest Fixtures

## 📖 Learn

Fixtures provide setup/teardown for tests. `@pytest.fixture` functions; use `yield` to split setup/teardown. Scopes: function (default), class, module, session. `conftest.py` shares fixtures across files. `autouse=True` for automatic fixtures.

Java/C# mapping: `@BeforeEach`/`@AfterEach` → fixture with yield; `@BeforeAll` → session scope.

## 🧪 Hands-on

1. Write a fixture returning a sample user dict.
2. Use it in 2 tests.
3. Write a fixture with teardown (print cleanup) using yield.
4. Put a shared fixture in `conftest.py`.

**Correct result:** tests pass; teardown runs.

## 🤖 AI Prompt

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest fixtures in ~200 words: @pytest.fixture, setup/teardown via yield, scopes (function/class/module/session), conftest.py, autouse. Include a table: JUnit @BeforeEach/@AfterEach | pytest fixture. Then give me an exercise: write a fixture that returns a sample user dict, use it in 2 tests, and a fixture with teardown that prints cleanup. Provide expected output, not the full script.
```

## ✅ Self-check

1. How does teardown work in a fixture? *(Code after yield runs after test)*
2. What is conftest.py? *(Shared fixtures/config for a directory)*
3. Scopes available? *(function, class, module, session)*

## 📝 Notes to write

- My fixtures:
- conftest.py usage:
- Scope I used:

---

# 📅 DAY 34 — pytest Parametrize

## 📖 Learn

`@pytest.mark.parametrize` runs a test with multiple inputs. Supports multiple params, `ids` for readable names, `indirect` for fixtures, and combining. Reduces duplication (DRY).

Java/C# mapping: TestNG `@DataProvider` / JUnit `@ParameterizedTest` → parametrize.

## 🧪 Hands-on

1. Parametrize `test_add(a, b, expected)` with 5 cases including negatives.
2. Add `ids=["positive", "negative", ...]`.
3. Parametrize with a string and expected bool (e.g. email validation).
4. Run and verify 5 passed.

**Correct result:** 5 test cases pass with clear names.

## 🤖 AI Prompt

```
You are a pytest tutor mentoring a Java/C# developer.

Explain pytest parametrize in ~200 words: @pytest.mark.parametrize, multiple params, ids, indirect, combining with fixtures. Include a table: TestNG @DataProvider | pytest parametrize. Then give me an exercise: parametrize a test_add(a,b,expected) with 5 cases including negatives, and a parametrized test with ids. Provide expected output (5 passed), not the full script.
```

## ✅ Self-check

1. Benefit of parametrize? *(DRY — one test, many inputs)*
2. What does `ids` do? *(Readable test names in output)*
3. Can you combine parametrize with fixtures? *(Yes, via indirect=True)*

## 📝 Notes to write

- My parametrized tests:
- ids I used:
- Cases covered:

---

# 📅 DAY 35 — Java/C# to Python Cheat Sheet

## 📖 Learn

A side-by-side reference for developers switching from Java/C# to Python. Covers: class declaration, methods, collections, exceptions, loops, strings, null/None, equality, imports, access modifiers, properties.

## 🧪 Hands-on

1. Create `cheatsheet.md` with a table: Concept | Java/C# | Python.
2. Include at least 15 rows.
3. Write a small class in both Java and Python from memory; compare.
4. Note 3 "gotchas" (e.g. `==` vs `is`, mutable default args, late binding in closures).

**Correct result:** cheat sheet saved; class comparison done.

## 🤖 AI Prompt

```
You are a programming tutor mentoring a Java/C# developer learning Python.

Create a comprehensive cheat sheet in ~300 words: side-by-side for class declaration, method, list/array, dict/map, exception handling, loops, string interpolation, null/None, boolean, equality (== vs is), imports, access modifiers. Format as a markdown table: Concept | Java/C# | Python. Then give me a mini exercise: write a small class in both Java and Python from memory and compare.
```

## ✅ Self-check

1. `==` vs `is` in Python? *(== compares values; is compares identity)*
2. Mutable default arg gotcha? *(Default evaluated once at function definition)*
3. Access modifiers in Python? *(Convention: _protected, __private via name mangling)*

## 📝 Notes to write

- My cheat sheet:
- 3 gotchas I noted:
- Class comparison:

---

# 📅 DAY 36 — Mini Project: CSV to JSON Converter

## 📖 Learn

Build a CLI tool combining file I/O, JSON, argparse, and error handling. This integrates Days 15–35 skills into a real deliverable.

## 🧪 Hands-on

Build `converter.py`:
- Args: `input.csv`, `output.json`, optional `--filter column=value`
- Read CSV with `csv.DictReader`
- Optionally filter rows
- Write JSON with `json.dump(indent=2)`
- Handle: missing file, empty CSV, invalid filter

Test with a sample 10-row CSV.

**Correct result:** tool runs, filters, outputs valid JSON, handles errors.

## 🤖 AI Prompt

```
You are a Python coding mentor mentoring a Java/C# developer.

Help me build a CLI tool: python converter.py input.csv output.json that reads CSV, optionally filters by a column value, and writes JSON. Include: argparse for args, csv module, json module, error handling for missing files, --filter column=value. Provide a code skeleton (functions + main guard), the expected CLI usage, and 3 test cases. Do not write the full implementation.
```

## ✅ Self-check

1. Why use `csv.DictReader`? *(Maps columns to dict keys)*
2. How to handle missing file? *(try/except FileNotFoundError)*
3. What makes a good CLI? *(Clear args, help text, error messages)*

## 📝 Notes to write

- My tool code:
- Test cases:
- Improvements:

---

# 📅 DAY 37 — Mini Project: API Data Fetcher

## 📖 Learn

Build a tool that fetches data from an API, filters, and saves to CSV. Integrates `requests`, error handling, and file I/O.

## 🧪 Hands-on

Build `fetcher.py`:
- Fetch users from JSONPlaceholder
- Filter by city (CLI arg)
- Save to CSV
- Handle: network errors, HTTP errors, empty results, timeout
- Add logging

Test with city="Gwenborough" (should return 1 user).

**Correct result:** fetches, filters, saves CSV, handles errors.

## 🤖 AI Prompt

```
You are a Python coding mentor mentoring a Java/C# developer.

Help me build an API data fetcher: fetch users from JSONPlaceholder, filter by city, save to CSV, with error handling (network, HTTP status, empty results) and logging. Include: requests with timeout, retry on 5xx, CSV writing, CLI args. Provide a code skeleton and 3 test scenarios. Do not write the full implementation.
```

## ✅ Self-check

1. Why set timeout on requests? *(Avoid hanging)*
2. How to retry on 5xx? *(Loop with backoff or urllib3 Retry)*
3. What to log? *(URL, status, count, errors)*

## 📝 Notes to write

- My fetcher code:
- Test results:
- Error handling approach:

---

# 📅 DAY 38 — Code Quality: Linting and Formatting

## 📖 Learn

Tools: `black` (formatter), `ruff` (linter+formatter, fast), `flake8` (linter), `mypy` (type checker), `pre-commit` (git hooks). Run in CI to enforce standards.

Java/C# mapping: Checkstyle/SpotBugs → ruff/flake8; `dotnet format` → black; Roslyn analyzers → mypy.

## 🧪 Hands-on

1. `pip install black ruff mypy`
2. Write a messy script; run `black` to format.
3. Run `ruff check`; fix issues.
4. Run `mypy`; add type hints to fix errors.
5. Set up `pre-commit` hook.

**Correct result:** clean, formatted, type-checked code.

## 🤖 AI Prompt

```
You are a Python tooling tutor mentoring a Java/C# developer.

Explain Python code quality tools in ~200 words: black (formatter), ruff (linter+formatter), flake8 (linter), mypy (type checker), pre-commit hooks. Include a table: Tool | Purpose | Command. Then give me an exercise: install black+ruff, format a messy script, run ruff check, fix issues. Provide exact commands and expected output, not a tutorial.
```

## ✅ Self-check

1. What does `black` do? *(Auto-formats code, opinionated)*
2. `ruff` vs `flake8`? *(ruff is faster, covers more rules)*
3. Why pre-commit hooks? *(Catch issues before commit)*

## 📝 Notes to write

- Tools I installed:
- Before/after example:
- pre-commit config:

---

# 📅 DAY 39 — Debugging

## 📖 Learn

Debugging techniques: print statements, `breakpoint()` (enters pdb), VS Code debugger (launch config, breakpoints, watch, call stack), `logging` module (levels, handlers). Common pitfalls: mutable defaults, late binding, shadowing.

Java/C# mapping: IDE debugger (Visual Studio/IntelliJ) → VS Code + pdb; `Console.WriteLine` → `print`/`logging`.

## 🧪 Hands-on

1. Use `breakpoint()` in a script; step through with `n`, `s`, `c`, `p variable`.
2. Configure VS Code `launch.json` for Python.
3. Add `logging` with DEBUG level to a script.
4. Debug a bug caused by mutable default argument.

**Correct result:** pdb session works; VS Code debugger runs; logging shows debug info.

## 🤖 AI Prompt

```
You are a Python debugging tutor mentoring a Java/C# developer.

Explain debugging in ~200 words: print debugging, breakpoint() (pdb), VS Code debugger (launch config, breakpoints, watch), logging module, and common pitfalls. Include a table: Java/C# (IDE debugger) | Python. Then give me an exercise: use breakpoint() in a script, step through with pdb, and configure VS Code launch.json. Provide commands and expected behavior, not a full tutorial.
```

## ✅ Self-check

1. pdb commands: `n`, `s`, `c`, `p`? *(next, step, continue, print)*
2. Why use logging over print? *(Levels, handlers, production-ready)*
3. One common pitfall? *(Mutable default args)*

## 📝 Notes to write

- pdb session notes:
- VS Code launch.json:
- Logging setup:

---

# 📅 DAY 40 — Reading Open-Source Test Code

## 📖 Learn

Reading others' code accelerates learning. Focus on: project structure, conftest.py, page objects, test patterns, fixtures, parametrize usage, assertions. Take notes on patterns you want to adopt.

## 🧪 Hands-on

1. Clone `microsoft/playwright-python` (or a popular pytest project).
2. Read 2 test files in `tests/`.
3. Note 5 patterns: POM, fixtures, conftest, parametrize, assertions.
4. Write a 1-page summary of what you learned.

**Correct result:** 5 patterns documented with examples.

## 🤖 AI Prompt

```
You are a QA mentor mentoring a Java/C# developer learning Python.

Explain how to read open-source test code effectively in ~200 words: where to look (conftest, pages, tests), patterns (POM, fixtures, parametrize), and note-taking. Then give me an exercise: clone microsoft/playwright-python (or a popular pytest project), read 2 test files, and note 5 patterns (POM, fixtures, conftest, parametrize, assertions). Provide a checklist for reading, not a tutorial.
```

## ✅ Self-check

1. Where to start reading? *(README, then conftest, then one test file)*
2. What patterns to look for? *(POM, fixtures, parametrize, assertions)*
3. Why read open-source? *(Learn idioms and patterns from experts)*

## 📝 Notes to write

- Repo I read:
- 5 patterns found:
- What I'll adopt:

---

# 📅 DAY 41 — Review Week

## 📖 Learn

Review week: consolidate Phase 1. Re-solve exercises without notes, refactor mini projects, improve docs/tests. Self-assessment rubric (1–5) for: syntax, OOP, pytest, Git, debugging.

## 🧪 Hands-on

1. Re-solve 5 earlier exercises without notes.
2. Refactor CSV converter and API fetcher: improve naming, add type hints, add tests.
3. Run black + ruff + mypy; fix all issues.
4. Self-assess (1–5) on: syntax, OOP, pytest, Git, debugging.

**Correct result:** clean code, all tests pass, self-assessment documented.

## 🤖 AI Prompt

```
You are a Python/QA review coach mentoring a Java/C# developer.

Plan a review week (Day 41) in ~200 words: re-solve 5 earlier exercises without notes, refactor mini projects (CSV converter, API fetcher), improve naming/docs/tests. Include a checklist: what to verify (tests pass, lint clean, type hints, README). Then give me a 5-day mini plan and a self-assessment rubric (1–5) for: syntax, OOP, pytest, Git, debugging.
```

## ✅ Self-check

1. What to verify in review? *(Tests pass, lint clean, type hints, README)*
2. Why re-solve without notes? *(Active recall)*
3. Self-assessment areas? *(Syntax, OOP, pytest, Git, debugging)*

## 📝 Notes to write

- Exercises re-solved:
- Refactoring improvements:
- Self-assessment scores:

---

# 📅 DAY 42 — Phase 1 Assessment

## 🧪 Hands-on

Self-quiz (25 questions) on Python fundamentals. Score: <70% revisit; 70–85% okay; >85% solid. Milestone: can write a Python script that reads data, processes it, and writes output — and explain how it maps to Java/C#.

## 🤖 AI Prompt

```
You are a Phase 1 examiner. I know basic Java and C# and some manual QA; I'm learning Python.

Ask me 25 questions one at a time on Python fundamentals (syntax, types, control flow, functions, collections, strings, files/JSON, OOP, exceptions, modules, comprehensions, decorators, type hints, requests, Git, venv, pytest basics/fixtures/parametrize). Give brief feedback after each; at the end give a score and a personalized study list. Start with question 1.
```

## ✅ Milestone

✅ You can write a Python script that reads data, processes it, and writes output — and explain how it maps to Java/C#.

---

## 📌 Phase 1 Key Takeaways

- Python syntax is lighter than Java/C# but concepts are the same (OOP, exceptions, collections)
- `pytest` is the standard test runner — learn fixtures and parametrize well
- Always use `venv` + `requirements.txt`
- Use `black`/`ruff` for code quality
- Your Java/C# OOP knowledge is a superpower — leverage it
- Type hints + mypy catch errors early
- Debug with `breakpoint()` and VS Code

---
*Next: [Phase 2 — Test Frameworks](../phase-2-frameworks.md)*
