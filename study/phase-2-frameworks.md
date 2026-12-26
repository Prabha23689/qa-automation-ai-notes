# Phase 2 — Test Frameworks: Web + API + Mobile (Days 43–84)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web, API, and mobile.
> **Daily time:** ~1.5–2 hrs weekdays, 3 hrs weekends (the mini projects span days).
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.
> **Stack assumption:** Python 3.11+, pytest 8, pytest-playwright, requests, jsonschema, Appium 2, Allure, GitHub Actions.

**Phase goal:** build one maintainable suite that drives a real web app, a real API, and a real mobile app — with reliable waits, clean page objects, evidence on failure, and a CI job that runs it on every push.

---

## Day 43 — Playwright Setup and First Test

### 📖 Learn
Playwright (Microsoft) is browser automation with first-class test support for Python, Node/TypeScript, Java and .NET. In Python you normally use `sync_api` (simple, sequential) or `async_api` (concurrent pages and futures). One API drives Chromium, Firefox and WebKit, so the same test can run on several engines (`--browser firefox`). The big shift versus Selenium: every action waits for the element to be *actionable* (visible, stable, enabled, receives events) before acting, and assertions retry for a timeout. `pytest-playwright` adds Playwright to pytest with `page`, `context` and `browser` fixtures plus flags (`--browser`, `--headed`, `--tracing`, `--video`, `--screenshot`), so you don't hand-manage browser lifecycle. Mapping: Selenium `webdriver.Chrome()` and driver helpers → Playwright's browser/context/page; JUnit 5/TestNG annotations → pytest fixtures and markers; Maven dependencies → `requirements.txt` plus `playwright install` (browsers are a separate download).

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install pytest pytest-playwright
playwright install          # downloads Chromium, Firefox, WebKit
playwright --version
```

### 🧪 Hands-on
1. Create `qa-playwright-lab`, make a venv, install the tools above.
2. Create `tests/test_first.py`:

```python
from playwright.sync_api import expect

def test_saucedemo_loads(page):
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("SauceDemo")
    expect(page.locator("#user-name")).to_be_visible()
```

3. Run `pytest -q` (should be `1 passed in ~2s`), then `pytest --headed -q` to watch it, then `pytest --browser firefox -q` (browsers were downloaded in step 1).

**Correct result:** one passed test. No explicit sleeps were needed — the assertion retries up to ~5 s. `playwright install` is a one-time step per machine; it is *not* covered by `pip install`. If you get `Timeout waiting for title`, the page never loaded: check the URL, your network, and whether a proxy blocks it.

### 🤖 AI Prompt
```
You are a senior QA automation engineer mentoring a manual QA engineer who is moving to Python.

I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright setup and a first test in ~200 words — venv, pip installs, `playwright install`, the pytest-playwright fixtures, and why auto-waiting matters compared with Selenium's explicit waits. Map each idea to Java/C# (JUnit/TestNG, Maven, Selenium). Then give the exact files and commands for a first passing test on SauceDemo, and show a realistic failure message plus how to read it. Format: short sections, one code block, a 3-step checklist.
Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Why is `playwright install` needed after `pip install playwright`? → Browsers (and their OS deps) are separate binaries; the pip package only contains the driver/client.
2. What does headless mean, and why is it the CI default? → Browser runs without a visible window: faster, lighter, no screen/GPU. You switch to `--headed` while debugging.
3. Why did no explicit wait appear in the test? → Playwright's actionability checks plus assertion auto-retry replace most `time.sleep()` calls.

### 📝 Notes to write
- Which browsers I installed and how to list them (`playwright install --list`)
- Headless vs headed, and when I'd use each
- The difference between `pip install playwright` and `pytest-playwright`

---

## Day 44 — Locators: CSS, XPath, Role, Text

### 📖 Learn
A locator is a query for elements; Playwright resolves it strictly (zero or many matches — two matches in a strict action is an error, so use `.first`/`.nth()` deliberately). Preference order: `get_by_role` (what a user perceives, survives redesigns), `get_by_label`/`get_by_placeholder`/`get_by_text`/`get_by_test_id`, then CSS, then XPath as a last resort. CSS is fast and precise but couples to structure/IDs; XPath handles text/axis queries (`//button[text()='Login']`) but is slower, verbose, and XPath 1.0 lacks modern functions. `get_by_role("button", name="Submit")` maps to accessibility — good for accessibility testing too. Locators are lazy: nothing is resolved until an action/assertion, so you can build one and use it later. `get_by_test_id` uses `data-testid` (configure `test_id_attribute`). Chain/filter with `.filter(has_text=...)`, `.locator("css=...")` inside a parent, and `.first`/`.nth(n)`/`.last`.

```python
page.get_by_role("button", name="Login").click()
page.get_by_label("Email").fill("a@b.com")
page.get_by_test_id("cart-badge").inner_text()
page.locator("#username").fill("u")          # CSS
page.locator("//button[normalize-space()='Login']").click()   # XPath, last resort
```

### 🧪 Hands-on
On `https://www.saucedemo.com/`, write `tests/test_locators.py` with three tests: (1) login with `get_by_label`/placeholder locators, (2) assert the page has exactly one `button#login-button` using `expect(...).to_have_count(1)`, (3) intentionally use `page.locator("input")` in a strict action to see the strict-mode violation, then fix it with `.first`. Run each with `-q`; run the broken one separately to read the error.

**Correct result:** 2 passed, 1 failed with a strict-mode violation message naming both matches — then 3 passed after the fix. Note in your notes which locator you chose *and why* (role vs CSS).

### 🤖 AI Prompt
```
You are a QA automation coach. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright locators — role, label, placeholder, text, test id, CSS and XPath — with a preference order and the reason for it, strict mode, `.first`/`.nth()`/`.filter()`, and why XPath is a last resort. Include a small table: Locator | Best for | Fragility. Then give me a 3-test exercise on SauceDemo (one role-based, one CSS, one XPath) and explain what a strict-mode violation looks like. Format: concise sections plus a short code block. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Which locator do you prefer and why? → Role/accessibility-first: it reflects what users see and is more stable across markup changes.
2. What is strict mode? → An action or assertion must resolve to exactly one element; otherwise Playwright fails instead of guessing.
3. Why avoid XPath when possible? → Couples to structure/text, slower, and harder to read; use it for text/axis needs CSS can't express cleanly.

### 📝 Notes to write
- Your preferred locator strategy and the trade-offs
- Strict mode: what error it gives and how you fixed it
- One XPath you'd keep and one you'd never write again

---

## Day 45 — Actions: click, fill, select, hover, drag

### 📖 Learn
Actions are intent-based, not keystroke-based. `fill()` sets a value instantly (clears then types) — good for inputs, no per-key events. `type()`/`press_sequentially()` emulate typing key by key (needed for CAPTCHA-like widgets, masked inputs, or apps that listen to key events). `click()` scrolls into view and checks actionability; `dblclick()`, `right_click()` for context menus; `check()`/`uncheck()` for checkboxes/radios (don't click labels unless the app needs it). `select_option()` handles `<select>` by value/label/index; for custom dropdowns you click the trigger then the option. `hover()` reveals CSS-only menus/popovers; wait for the visible target before acting. `drag_and_drop(source, target)` or `drag_to()` for reorder UIs; file uploads via `set_input_files()`. `press("Enter")`/`keyboard` for shortcuts. Everything waits for actionability; if an element is covered, Playwright retries until it isn't (or times out) — which is why "element not clickable" often means an overlay, not a bad selector.

```python
page.get_by_label("Password").fill("secret_sauce")
page.locator("#login-button").click()
page.locator("#select-item").select_option(value="flex-ci-user")
page.locator("#menu").hover()
expect(page.get_by_text("My Account")).to_be_visible()
page.locator("#drag-src").drag_to(page.locator("#drag-dst"))
```

### 🧪 Hands-on
Build `tests/test_actions.py` against SauceDemo: log in, add two items to the cart via the product list, open the cart, assert the badge count is 2 with `to_have_text("2")`, then test a dropdown or hover menu if you can find one, plus one drag/drop or file-upload attempt on a practice page (e.g. a local HTML file you write with a file input). Record which actions needed extra waiting and why.

**Correct result:** cart badge shows 2, no `sleep()` anywhere, and your notes explain each action's actionability requirement (visible, stable, enabled, enabled events).

### 🤖 AI Prompt
```
You are a hands-on QA automation tutor. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright actions — click variants, fill vs type/press_sequentially, check/uncheck, select_option, hover, drag_and_drop, set_input_files, keyboard — in ~200 words, with a table: Action | Use when | Pitfall. Then give me a concrete exercise on SauceDemo (login, add 2 items, assert cart badge) plus one hover-menu or drag/drop or upload step, and tell me what a correct run looks like and what common failures mean. Include a short code block. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. `fill()` vs `press_sequentially()`? → `fill` sets the value in one shot; sequential typing fires key events per key for apps that need them.
2. What does "element is not clickable" usually mean? → An overlay/inactive/disabled state or the wrong element; Playwright was right to refuse.
3. Why prefer `select_option(value=...)`? → Stable across label text changes and works without visual interaction.

### 📝 Notes to write
- Actions that needed extra waiting and the reason
- When you'd choose sequential typing over fill
- Your file-upload/drag-drop snippet or why it didn't apply

---

## Day 46 — Assertions and Auto-Waiting

### 📖 Learn
`expect` is Playwright's assertion library and it *auto-retries*: it re-evaluates the matcher until it passes or the timeout (default 5 s, `expect.set_timeout()` or per-call `timeout=`) expires. That makes assertions resilient to slow renders without `sleep`. `assert` from plain Python runs once — fine for things that can't change (e.g. a computed value), but a `assert page.locator(".x").is_visible()` is a race condition because `is_visible()` returns immediately. Use expect for UI state, plain assert for data/derived logic. Common matchers: `to_be_visible`/`to_be_hidden`, `to_have_text`/`to_contain_text`, `to_have_value`, `to_have_count`, `to_have_url`, `to_have_title`, `to_be_enabled`, `to_have_attribute`, `to_be_checked`, `to_have_class`, `to_be_attached`/`to_be_detached`, `to_have_screenshot` (version-dependent — see Day 53). Locator matchers auto-wait for the locator too; `expect(page).to_have_url("**/inventory")` uses glob patterns. Error messages show actual vs expected and a page snapshot/HTML, so read the *diff* before changing code.

```python
from playwright.sync_api import expect

expect(page.locator(".title")).to_have_text("Products")
expect(page.locator(".title")).to_have_text("Products")

expect(page.locator(".item")).to_have_count(6)
expect(page).to_have_url("**/inventory.html")
expect(page.get_by_role("button", name="Add to cart")).to_be_enabled()
```

### 🧪 Hands-on
Write `tests/test_assertions.py` with: (1) a passing text/count/url assertion after login; (2) a deliberately failing assertion you run once to capture the full error output, then fix; (3) a comparison where you replace `expect(...).to_be_visible()` with a one-shot `is_visible()`/`assert` and document the flakiness you observe when the page is slow (use a delayed network or slow 3G in DevTools if available). Keep both versions so you can compare.

**Correct result:** suite green after fixes; your notes explain why `assert ... is_visible()` is unsafe and how expect's retry differs (repeated polling vs single snapshot).

### 🤖 AI Prompt
```
You are a QA automation mentor. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright expect assertions and auto-waiting vs plain assert in ~200 words. Cover common matchers, default timeout and how to change it, glob URL matching, and why assert/is_visible is a race. Include a table: Assertion | What it proves | Timeout behavior. Then give me an exercise with one passing assertion set and one deliberate failure to diagnose, and explain how to read Playwright's error output. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Default assertion timeout and how to override? → ~5 s via `expect.set_timeout()` or per-assertion `timeout=`.
2. Why is `assert locator.is_visible()` risky? → It's a single immediate snapshot, so it can pass/fail based on timing rather than real state.
3. What should you do first when an assertion fails? → Read the actual vs expected diff and the snapshot/HTML; confirm the test's intent before changing code.

### 📝 Notes to write
- Matchers you now use by default
- How you changed the timeout (and why not globally tiny)
- One lesson from the deliberate failure

---

## Day 47 — Page Object Model

### 📖 Learn
Page Object Model (POM) puts each screen/component in a class that owns its locators and user-facing actions, so tests read like business steps and selectors exist in one place. Base class holds shared helpers (`open`, `wait_for_ready`, screenshot-on-failure hooks live elsewhere). Keep pages stateless regarding test data — pass parameters in. Don't let assertions of *business outcomes* leak into pages unless the page owns that component; a common split is page actions in pages, domain assertions in tests or a dedicated checker. Java/C# mapping: Selenium PageFactory/Page Objects in Java or C# → plain Python classes; `@FindBy` → constructor-assigned locators; base page → base class with `pytest` fixture injection. Avoid the anti-patterns: a page class that is a dumping ground of every selector on the site, and tests that contain locators (then every UI tweak touches all tests). One page class per screen/component, methods named by intent (`login_as(user)`, `add_to_cart(name)`), not `click_login_button`.

```python
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        self.login = page.get_by_role("button", name="Login")

    def open(self, base_url):
        self.page.goto(f"{base_url}/")
        return self

    def login(self, user, password):
        self.username.fill(user)
        self.password.fill(password)
        self.login.click()
        return InventoryPage(self.page)
```

### 🧪 Hands-on
Refactor Day 43–46 tests into `pages/login_page.py` and `pages/inventory_page.py` plus a `tests/test_pom.py` that uses only intent-level methods (`login.open(base).login(user, pw)`). Add `pages/base_page.py` with `open(path)` and a `should_be_*` helper if useful. Run the suite twice; then deliberately rename a CSS selector in the page class and confirm only that class changes, not the tests.

**Correct result:** all tests green; zero locators inside `tests/`; a single selector change breaks and fixes exactly one file. Commit this structure — it's the base for Day 55.

### 🤖 AI Prompt
```
You are a code reviewer and POM coach. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Page Object Model for Playwright/pytest in ~200 words: why it helps, a base page, per-screen page classes, method naming by intent, where assertions belong, and Java/C# comparisons (PageFactory, @FindBy, base class). Then show a minimal LoginPage + InventoryPage example and list 5 POM anti-patterns with a one-line fix each. Format: short sections, one code block, a bullet list. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Why must tests avoid raw locators? → Otherwise selectors scatter across tests and every UI change causes widespread edits.
2. Name a POM anti-pattern and its fix. → "God page class with every selector" → split by screen/component.
3. Should a page class contain business assertions? → Only for the component/screen it owns; keep business-outcome assertions with the test.

### 📝 Notes to write
- Your page class layout (files and responsibilities)
- How you named methods for readability
- The refactor you made and what stayed unchanged

---
---

## Day 48 — pytest-playwright Integration and conftest

### 📖 Learn
`pytest-playwright` turns Playwright into pytest plugins: you get `browser` (engine browser), `browser_context_args`, and `page` fixtures per test by default, with a fresh context per test for isolation. You can configure defaults in `pytest.ini`/`pyproject.toml` (`--browser`, `browser_context_args` base URL) or override in `conftest.py`. Hooks and fixtures in `conftest.py` apply to everything below it in the directory tree, which is the right place for: base URL, storage state (auth reuse), tracing/video toggles per run, session-scoped browser for speed when you accept weaker isolation, and CLI options via `pytest_addoption`. Ordering: session-scoped browser → function-scoped context → function-scoped page. If you ask for a session browser you must be careful: pages/contexts are still per-test, so isolation stays mostly intact, but in-memory state on the browser process is shared. pytest fixtures support `yield` for teardown and `scope="session|module|class|function"`. Autouse fixtures run for every test in scope; use them sparingly. Mapping: JUnit `@BeforeEach`/`@AfterEach` → pytest fixtures with yield; TestNG `@Factory`/listeners → pytest hooks/conftest; Maven surefire config → `pytest.ini`/`pyproject.toml` + CI command.

```python
# conftest.py
import pytest

def pytest_addoption(parser):
    parser.addoption("--base-url", action="store", default="https://www.saucedemo.com/")

@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url")
```

### 🧪 Hands-on
1. Create `tests/conftest.py` with `pytest_addoption` for `--base-url`, a `base_url` fixture, and an autouse fixture that prints start/end per test (or attaches `page` to Allure later).
2. Move login into `tests/conftest.py` as a `logged_in_page` fixture that navigates to the login page and logs in with env-provided credentials, returning a page already on inventory.
3. Run `pytest -q`, then `pytest -q --base-url=https://www.saucedemo.com/`, then add `--headed --slowmo 200` to watch and slow down.

**Correct result:** tests pass without manually creating pages; changing `--base-url` changes the target; teardown happens even when a test fails (verify with a deliberately failing test and check the console output order).

### 🤖 AI Prompt
```
You are a pytest/Playwright architect. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain pytest-playwright fixtures and conftest.py in ~200 words: browser/context/page scopes, session vs function scope trade-offs, CLI options via pytest_addoption, autouse fixtures, and how teardown runs on failure. Map to JUnit/TestNG lifecycle and listeners. Then give a conftest skeleton with --base-url and a reusable logged-in fixture, and describe how to verify fixtures run before/after a failing test. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Why a fresh context per test? → Isolates cookies, storage, cache and permissions so tests don't leak state.
2. Where do shared CLI options and fixtures live? → `conftest.py` (and ini/pyproject for defaults), applied by directory scope.
3. What does a yield fixture do after a failing test? → Runs teardown anyway, which is why cleanup/screenshots belong there.

### 📝 Notes to write
- Fixture scopes you used and why
- Your `--base-url` approach vs hardcoding
- One autouse fixture you added and its cost

---

## Day 49 — Screenshots, Videos, and Traces

### 📖 Learn
Evidence: screenshots (PNG/PDF), video (WebM), and traces (a zip with DOM snapshots, network, console, actions, and a time-travel viewer). Configure per-run via pytest-playwright flags (`--screenshot=only-on-failure|on|off`, `--video=on|retain-on-failure|off`, `--tracing=on|retain-on-failure|off`) or per-test/context options. Traces are the best debugging artifact: open with `playwright show-trace <zip>` (or `PWDEBUG=1`/`--debug` for inspector). `page.screenshot(path=..., full_page=True, mask=[...])` can blur sensitive data; `animations="disabled"` makes visuals stable. Videos are heavier — enable selectively. Traces add overhead and can include sensitive data (network bodies), so treat traces as internal/restricted and redact before sharing. In CI, upload artifacts from the test run directory. For API tests, "screenshots" don't apply — use response logging and saved samples (later days). Note: exact flag names/values vary by pytest-playwright version — check `--help` for your installed version.

```python
page.screenshot(path="artifacts/login.png", full_page=True)
with page.expect_response("**/api/checkout**") as info:
    page.get_by_role("button", name="Checkout").click()
print(info.value.status)   # 200
```

### 🧪 Hands-on
Run the Day 47 suite with `--screenshot=only-on-failure --video=retain-on-failure --tracing=on` plus one deliberately failing assertion. Then: (1) open the trace with `playwright show-trace` and find the failing step, (2) view the video, (3) take a full-page screenshot and compare size with/without `full_page`. Add an `artifacts/` folder to `.gitignore`.

**Correct result:** failing test produces `test-results/` artifacts (or your configured dir), trace opens with a timeline showing the exact action and DOM state, and you can point to the line of failure. Passing runs produce no failure artifacts (with `only-on-failure`).

### 🤖 AI Prompt
```
You are a QA test-debugging mentor. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright artifacts — screenshots (full page, masking), video, and traces — in ~200 words, including how to enable them with pytest-playwright flags and how to read a trace. Compare value vs cost (size, sensitive data), and note that flags/options can differ by version so verify with --help. Then give me a hands-on: run a suite with failure-only artifacts, open a trace, and identify the failing action. Format: sections + a short command block. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. What does a trace contain that a screenshot doesn't? → Timeline of actions, DOM/network/console snapshots, allowing time travel and step inspection.
2. How do you avoid storing traces for every passing test? → `retain-on-failure` (or on-demand), plus CI artifact retention policies.
3. Why can traces be sensitive? → They can capture request/response bodies and typed values; treat as restricted data.

### 📝 Notes to write
- Your artifact directory layout and .gitignore entry
- How you opened and navigated a trace
- Retention policy you'd use in CI

---

## Day 50 — Parallel Execution and Retries (-n, --reruns)

### 📖 Learn
Parallelism scales wall-clock time, not total compute. `pytest-xdist` runs tests in worker processes: `-n auto` (or `-n 4`) spreads tests across CPUs; workers are separate processes, so module-level/global state is not shared and fixtures re-run per worker. `--dist loadscope` groups a module's tests to one worker (useful when a module needs a single server/session); default is load-balancing by test. Tests must be independent — sharing a database row or a cart breaks under parallelism. Retries: `pytest-rerunfailures` adds `--reruns N` (and `--reruns-delay`), useful for genuinely flaky infrastructure/timing; retries should be an exception, not a strategy, because they can hide real bugs and inflate runtime. Combine with `-n` cautiously: retries multiply work. Track flaky rates (see Day 77/82). Playwright itself is fast; parallel browser instances are the cost. Beware: `-n auto` on a 2-core laptop can slow things down; CI containers often have limited CPUs. Mapping: Gradle/TestNG parallel suites, JUnit parallel executions → pytest-xdist workers; Maven failsafe repeats → reruns plugin.

```bash
pytest -n 4 -q
pytest -n auto --reruns 2 --reruns-delay 1 -q
pytest -n 2 --dist loadscope -q
```

### 🧪 Hands-on
Create 20 trivial-but-real tests (e.g. assertions on SauceDemo catalog counts) and run: baseline `pytest -q`, then `pytest -n 4 -q`, then `pytest -n 4 --reruns 2 -q` with one injected flaky test (a test that fails once then passes using a counter file — implement carefully, or use an environment-variable toggle). Measure wall time for each with `time` (PowerShell: `Measure-Command` or `Get-Date` deltas). Record results in `notes/perf.md`.

**Correct result:** parallel run is faster (usually), retries rescue the injected flake, and your notes state the measured timings plus why the flake happened and whether you fixed the cause instead of retrying.

### 🤖 AI Prompt
```
You are a pytest performance/flakiness coach. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain pytest-xdist parallelism (-n, --dist, scope grouping) and retries (pytest-rerunfailures --reruns) in ~200 words, including when parallelism helps vs hurts and why retries can hide bugs. Include a table: Approach | Speed | Isolation risk | Use when. Then give a hands-on exercise with 20 tests, measuring baseline vs -n 4 vs reruns, and what results to record. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Why must tests be independent before `-n`? → Workers share no memory/state but may share external resources (DB, accounts); collisions cause false failures.
2. When are retries acceptable? → Transient infrastructure/edge cases with a known cause and a tracked flake rate; not a fix for real bugs.
3. `-n auto` meaning? → Use detected CPU count; tune down on small CI containers.

### 📝 Notes to write
- Baseline vs parallel timings you measured
- Your flake injection and what it revealed
- Your retry policy (when, how many) and reasoning

---

## Day 51 — Alerts, Frames, and Multiple Windows

### 📖 Learn
Browser contexts are isolated; pages/windows/tabs are not the same as frames. Dialogs (`alert`, `confirm`, `prompt`) must be handled by listening before they appear: `page.on("dialog", lambda d: ...)` accepts/dismisses and reads text; a `prompt` needs `input` text. If you don't handle a dialog, the next action can block/timeout. Frames: `page.frame_locator("iframe#checkout")` returns a locator scoped inside the frame (preferred, composable); `page.frame_locator(...)` vs `page.frame(name=...)`/`frames` for direct access. You can wait for a frame via `page.wait_for_selector` inside the frame locator or `frame_locator` auto-waits on actions. New tabs/windows: `with page.expect_popup() as popup_info:` then click the link; `popup_info.value` is the new page; close it when done. `expect_page`/`context.wait_for_event("page")` for opens triggered otherwise. `target="_blank"` may open a new page in the same context — auth/storage carries over if you share context. Cross-origin iframes may block some interaction; that's a real limitation, not a bug in your code.

```python
page.on("dialog", lambda d: (d.accept(), print(d.message)))
frame = page.frame_locator("#iframe")
frame.get_by_role("button", name="Continue").click()
with page.expect_popup() as info:
    page.get_by_role("link", name="Support").click()
popup = info.value
popup.wait_for_load_state()
popup.close()
```

### 🧪 Hands-on
Write `tests/test_dialogs_frames.py`: (1) trigger an alert/confirm and accept it, asserting the follow-up UI text; (2) switch into an iframe on a practice site (e.g. a page with an embedded form or a local HTML file with an iframe) and fill/submit inside it; (3) open a new tab via a link, assert both pages exist, then close the extra page. If a dialog blocks, read the error — usually an unhandled handler.

**Correct result:** dialog handled with expected message, form interaction inside frame succeeds, and the original page plus new tab both have expected titles before cleanup. No hardcoded sleeps.

### 🤖 AI Prompt
```
You are a QA automation coach. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright handling of dialogs (alert/confirm/prompt), frames (frame_locator vs frame), and multiple pages/windows (expect_popup, context events, closing tabs) in ~200 words, with a table: Situation | Correct API | Common mistake. Then give a hands-on exercise with assertions for each and what a correct result looks like. Mention the block-on-unhandled-dialog failure. Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Why must a dialog handler be registered before the dialog? → The dialog blocks the page until handled; a late handler times out.
2. `frame_locator` vs `frame`? → `frame_locator` composes with locators/actions and auto-waits; `frame` is a direct handle for lower-level work.
3. How do you get a newly opened tab? → `expect_popup()` around the action (or wait for a page event), then use the returned page.

### 📝 Notes to write
- Dialog handling pattern you'll reuse
- Frame strategy for your apps (iframe vs nested)
- Tab lifecycle rules (who closes what)

---

## Day 52 — Network Interception and Mocking

### 📖 Learn
`page.route(url_or_pattern, handler)` intercepts requests matching a glob/regex/reg-exp; `route.continue_()` (optionally with modified headers), `route.fulfill(response)` (fake response with status/headers/body), `route.abort()` (fail the request), and `route.fallback()` (let it go to the next handler). You can inspect `request.method`, `request.url`, `request.post_data`, and modify responses (`route.fulfill(status=500, body=..., content_type="application/json")`). Use cases: simulate errors/500s, empty states, slow responses (fulfill with delayed logic), third-party scripts/CDNs (abort), feature-flagged branches, and deterministic tests without a backend. `unroute` to remove. For waiting on real responses use `page.expect_response`/`expect_request`. Mocking the network is not the same as mocking the app — you still exercise your UI logic, just not the real backend. For API-level testing you'd mock with a server/library instead (later days). Caution: over-mocking can create false confidence; keep a few end-to-end tests against a stable environment.

```python
def fake(route):
    route.fulfill(status=500, content_type="application/json", body='{"error":"boom"}')

page.route("**/api/cart/**", fake)
page.get_by_role("button", name="Checkout").click()
expect(page.get_by_text("Something went wrong")).to_be_visible()
```

### 🧪 Hands-on
Write `tests/test_network_mocks.py`: (1) fulfill a login API call with a fixture payload so no real backend is needed; (2) abort a third-party analytics request and assert the app still works; (3) return a 500 and assert the app's error state; (4) use `expect_response` to capture a real response and assert its status/body fields. Use `pytest --headed` if you want to watch routing.

**Correct result:** all four scenarios pass with deterministic responses, and your notes distinguish mocked vs real coverage (which scenarios you'd keep real in CI).

### 🤖 AI Prompt
```
You are a QA automation engineer. I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Playwright network interception — route, fulfill, abort, continue, fallback, request inspection, expect_response — in ~200 words, with a table: Goal | Use | Caution. Then give a concrete exercise: mock a login response, abort a third-party request, force a 500, and assert UI behavior. Include a short code block and what to watch for (matching patterns, strictness, unhandled routes). Ask me clarifying questions first if anything is ambiguous.
```

### ✅ Self-check
1. Difference between `fulfill` and `abort`? → fulfill supplies a response (any status); abort fails the request (network error).
2. Why mock the network? → Deterministic edge cases (500, empty, slow), speed, and isolation from third parties — while keeping UI logic real.
3. What can go wrong with over-mocking? → You test your mock's assumptions instead of the real contract; keep real integration coverage.

### 📝 Notes to write
- Mock patterns you'll reuse in your suite
- Which scenarios stay real in CI
- Route pattern/gotchas you hit

---
