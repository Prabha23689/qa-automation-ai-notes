# Phase 2 — Test Frameworks: Web + API + Mobile (Days 43–84)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web, API, mobile.
> **Daily time:** ~1.5 hrs weekdays, 3 hrs weekends.
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.

---

# 📅 DAY 43 — Playwright Setup and First Test

## 📖 Learn

Playwright is a modern browser automation library (Chromium/Firefox/WebKit). Python bindings: `pip install playwright`, then `playwright install`. Key advantages vs Selenium: auto-waiting, faster, multiple browsers, built-in assertions, traces.

Java/C# mapping: Selenium WebDriver → Playwright; `WebDriverWait` → auto-wait; `TestNG` → pytest.

## 🧪 Hands-on

1. `pip install playwright pytest-playwright`
2. `playwright install chromium` (or `playwright install` for all)
3. Write first test using `sync_playwright()`:
```python
from playwright.sync_api import sync_playwright
def test_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://playwright.dev")
        assert "Playwright" in page.title()
        browser.close()
```
4. Run: `python test_first.py` or convert to pytest.

**Correct result:** browser opens, test passes.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright setup and first test in ~200 words: install commands, sync vs async API, headless mode, basic navigation/assertion. Include a table: Selenium (Java) | Playwright (Python). Then give me an exercise: install Playwright, write a first test that opens playwright.dev and asserts the title. Provide the code skeleton and expected output, not the full script.
```

## ✅ Self-check

1. What is headless mode? *(Browser runs without UI — faster, for CI)*
2. sync vs async API? *(sync = simpler; async = high concurrency)*
3. How to install browsers? *(playwright install)*

## 📝 Notes to write

- My install commands:
- First test output:
- Headless decision:

---

# 📅 DAY 44 — Locators: CSS, XPath, Role, Text

## 📖 Learn

Locators find elements. Strategies: CSS selectors, XPath, role-based (`get_by_role`), text (`get_by_text`), label, placeholder, test-id. Best practice: role-based > text > CSS > XPath. Avoid brittle XPath.

Java/C# mapping: `By.id/cssSelector/xpath` → `page.locator/get_by_*`.

## 🧪 Hands-on

1. On SauceDemo, try 4 locator strategies for the login button:
   - CSS: `page.locator("#login-button")`
   - Role: `page.get_by_role("button", name="Login")`
   - Text: `page.get_by_text("Login")`
   - Test-id: `page.get_by_test_id("login")`
2. Compare robustness; document which you'd use.

**Correct result:** all work; role-based is most robust.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright locators in ~200 words: CSS, XPath, role-based (get_by_role), text (get_by_text), label, placeholder, test-id. Include a table: Strategy | Example | When to use | Robustness. Then give me an exercise: on SauceDemo, locate the login button using 4 strategies and document which is most robust. Provide the locator code snippets, not a full test.
```

## ✅ Self-check

1. Best locator strategy? *(Role-based > text > CSS > XPath)*
2. Why avoid XPath when possible? *(Brittle, slow, hard to read)*
3. What is `get_by_test_id`? *(Locates by data-testid attribute)*

## 📝 Notes to write

- My 4 locators:
- Robustness ranking:
- Convention I'll follow:

---

# 📅 DAY 45 — Actions: Click, Fill, Select, Hover, Drag

## 📖 Learn

Actions interact with elements: `click()`, `fill()`, `type()`, `select_option()`, `check()`, `uncheck()`, `hover()`, `drag_to()`, `press()`, `set_input_files()`. Playwright auto-waits for actionability.

`fill` clears then sets; `type` keystrokes one by one (use for autocomplete).

## 🧪 Hands-on

On SauceDemo or a demo form, automate:
1. Fill username/password
2. Select a dropdown
3. Check a checkbox
4. Hover a menu
5. Drag an element

**Correct result:** all actions succeed without explicit waits.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright actions in ~200 words: click, fill, type, select_option, check/uncheck, hover, drag_to, press, set_input_files. Include a table: Action | Use case | Auto-wait? Then give me an exercise: automate a form (fill, select, check, hover, drag) on a demo site. Provide code snippets, not a full test.
```

## ✅ Self-check

1. `fill` vs `type`? *(fill = clear+set; type = keystroke by keystroke)*
2. Does Playwright auto-wait? *(Yes, for actionability)*
3. When to use `type`? *(Autocomplete/typeahead fields)*

## 📝 Notes to write

- My actions code:
- Auto-wait observation:
- Edge cases noted:

---

# 📅 DAY 46 — Assertions and Auto-Waiting

## 📖 Learn

Playwright assertions (`expect`) are auto-retrying: `expect(locator).to_have_text(...)`, `to_be_visible()`, `to_have_count()`, `to_have_url()`. Web-first assertions retry until timeout. Auto-waiting: actions wait for element to be actionable (visible, enabled, stable).

Java/C# mapping: `Assert.assertEquals` → `expect(...).to_have_text()`; explicit waits → auto-wait.

## 🧪 Hands-on

1. Write assertions for: text, visibility, count, URL, attribute.
2. Observe auto-waiting: remove a wait, confirm still passes.
3. Set a custom timeout: `expect(locator).to_be_visible(timeout=5000)`.

**Correct result:** assertions pass; auto-wait handles timing.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright assertions and auto-waiting in ~200 words: expect() web-first assertions (to_have_text, to_be_visible, to_have_count, to_have_url, to_have_attribute), auto-retrying, custom timeouts, and how auto-waiting works for actions. Include a table: Java/C# (Assert/WebDriverWait) | Playwright. Then give me an exercise: write 5 assertions and observe auto-waiting by removing an explicit wait. Provide code snippets, not a full test.
```

## ✅ Self-check

1. `expect` vs `assert`? *(expect = auto-retrying; assert = one-time)*
2. What is auto-waiting? *(Waits for element to be actionable)*
3. How to set custom timeout? *(expect(loc).to_be_visible(timeout=5000))*

## 📝 Notes to write

- My assertions:
- Auto-wait observation:
- Timeout usage:

---

# 📅 DAY 47 — Page Object Model

## 📖 Learn

POM separates page structure (locators) from test logic. Each page = class with locators as attributes and methods for actions. Benefits: maintainability, reusability, readability.

Java/C# mapping: same POM pattern; PageFactory → Playwright locators.

## 🧪 Hands-on

Create `LoginPage` class:
```python
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_btn = page.locator("#login-button")
    def login(self, user, pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.login_btn.click()
```
Write 2 tests using it.

**Correct result:** tests pass using POM.

## 🤖 AI Prompt

```
You are a Playwright/POM tutor mentoring a Java/C# developer.

Explain Page Object Model in ~200 words: structure (locators as attributes, action methods), benefits (maintainability, reusability), and how it maps to Java/C# PageFactory. Then give me an exercise: create a LoginPage POM for SauceDemo with login(user,pwd) and write 2 tests using it. Provide the POM class skeleton and test structure, not the full suite.
```

## ✅ Self-check

1. Why POM? *(Separate page structure from test logic)*
2. Where do locators live? *(In the page class)*
3. One benefit? *(Easier maintenance when UI changes)*

## 📝 Notes to write

- My LoginPage POM:
- Tests using it:
- POM conventions I'll follow:

---

# 📅 DAY 48 — pytest-playwright Integration and conftest

## 📖 Learn

`pytest-playwright` provides fixtures: `page`, `context`, `browser`, `browser_name`. `conftest.py` defines shared fixtures and hooks. Override fixtures for custom setup (e.g. base URL, login).

Java/C# mapping: TestNG `@BeforeMethod` → pytest fixture; `BaseTest` class → conftest.py.

## 🧪 Hands-on

1. Install `pytest-playwright`.
2. Create `conftest.py` with a `page` fixture that sets base URL.
3. Write a test using the `page` fixture.
4. Run: `pytest --browser chromium -v`.

**Correct result:** tests run with provided browser.

## 🤖 AI Prompt

```
You are a pytest/Playwright tutor mentoring a Java/C# developer.

Explain pytest-playwright integration in ~200 words: fixtures (page, context, browser, browser_name), conftest.py, overriding fixtures, running with --browser. Include a table: TestNG (@BeforeMethod) | pytest-playwright. Then give me an exercise: create conftest.py with a page fixture setting base URL, write a test, run with --browser chromium. Provide skeleton, not full suite.
```

## ✅ Self-check

1. What fixture provides a fresh page? *(page)*
2. Where to put shared fixtures? *(conftest.py)*
3. How to choose browser? *(--browser chromium/firefox/webkit)*

## 📝 Notes to write

- My conftest.py:
- Test using page fixture:
- Browser I'll use:

---

# 📅 DAY 49 — Screenshots, Videos, and Traces

## 📖 Learn

Playwright captures: `page.screenshot(path=..., full_page=True)`, video recording via `context` with `record_video_dir`, and traces (`context.tracing.start/stop`) viewable with `playwright show-trace`. Essential for debugging failures.

Java/C# mapping: Selenium `TakesScreenshot` → `page.screenshot()`; no built-in video/trace → Playwright has both.

## 🧪 Hands-on

1. Take a full-page screenshot on failure.
2. Record video of a test run.
3. Enable tracing and view with `playwright show-trace trace.zip`.
4. Add a pytest hook to capture screenshot on failure.

**Correct result:** screenshot/video/trace files generated.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain screenshots, videos, and traces in ~200 words: page.screenshot(), record_video_dir, context.tracing.start/stop, playwright show-trace. Include a table: Artifact | When to capture | How to view. Then give me an exercise: capture screenshot on failure via pytest hook, record video, enable trace, view with show-trace. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. How to view a trace? *(playwright show-trace trace.zip)*
2. When to capture screenshots? *(On failure, for debugging)*
3. What is full_page=True? *(Captures entire scrollable page)*

## 📝 Notes to write

- My screenshot hook:
- Video/trace paths:
- Debugging workflow:

---

# 📅 DAY 50 — Parallel Execution and Retries

## 📖 Learn

`pytest-xdist` runs tests in parallel: `pytest -n 4`. `pytest-rerunfailures` retries flaky tests: `pytest --reruns 2`. Combine for speed + stability. Note: parallel tests must be independent (no shared state).

Java/C# mapping: TestNG parallel → pytest-xdist; retry annotations → pytest-rerunfailures.

## 🧪 Hands-on

1. `pip install pytest-xdist pytest-rerunfailures`
2. Run `pytest -n 4` and compare time.
3. Run `pytest --reruns 2` on a flaky test.
4. Combine: `pytest -n 4 --reruns 2`.

**Correct result:** faster execution; flaky tests retried.

## 🤖 AI Prompt

```
You are a pytest tutor mentoring a Java/C# developer.

Explain parallel execution and retries in ~200 words: pytest-xdist (-n), pytest-rerunfailures (--reruns), combining, and independence requirement. Include a table: Tool/Flag | Purpose | Caution. Then give me an exercise: run tests with -n 4, time it, retry a flaky test with --reruns 2, combine both. Provide commands and expected output, not a tutorial.
```

## ✅ Self-check

1. Why must parallel tests be independent? *(No shared state/data)*
2. `pytest -n 4` means? *(4 worker processes)*
3. `--reruns 2` retries? *(Up to 2 additional attempts)*

## 📝 Notes to write

- Speed improvement:
- Flaky rate:
- Independence check:

---

# 📅 DAY 51 — Alerts, Frames, and Multiple Windows

## 📖 Learn

Handle dialogs: `page.on("dialog", lambda d: d.accept())`. Iframes: `page.frame_locator("#iframe")`. Multiple tabs/windows: `page.expect_popup()`. These are common in real apps.

Java/C# mapping: `Alert` → `page.on("dialog")`; `switchTo().frame()` → `frame_locator()`; `switchTo().window()` → `expect_popup()`.

## 🧪 Hands-on

1. Handle an alert (accept/dismiss).
2. Interact with an element inside an iframe.
3. Click a link that opens a new tab; interact with it.
4. Document the patterns.

**Correct result:** all three scenarios handled.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain alerts, frames, and multiple windows in ~200 words: page.on("dialog"), frame_locator, expect_popup. Include a table: Java/C# (Selenium) | Playwright (Python). Then give me an exercise: handle an alert, interact inside an iframe, and open a new tab. Provide code snippets, not a full test.
```

## ✅ Self-check

1. How to accept an alert? *(page.on("dialog", lambda d: d.accept()))*
2. How to interact with iframe? *(page.frame_locator("#iframe").locator(...))*
3. How to handle new tab? *(with page.expect_popup() as popup_info: ...; new_page = popup_info.value)*

## 📝 Notes to write

- My alert/frame/window code:
- Gotchas:
- Patterns I'll reuse:

---

# 📅 DAY 52 — Network Interception and Mocking

## 📖 Learn

Intercept network requests: `page.route("**/api/users", handler)`. Mock responses with `route.fulfill(json=...)`. Block resources for speed. Useful for testing edge cases, error responses, and offline scenarios.

Java/C# mapping: WireMock/MockServer → Playwright route.

## 🧪 Hands-on

1. Mock an API response (return custom JSON).
2. Simulate a 500 error.
3. Block images/CSS for faster tests.
4. Verify the mock was called.

**Correct result:** mocked responses used; tests faster.

## 🤖 AI Prompt

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain network interception and mocking in ~200 words: page.route(), route.fulfill(), route.abort(), route.continue_(), mocking responses, blocking resources. Include a table: Use case | Method | Example. Then give me an exercise: mock an API to return custom JSON, simulate a 500, block images for speed. Provide code snippets, not a full test.
```

## ✅ Self-check

1. Why mock network? *(Test edge cases, speed, avoid real backend)*
2. `route.fulfill(json=...)` does? *(Returns mocked response)*
3. How to block images? *(route.abort() for image requests)*

## 📝 Notes to write

- My mocking code:
- Speed improvement:
- Edge cases tested:

---

# 📅 DAY 53 — Visual Regression Basics

## 📖 Learn

Visual regression compares screenshots to detect UI changes. Playwright: `expect(page).to_have_screenshot("baseline.png")`. Tools: Percy, Applitools, BackstopJS. Challenges: dynamic content, animations, fonts.

Java/C# mapping: no built-in → Applitools/Percy SDKs.

## 🧪 Hands-on

1. Write a visual test: `expect(page).to_have_screenshot("homepage.png")`.
2. Run once to create baseline; run again to compare.
3. Update baseline with `--update-snapshots`.
4. Note flaky causes (animations, dynamic data).

**Correct result:** baseline created; diff detected on change.

## 🤖 AI Prompt

```
You are a Playwright/visual testing tutor mentoring a Java/C# developer.

Explain visual regression in ~200 words: to_have_screenshot, baseline/update-snapshots, tools (Percy/Applitools/BackstopJS), and flaky causes (animations, dynamic content, fonts). Include a table: Approach | Pros | Cons. Then give me an exercise: write a visual test, create baseline, update on change, note flaky causes. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. How to update baselines? *(pytest --update-snapshots)*
2. One flaky cause? *(Animations/dynamic data)*
3. When to use visual tests? *(UI regression, design consistency)*

## 📝 Notes to write

- My visual test:
- Baseline path:
- Flaky causes noted:

---

# 📅 DAY 54 — Test Data and Environment Configuration

## 📖 Learn

Manage test data and config: `.env` files (python-dotenv), config files (YAML/JSON), environment variables. Never hardcode credentials. Switch environments via `ENV` variable.

Java/C# mapping: `appsettings.json` / `application.properties` → `.env`/config; `ConfigurationManager` → `os.environ`/dotenv.

## 🧪 Hands-on

1. Create `.env` with `BASE_URL`, `USERNAME`, `PASSWORD` (use demo creds).
2. Create `.env.example` (no secrets).
3. Load with `python-dotenv`; use in tests.
4. Add `.env` to `.gitignore`.

**Correct result:** config loaded; secrets not committed.

## 🤖 AI Prompt

```
You are a QA config tutor mentoring a Java/C# developer.

Explain test data and environment config in ~200 words: .env files, python-dotenv, .env.example, config files, environment variables, .gitignore. Include a table: Approach | Best for | Security. Then give me an exercise: create .env with BASE_URL/USERNAME/PASSWORD, .env.example, load in tests, gitignore .env. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. Why `.env.example`? *(Documents required vars without secrets)*
2. How to load .env? *(load_dotenv() from python-dotenv)*
3. What to gitignore? *(.env, never secrets)*

## 📝 Notes to write

- My .env/.env.example:
- Config loading code:
- Security check:

---

# 📅 DAY 55 — Mini Project: SauceDemo Full Suite (15 Tests)

## 🧪 Hands-on

Build a full suite for SauceDemo (https://www.saucedemo.com):
- POM: LoginPage, InventoryPage, CartPage, CheckoutPage
- 15 tests: login (valid/invalid/locked), inventory (sort, add to cart), cart (remove, checkout), checkout (info, finish, cancel), logout
- Allure reporting
- Screenshots on failure

**Deliverable:** `tests/` folder with POM + 15 tests + Allure report.

## 🤖 AI Prompt

```
You are a QA project coach mentoring a Java/C# developer.

Help me build a SauceDemo test suite (15 tests) with POM (Login/Inventory/Cart/Checkout pages), Allure reporting, and screenshots on failure. Provide: folder structure, POM class skeletons, test list with IDs, and a conftest.py. Do not write the full implementation; give structure and checklists.
```

## ✅ Self-check

Can you run all 15 tests and see Allure report?

## 📝 Notes to write

- Folder structure:
- Test list:
- Run results:

---

# 📅 DAY 56 — Web Automation Review and Debugging

## 🧪 Hands-on

1. Review your SauceDemo suite: naming, POM, assertions, waits.
2. Intentionally break 3 tests; debug using traces/screenshots.
3. Fix and document root causes.
4. Run with `-n 4 --reruns 2`.

**Correct result:** all tests pass; debugging workflow documented.

## 🤖 AI Prompt

```
You are a Playwright code reviewer mentoring a Java/C# developer.

Review my SauceDemo suite for: naming, POM correctness, assertion quality, wait strategy, flakiness risk. Give a table: Issue | Severity | Fix. Then give me 3 debugging scenarios (broken locator, timing, assertion) with how to diagnose each using traces/screenshots. Be practical.
```

## ✅ Self-check

1. What tool helps debug failures? *(Traces, screenshots, videos)*
2. One common flakiness cause? *(Timing/dynamic content)*
3. How to run in parallel? *(pytest -n 4)*

## 📝 Notes to write

- Review findings:
- Debugging notes:
- Run results:

---

# 📅 DAY 57 — REST Concepts and Status Codes

## 📖 Learn

REST: stateless, resource-based, HTTP methods (GET/POST/PUT/PATCH/DELETE). Status codes: 2xx success (200, 201, 204), 3xx redirect, 4xx client error (400, 401, 403, 404, 422), 5xx server error. Headers, query params, path params, request/response body.

Java/C# mapping: Spring REST / ASP.NET Web API → same concepts.

## 🧪 Hands-on

1. Memorize status codes: 200, 201, 204, 400, 401, 403, 404, 422, 500.
2. Use Postman/curl to hit JSONPlaceholder; observe status codes.
3. Document request/response for GET/POST/PUT/DELETE.

**Correct result:** can explain each status code and method.

## 🤖 AI Prompt

```
You are an API testing tutor mentoring a Java/C# developer.

Explain REST concepts and status codes in ~200 words: HTTP methods (GET/POST/PUT/PATCH/DELETE), status codes (200,201,204,400,401,403,404,422,500), headers, params, body. Include a table: Status code | Meaning | When to use. Then give me an exercise: hit JSONPlaceholder with GET/POST/PUT/DELETE and document request/response. Provide expected status codes, not a full tutorial.
```

## ✅ Self-check

1. 201 means? *(Created)*
2. 401 vs 403? *(Unauthenticated vs unauthorized)*
3. PATCH vs PUT? *(Partial vs full update)*

## 📝 Notes to write

- Status code table:
- My API calls:
- Concepts clarified:

---

# 📅 DAY 58 — requests Library Deep Dive

## 📖 Learn

Deep dive: sessions (`requests.Session()`), auth (`HTTPBasicAuth`, Bearer), timeouts, retries (`urllib3.Retry`), streaming, file upload, cookies, proxies, SSL verification.

Java/C# mapping: `HttpClient` with handlers → `Session` with adapters.

## 🧪 Hands-on

1. Use a `Session` for multiple calls (connection reuse).
2. Add Bearer token auth.
3. Configure retries for 5xx.
4. Download a file with streaming.

**Correct result:** session works; retries configured; file downloaded.

## 🤖 AI Prompt

```
You are a Python API tutor mentoring a Java/C# developer.

Explain requests deep dive in ~200 words: Session, auth (Basic/Bearer), timeouts, retries (urllib3.Retry), streaming, file upload, cookies. Include a table: Feature | How to use | Example. Then give me an exercise: use Session with Bearer auth, configure retries for 5xx, download a file with streaming. Provide code snippets, not a full script.
```

## ✅ Self-check

1. Why use Session? *(Connection reuse, cookies, defaults)*
2. How to add retries? *(HTTPAdapter with urllib3.Retry)*
3. How to stream a download? *(stream=True, iter_content)*

## 📝 Notes to write

- My Session code:
- Retry config:
- Download approach:

---

# 📅 DAY 59 — API Tests with pytest

## 📖 Learn

Structure API tests: base URL fixture, auth fixture, test functions with assertions on status, body, headers, timing. Use `requests` or `httpx`. Parametrize for multiple endpoints.

Java/C# mapping: RestAssured/HttpClient + JUnit → requests + pytest.

## 🧪 Hands-on

1. Create `conftest.py` with base_url and auth fixtures.
2. Write 5 API tests: GET user, GET users list, POST user, PUT user, DELETE user.
3. Assert status, body fields, response time < 1s.
4. Run with Allure.

**Correct result:** 5 tests pass with Allure report.

## 🤖 AI Prompt

```
You are an API testing tutor mentoring a Java/C# developer.

Explain API tests with pytest in ~200 words: fixtures (base_url, auth), test structure, assertions (status, body, headers, timing), parametrize. Include a table: RestAssured (Java) | pytest+requests. Then give me an exercise: write 5 API tests (GET/POST/PUT/DELETE) with fixtures and assertions, run with Allure. Provide skeleton, not full suite.
```

## ✅ Self-check

1. What to assert in API tests? *(Status, body, headers, timing)*
2. Why use fixtures for base_url/auth? *(DRY, easy env switch)*
3. How to parametrize API tests? *(@pytest.mark.parametrize)*

## 📝 Notes to write

- My API tests:
- Fixtures:
- Assertions:

---

# 📅 DAY 60 — JSON Schema Validation

## 📖 Learn

Validate API responses against JSON Schema using `jsonschema` library. Ensures response structure matches contract. Use `validate(instance=response.json(), schema=schema)`.

Java/C# mapping: JSON Schema validators (everit, NJsonSchema) → `jsonschema`.

## 🧪 Hands-on

1. `pip install jsonschema`
2. Define a schema for a user response.
3. Validate a real API response.
4. Test that invalid response fails validation.

**Correct result:** valid passes; invalid fails with clear error.

## 🤖 AI Prompt

```
You are an API testing tutor mentoring a Java/C# developer.

Explain JSON Schema validation in ~200 words: jsonschema library, validate(), schema definition (type, required, properties), error messages. Include a table: Validation level | What it checks | Example. Then give me an exercise: define a user schema, validate a real API response, and test an invalid response. Provide schema skeleton and validation code, not full suite.
```

## ✅ Self-check

1. Why schema validation? *(Catch contract breaks)*
2. `validate()` raises? *(jsonschema.ValidationError on failure)*
3. What does `required` ensure? *(Fields must be present)*

## 📝 Notes to write

- My schema:
- Validation results:
- Error handling:

---

# 📅 DAY 61 — Authentication: Bearer, OAuth, API Keys

## 📖 Learn

Auth patterns: API key (header/query), Bearer token (Authorization: Bearer <token>), OAuth 2.0 (client credentials, authorization code). Store tokens securely (env vars, secret managers). Refresh tokens before expiry.

Java/C# mapping: same OAuth flows; Spring Security / ASP.NET Identity → requests auth.

## 🧪 Hands-on

1. Test an API with Bearer token (use a demo API like ReqRes or GitHub).
2. Test OAuth client credentials flow (if available).
3. Test API key auth.
4. Store tokens in env vars; never hardcode.

**Correct result:** all 3 auth methods work.

## 🤖 AI Prompt

```
You are an API security tutor mentoring a Java/C# developer.

Explain API authentication in ~200 words: API key, Bearer token, OAuth 2.0 (client credentials, auth code), token storage (env vars/secrets), refresh. Include a table: Auth type | Header/Param | Use case. Then give me an exercise: test Bearer, OAuth client credentials, and API key auth against demo APIs. Provide code snippets, not full suite.
```

## ✅ Self-check

1. Bearer token header? *(Authorization: Bearer <token>)*
2. OAuth client credentials? *(Server-to-server, no user)*
3. Where to store tokens? *(Env vars / secret manager, never code)*

## 📝 Notes to write

- My auth tests:
- Token storage:
- Security notes:

---

# 📅 DAY 62 — Postman and Newman Basics

## 📖 Learn

Postman: GUI for API testing (collections, environments, tests, pre-request scripts). Newman: CLI runner for Postman collections (CI integration). Export collections; run with `newman run collection.json -e env.json`.

Java/C# mapping: Postman is language-agnostic; Newman replaces running collections in CI.

## 🧪 Hands-on

1. Create a Postman collection with 5 requests.
2. Add tests (status, body) in Postman.
3. Create an environment with variables.
4. Run with Newman: `newman run collection.json -e env.json`.
5. Generate HTML report.

**Correct result:** collection runs in Newman with report.

## 🤖 AI Prompt

```
You are an API testing tutor mentoring a Java/C# developer.

Explain Postman and Newman in ~200 words: collections, environments, tests, pre-request scripts, Newman CLI, CI integration, HTML reports. Include a table: Feature | Postman (GUI) | Newman (CLI). Then give me an exercise: create a 5-request collection with tests and environment, run with Newman, generate HTML report. Provide commands and structure, not a tutorial.
```

## ✅ Self-check

1. What is Newman? *(CLI runner for Postman collections)*
2. How to run in CI? *(newman run collection.json)*
3. What are environments? *(Variable sets for different targets)*

## 📝 Notes to write

- My collection:
- Newman command:
- Report:

---

# 📅 DAY 63 — API Mini Project: 10 Tests with Schema Validation and Allure

## 🧪 Hands-on

Build an API test suite (10 tests) against ReqRes or JSONPlaceholder:
- GET users (list + single), POST create, PUT update, DELETE
- Schema validation for responses
- Auth (if applicable)
- Allure reporting
- Error cases (404, 400)

**Deliverable:** `api-tests/` with 10 tests + Allure report.

## 🤖 AI Prompt

```
You are an API QA project coach mentoring a Java/C# developer.

Help me build a 10-test API suite against ReqRes/JSONPlaceholder with: GET (list+single), POST, PUT, DELETE, schema validation, error cases (404,400), Allure reporting. Provide: folder structure, test list with IDs, schema skeletons, conftest.py. Do not write the full implementation; give structure and checklists.
```

## ✅ Self-check

Can you run all 10 and see Allure report?

## 📝 Notes to write

- Folder structure:
- Test list:
- Run results:

---

# 📅 DAY 64 — Mobile Testing Concepts

## 📖 Learn

Mobile testing: native (platform-specific), hybrid (web view in native shell), web (browser). Platforms: Android (UiAutomator2/Espresso), iOS (XCUITest). Device farms for real devices. Challenges: device fragmentation, permissions, gestures, network, interruptions.

Java/C# mapping: Selenium mobile → Appium; platform-specific tools → Espresso/XCUITest.

## 🧪 Hands-on

1. Research: native vs hybrid vs web apps.
2. List 5 challenges of mobile testing.
3. Decide on a tool: Appium (cross-platform) for automation.

**Correct result:** can explain mobile testing landscape.

## 🤖 AI Prompt

```
You are a mobile QA tutor mentoring a Java/C# developer.

Explain mobile testing concepts in ~200 words: native vs hybrid vs web, Android vs iOS tools (UiAutomator2/Espresso/XCUITest), Appium (cross-platform), device farms, and 5 key challenges. Include a table: App type | Testing approach | Tool. Then give me an exercise: list 5 mobile testing challenges and decide on a tool for cross-platform automation. Provide a comparison, not a tutorial.
```

## ✅ Self-check

1. Native vs hybrid? *(Native = platform code; hybrid = web view in native shell)*
2. Why Appium? *(Cross-platform, same API for Android+iOS)*
3. One mobile challenge? *(Device fragmentation/gestures/permissions)*

## 📝 Notes to write

- App types:
- Tool decision:
- Challenges:

---

# 📅 DAY 65 — Appium Setup

## 📖 Learn

Appium: cross-platform mobile automation. Setup: install Node, Appium (`npm install -g appium`), drivers (`appium driver install uiautomator2`), Android Studio + emulator, or real device. Python client: `pip install Appium-Python-Client`.

Java/C# mapping: Selenium → Appium (same WebDriver protocol).

## 🧪 Hands-on

1. Install Node.js, Appium, uiautomator2 driver.
2. Install Android Studio; create an emulator.
3. `pip install Appium-Python-Client`
4. Start Appium server: `appium`
5. Verify connection.

**Correct result:** Appium server running; emulator ready.

## 🤖 AI Prompt

```
You are a mobile DevOps tutor mentoring a Java/C# developer.

Explain Appium setup in ~200 words: Node, Appium, drivers (uiautomator2), Android Studio/emulator, Python client. Include a table: Component | Install command | Verify. Then give me an exercise: install Appium + uiautomator2, create an emulator, install Python client, start server. Provide exact commands and expected output, not a tutorial.
```

## ✅ Self-check

1. How to install Appium? *(npm install -g appium)*
2. How to install driver? *(appium driver install uiautomator2)*
3. Python client package? *(Appium-Python-Client)*

## 📝 Notes to write

- Install commands:
- Emulator setup:
- Server status:

---

# 📅 DAY 66 — First Appium Test on Android

## 📖 Learn

First test: connect to Appium server with capabilities (platformName, deviceName, app, automationName), find element, interact. Use `webdriver.Remote("http://localhost:4723", caps)`.

Java/C# mapping: `RemoteWebDriver` → `webdriver.Remote`.

## 🧪 Hands-on

1. Download a demo APK (e.g. SauceDemo Android or a simple app).
2. Write a test: launch app, find login field, enter text, click login.
3. Run against emulator.
4. Capture screenshot on failure.

**Correct result:** app launches, test passes.

## 🤖 AI Prompt

```
You are an Appium tutor mentoring a Java/C# developer.

Explain first Appium test in ~200 words: capabilities (platformName, deviceName, app, automationName), webdriver.Remote, find_element, click, screenshot. Include a table: Capability | Example | Notes. Then give me an exercise: write a first test that launches an app, enters login, clicks login, captures screenshot. Provide code skeleton, not full implementation.
```

## ✅ Self-check

1. What is `automationName`? *(UiAutomator2 for Android)*
2. How to find element? *(driver.find_element("id", "..."))*
3. Appium server URL? *(http://localhost:4723)*

## 📝 Notes to write

- My first test:
- Capabilities used:
- Issues encountered:

---

# 📅 DAY 67 — UiAutomator2 Locators

## 📖 Learn

UiAutomator2 locators: `id` (resource-id), `accessibility id`, `xpath`, `class name`, `-android uiautomator` (text/instance). Best practice: accessibility id > id > xpath. Use Appium Inspector to find locators.

Java/C# mapping: `By.id/xpath` → Appium locators.

## 🧪 Hands-on

1. Install Appium Inspector.
2. Connect to running app; inspect elements.
3. Document locators for 5 elements (login, password, button, etc.).
4. Write tests using different locator strategies.

**Correct result:** locators documented and tested.

## 🤖 AI Prompt

```
You are an Appium tutor mentoring a Java/C# developer.

Explain UiAutomator2 locators in ~200 words: id, accessibility id, xpath, class name, -android uiautomator. Include a table: Locator | Example | Robustness. Then give me an exercise: use Appium Inspector to find 5 elements and document locators; write tests using 2 different strategies. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. Best locator? *(accessibility id > id > xpath)*
2. What is Appium Inspector? *(GUI tool to inspect elements)*
3. How to use -android uiautomator? *(driver.find_element("-android uiautomator", 'new UiSelector().text("Login")')*

## 📝 Notes to write

- My locators:
- Inspector usage:
- Strategy I'll use:

---

# 📅 DAY 68 — Gestures: Swipe, Scroll, Pinch

## 📖 Learn

Mobile gestures: swipe, scroll, pinch/zoom, long press, drag. Use `driver.swipe()`, `TouchAction`, or W3C Actions. Gestures are flaky; prefer scrolling to specific elements.

Java/C# mapping: no direct equivalent; Appium `TouchAction`/W3C actions.

## 🧪 Hands-on

1. Swipe vertically (scroll down a list).
2. Scroll to a specific element.
3. Long press an element.
4. Document gesture commands.

**Correct result:** gestures work; scroll-to-element preferred.

## 🤖 AI Prompt

```
You are an Appium tutor mentoring a Java/C# developer.

Explain mobile gestures in ~200 words: swipe, scroll, pinch/zoom, long press, drag; TouchAction vs W3C Actions. Include a table: Gesture | Command | When to use. Then give me an exercise: swipe to scroll a list, scroll to a specific element, long press. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. Why prefer scroll-to-element? *(More reliable than coordinates)*
2. `driver.swipe()` params? *(start_x, start_y, end_x, end_y, duration)*
3. One gesture flakiness cause? *(Coordinate sensitivity)*

## 📝 Notes to write

- My gestures:
- Reliability notes:
- Preferred approach:

---

# 📅 DAY 69 — Permissions and System Alerts

## 📖 Learn

Handle runtime permissions (camera, location, notifications) and system dialogs. Use `autoGrantPermissions: True` in caps, or handle dialogs manually. Also handle interruptions (incoming calls, low battery alerts).

Java/C# mapping: no direct equivalent; Appium capabilities.

## 🧪 Hands-on

1. Set `autoGrantPermissions: True` in capabilities.
2. Test with permission-denied scenario (manual).
3. Handle a system alert (e.g. "Allow notifications?").
4. Document permission strategies.

**Correct result:** permissions handled; dialogs dismissed.

## 🤖 AI Prompt

```
You are an Appium tutor mentoring a Java/C# developer.

Explain permissions and system alerts in ~200 words: autoGrantPermissions capability, manual dialog handling, interruption handling. Include a table: Scenario | Approach | Notes. Then give me an exercise: set autoGrantPermissions, test permission-denied, handle a system alert. Provide code snippets, not a full suite.
```

## ✅ Self-check

1. What does `autoGrantPermissions` do? *(Auto-accepts permission dialogs)*
2. How to handle a system alert manually? *(driver.find_element + click accept)*
3. One interruption test? *(Incoming call during app use)*

## 📝 Notes to write

- My permission strategy:
- Dialog handling:
- Interruption tests:

---

# 📅 DAY 70 — Mobile Page Object Model

## 📖 Learn

Mobile POM: screens as classes with locators and actions. Similar to web POM but with mobile-specific locators (accessibility id, resource-id). Use Appium driver instead of page.

Java/C# mapping: same POM pattern; `Page` → `Screen`.

## 🧪 Hands-on

Create `LoginScreen` class:
```python
class LoginScreen:
    def __init__(self, driver):
        self.driver = driver
        self.username = driver.find_element("accessibility id", "username")
        self.password = driver.find_element("accessibility id", "password")
        self.login_btn = driver.find_element("accessibility id", "login")
    def login(self, user, pwd):
        self.username.send_keys(user)
        self.password.send_keys(pwd)
        self.login_btn.click()
```
Write 2 tests.

**Correct result:** tests pass using mobile POM.

## 🤖 AI Prompt

```
You are an Appium/POM tutor mentoring a Java/C# developer.

Explain mobile Page Object Model in ~200 words: screen classes, locators (accessibility id/resource-id), action methods, driver vs page. Include a table: Web POM | Mobile POM. Then give me an exercise: create a LoginScreen POM for an Android app and write 2 tests. Provide the POM class skeleton and test structure, not the full suite.
```

## ✅ Self-check

1. Why mobile POM? *(Maintainability across screens)*
2. Locators differ how? *(accessibility id/resource-id instead of CSS)*
3. Driver vs page? *(Appium driver vs Playwright page)*

## 📝 Notes to write

- My LoginScreen POM:
- Tests:
- Conventions:

---

# 📅 DAY 71 — iOS/XCUITest Overview

## 📖 Learn

iOS testing: XCUITest (Apple's framework), Appium with XCUITest driver. Locators: accessibility id, predicate, class chain, xpath. Setup requires macOS + Xcode. Similar concepts to Android but different locators and capabilities.

Java/C# mapping: same Appium API; capabilities differ (`platformName: iOS`, `automationName: XCUITest`).

## 🧪 Hands-on

1. Research XCUITest vs UiAutomator2 differences.
2. List iOS-specific capabilities.
3. If macOS available: install Xcode, XCUITest driver, run one test.
4. Otherwise: document the setup and differences.

**Correct result:** can explain iOS setup and differences.

## 🤖 AI Prompt

```
You are an Appium/iOS tutor mentoring a Java/C# developer.

Explain iOS testing with XCUITest in ~200 words: XCUITest framework, Appium XCUITest driver, locators (accessibility id, predicate, class chain, xpath), capabilities, macOS/Xcode requirement. Include a table: Android (UiAutomator2) | iOS (XCUITest). Then give me an exercise: research differences, list iOS capabilities, and if possible run one test. Provide a comparison, not a full tutorial.
```

## ✅ Self-check

1. iOS requires? *(macOS + Xcode)*
2. iOS locator types? *(accessibility id, predicate, class chain, xpath)*
3. Appium driver for iOS? *(XCUITest)*

## 📝 Notes to write

- Android vs iOS differences:
- iOS capabilities:
- Setup notes:

---

# 📅 DAY 72 — Device Farms: BrowserStack/Sauce Labs/Firebase Test Lab

## 📖 Learn

Device farms run tests on real/remote devices. Integration: configure capabilities (remote URL, auth), run via CI, capture artifacts (logs, video, screenshots). Cost control: filter suites, run smoke only.

Java/C# mapping: same capabilities; CI integration similar.

## 🧪 Hands-on

1. Sign up for BrowserStack/Sauce Labs free trial.
2. Configure one test to run on a real device.
3. Run via CLI and capture artifacts.
4. Document config and cost considerations.

**Correct result:** test runs on remote device with artifacts.

## 🤖 AI Prompt

```
You are a mobile DevOps tutor mentoring a Java/C# developer.

Explain device farms in ~200 words: BrowserStack/Sauce Labs/Firebase Test Lab, remote capabilities, auth, parallel runs, artifacts, cost control. Include a table: Consideration | Why it matters | Best practice. Then give me an exercise: run one Appium test on a device farm, capture artifacts, document config. Provide config skeleton and commands, not a full setup.
```

## ✅ Self-check

1. Why device farms? *(Real devices, no hardware maintenance)*
2. How to control cost? *(Filter suites, run smoke only)*
3. What artifacts? *(Logs, video, screenshots)*

## 📝 Notes to write

- My device farm run:
- Config:
- Cost notes:

---

# 📅 DAY 73 — Mobile Mini Project: 5 Flows on an Emulator

## 🧪 Hands-on

Build a mobile test suite (5 flows) for a demo app:
1. Login (valid/invalid)
2. Navigate to product list
3. Add to cart
4. Checkout flow
5. Logout

Use POM, Allure, screenshots on failure.

**Deliverable:** `mobile-tests/` with POM + 5 tests + Allure.

## 🤖 AI Prompt

```
You are a mobile QA project coach mentoring a Java/C# developer.

Help me build a 5-flow mobile test suite (login, product list, add to cart, checkout, logout) with POM, Allure, screenshots on failure. Provide: folder structure, POM skeletons, test list with IDs, conftest.py. Do not write the full implementation; give structure and checklists.
```

## ✅ Self-check

Can you run all 5 on an emulator?

## 📝 Notes to write

- Folder structure:
- Test list:
- Run results:

---

# 📅 DAY 74 — Mobile Review

## 🧪 Hands-on

1. Review mobile suite: naming, POM, locators, flakiness.
2. Run 3 times to check stability.
3. Document gaps (iOS, device matrix, data setup).
4. Plan next steps.

**Correct result:** stable suite; gaps documented.

## 🤖 AI Prompt

```
You are a mobile QA reviewer mentoring a Java/C# developer.

Review my mobile test suite for: naming, POM, locator strategy, flakiness risks, data setup, CI readiness. Give a table: Issue | Risk | Fix. Then give 6 quiz questions on mobile testing with answers. Be practical.
```

## ✅ Self-check

1. What causes mobile flakiness? *(Gestures, timing, device differences)*
2. How to reduce it? *(Stable locators, waits, retry)*
3. One improvement? *(Better POM, data setup)*

## 📝 Notes to write

- Review findings:
- Stability (3 runs):
- Gaps:

---

# 📅 DAY 75 — Allure Reports Setup

## 📖 Learn

Allure: rich test reports with steps, attachments, history, trends. Python: `pytest --alluredir=allure-results`, then `allure serve allure-results` or `allure generate`. Add `@allure.step`, `@allure.feature`, `@allure.story` annotations.

Java/C# mapping: Allure works the same across languages.

## 🧪 Hands-on

1. `pip install allure-pytest`
2. Run tests with `--alluredir=allure-results`
3. `allure serve allure-results`
4. Add `@allure.step` and attachments (screenshots).

**Correct result:** Allure report opens in browser.

## 🤖 AI Prompt

```
You are an Allure reporting tutor mentoring a Java/C# developer.

Explain Allure reports in ~200 words: allure-pytest, --alluredir, allure serve/generate, annotations (@allure.step, @allure.feature, @allure.story), attachments. Include a table: Feature | How to use | Benefit. Then give me an exercise: run tests with Allure, add steps and screenshots, serve report. Provide commands and code snippets, not a tutorial.
```

## ✅ Self-check

1. How to generate report? *(allure serve allure-results)*
2. What are steps? *(@allure.step decorated functions)*
3. Why Allure? *(Rich reports with history/trends)*

## 📝 Notes to write

- My Allure setup:
- Annotations used:
- Report URL:

---

# 📅 DAY 76 — Screenshots on Failure via pytest Hook

## 📖 Learn

Auto-capture screenshots on test failure using pytest hooks (`pytest_runtest_makereport`). Attach to Allure report. Essential for debugging CI failures.

Java/C# mapping: TestNG `@AfterMethod` with screenshot → pytest hook.

## 🧪 Hands-on

1. Add `pytest_runtest_makereport` hook in `conftest.py`.
2. On failure, capture `page.screenshot()` and attach to Allure.
3. Test by intentionally failing a test.
4. Verify screenshot appears in Allure report.

**Correct result:** screenshot attached on failure.

## 🤖 AI Prompt

```
You are a pytest/Allure tutor mentoring a Java/C# developer.

Explain screenshots on failure via pytest hook in ~200 words: pytest_runtest_makereport, capturing screenshot, attaching to Allure, hook implementation. Include a table: Java/C# (TestNG @AfterMethod) | pytest hook. Then give me an exercise: implement the hook, fail a test intentionally, verify screenshot in Allure. Provide code skeleton, not full implementation.
```

## ✅ Self-check

1. Where to put the hook? *(conftest.py)*
2. When does it fire? *(After each test phase)*
3. How to attach to Allure? *(allure.attach.file(...))*

## 📝 Notes to write

- My hook code:
- Test failure screenshot:
- Allure attachment:

---

# 📅 DAY 77 — Logging and Debugging Tests

## 📖 Learn

Logging: use Python `logging` module with levels (DEBUG/INFO/WARNING/ERROR). Configure handlers (console, file). In tests, log key steps and failures. Debugging: `breakpoint()`, VS Code debugger, Playwright traces.

Java/C# mapping: `log4j`/`NLog` → `logging`; IDE debugger → VS Code/pdb.

## 🧪 Hands-on

1. Configure logging in `conftest.py` (level, format, handler).
2. Add log statements in a test and POM.
3. Debug a failing test with `breakpoint()` and Playwright trace.
4. Document debugging workflow.

**Correct result:** logs visible; debugging workflow documented.

## 🤖 AI Prompt

```
You are a Python debugging tutor mentoring a Java/C# developer.

Explain logging and debugging tests in ~200 words: logging module (levels, handlers, format), breakpoint()/pdb, VS Code debugger, Playwright traces. Include a table: Java/C# | Python. Then give me an exercise: configure logging in conftest, add logs to test/POM, debug a failure with breakpoint and trace. Provide code snippets, not a full tutorial.
```

## ✅ Self-check

1. Logging levels? *(DEBUG, INFO, WARNING, ERROR, CRITICAL)*
2. Why configure in conftest? *(Shared across tests)*
3. One debugging tool? *(breakpoint()/pdb/VS Code/trace)*

## 📝 Notes to write

- My logging config:
- Debug workflow:
- Tools used:

---

# 📅 DAY 78 — Test Organization and Naming Conventions

## 📖 Learn

Organize tests: folders by feature/type (`tests/ui/`, `tests/api/`, `tests/mobile/`), `conftest.py` per folder, naming: `test_<feature>_<scenario>.py`. Clear, consistent names improve maintainability.

Java/C# mapping: `src/test/java/...` → `tests/...`; TestNG groups → pytest markers.

## 🧪 Hands-on

1. Restructure your test suite into folders: `tests/ui/`, `tests/api/`, `tests/mobile/`.
2. Rename files/tests consistently.
3. Add markers (`@pytest.mark.smoke`, `@pytest.mark.regression`).
4. Run by marker: `pytest -m smoke`.

**Correct result:** organized suite; marker filtering works.

## 🤖 AI Prompt

```
You are a QA structure tutor mentoring a Java/C# developer.

Explain test organization and naming in ~200 words: folder structure (ui/api/mobile), conftest per folder, naming convention (test_<feature>_<scenario>), pytest markers (smoke/regression). Include a table: Java/C# (Maven src/test) | Python (tests/). Then give me an exercise: restructure a suite into folders, rename consistently, add markers, run by marker. Provide structure example, not a full tutorial.
```

## ✅ Self-check

1. Why markers? *(Filter tests by type: smoke/regression)*
2. How to run by marker? *(pytest -m smoke)*
3. One naming convention? *(test_<feature>_<scenario>)*

## 📝 Notes to write

- My folder structure:
- Markers used:
- Naming convention:

---

# 📅 DAY 79 — Data-Driven Testing

## 📖 Learn

Data-driven: external test data (CSV, JSON, Excel) fed into tests via parametrize. Read data in conftest or fixture; generate test cases dynamically. Keeps tests DRY and data maintainable.

Java/C# mapping: TestNG `@DataProvider` reading Excel → pytest parametrize with CSV.

## 🧪 Hands-on

1. Create `testdata/users.csv` with 5 rows.
2. Write a fixture that reads CSV and yields rows.
3. Parametrize a test with the fixture data.
4. Run and verify 5 cases.

**Correct result:** 5 data-driven test cases pass.

## 🤖 AI Prompt

```
You are a pytest tutor mentoring a Java/C# developer.

Explain data-driven testing in ~200 words: external data (CSV/JSON), fixtures reading data, parametrize with indirect, DRY benefits. Include a table: TestNG @DataProvider | pytest data-driven. Then give me an exercise: create users.csv, read via fixture, parametrize test, run 5 cases. Provide code skeleton, not full suite.
```

## ✅ Self-check

1. Why external data? *(Maintainability, non-dev can edit)*
2. How to feed CSV to tests? *(Fixture + parametrize with indirect=True)*
3. One benefit? *(DRY — data separate from code)*

## 📝 Notes to write

- My CSV data:
- Fixture code:
- Run results:

---

# 📅 DAY 80 — Environment Management

## 📖 Learn

Manage environments (dev/staging/prod) via `.env`, config files, and CI variables. Switch with `ENV` variable. Validate config at startup (fail fast). Never commit secrets.

Java/C# mapping: `appsettings.{env}.json` → `.env`/config; `IConfiguration` → `os.environ`/dotenv.

## 🧪 Hands-on

1. Create `.env.dev`, `.env.staging` (or use `ENV` to select).
2. Load config based on `ENV`.
3. Validate required keys; fail fast if missing.
4. Run tests against dev and staging.

**Correct result:** env switching works; missing config fails clearly.

## 🤖 AI Prompt

```
You are a QA config tutor mentoring a Java/C# developer.

Explain environment management in ~200 words: .env files, ENV variable, config loading, validation (fail fast), dev/staging/prod switching. Include a table: Approach | Best for | Security. Then give me an exercise: create .env.dev/.env.staging, load based on ENV, validate required keys, run tests against both. Provide code skeleton, not full suite.
```

## ✅ Self-check

1. How to switch env? *(ENV=staging pytest)*
2. Why fail fast? *(Catch config errors early)*
3. What to validate? *(Required keys present and valid)*

## 📝 Notes to write

- My env config:
- Switching command:
- Validation:

---

# 📅 DAY 81 — GitHub Actions Basics

## 📖 Learn

GitHub Actions: CI/CD platform. Workflow YAML in `.github/workflows/`. Triggers: `on: [push, pull_request]`. Jobs, steps, `uses` (actions), `run` (commands). Secrets via `${{ secrets.X }}`.

Java/C# mapping: Jenkins/GitLab CI → GitHub Actions; `pipeline` → `workflow`.

## 🧪 Hands-on

1. Create `.github/workflows/tests.yml`.
2. Trigger on push and PR.
3. Job: checkout, setup Python, install deps, run pytest.
4. Push and verify run.

**Correct result:** workflow runs on push.

## 🤖 AI Prompt

```
You are a CI/CD tutor mentoring a Java/C# developer.

Explain GitHub Actions basics in ~200 words: workflow YAML, triggers (push/PR/schedule), jobs, steps, uses/run, secrets. Include a table: Concept | YAML key | Example. Then give me an exercise: create .github/workflows/tests.yml that runs pytest on push/PR. Provide the YAML skeleton, not a full pipeline.
```

## ✅ Self-check

1. Where do workflows live? *(.github/workflows/)*
2. How to use secrets? *(${{ secrets.NAME }})*
3. `uses` vs `run`? *(uses = action; run = shell command)*

## 📝 Notes to write

- My workflow YAML:
- Trigger config:
- First run result:

---

# 📅 DAY 82 — Running Tests in CI

## 📖 Learn

CI-specific: headless mode, browser installation (`playwright install`), artifacts (upload screenshots/traces), caching (pip cache), matrix (multiple browsers/OS). Fail fast; report results.

Java/C# mapping: same CI concepts; Maven/Gradle in CI → pip/playwright in CI.

## 🧪 Hands-on

1. Update workflow: add `playwright install`, headless run.
2. Upload artifacts (screenshots, traces) on failure.
3. Add pip caching.
4. Run on push; verify artifacts.

**Correct result:** CI runs tests; artifacts uploaded on failure.

## 🤖 AI Prompt

```
You are a CI/CD tutor mentoring a Java/C# developer.

Explain running tests in CI in ~200 words: headless mode, browser install, artifacts (upload/download), caching, matrix. Include a table: CI concern | Solution | YAML snippet. Then give me an exercise: update workflow to install browsers, run headless, upload artifacts on failure, cache pip. Provide YAML snippets, not a full pipeline.
```

## ✅ Self-check

1. Why headless in CI? *(No display; faster)*
2. How to upload artifacts? *(actions/upload-artifact)*
3. Why cache? *(Faster installs)*

## 📝 Notes to write

- My CI workflow:
- Artifacts:
- Caching:

---

# 📅 DAY 83 — Phase 2 Mini Project: Full Suite (Web + API + Mobile, Allure, CI)

## 🧪 Hands-on

Build a complete test suite:
- Web: 15 SauceDemo tests (POM)
- API: 10 ReqRes/JSONPlaceholder tests (schema validation)
- Mobile: 5 flows on emulator
- Allure reporting
- GitHub Actions CI

**Deliverable:** repo with all suites + Allure + CI passing.

## 🤖 AI Prompt

```
You are a QA project coach mentoring a Java/C# developer.

Help me build a complete test suite (web 15 + API 10 + mobile 5, Allure, CI) over this phase. Provide: folder structure, per-suite test lists, conftest.py per folder, CI workflow. Do not write full implementation; give structure and checklists.
```

## ✅ Self-check

Can you run all suites locally and in CI?

## 📝 Notes to write

- Folder structure:
- Test counts:
- CI result:

---

# 📅 DAY 84 — Phase 2 Assessment

## 🧪 Hands-on

Self-quiz (25 questions) on web (Playwright), API (requests/pytest), mobile (Appium), Allure, CI. Score and revisit. Milestone: working test suite with UI + API + Mobile tests and HTML reports running in CI.

## 🤖 AI Prompt

```
You are a Phase 2 examiner. I know basic Java and C# and some manual QA; I'm learning QA automation with AI.

Ask me 25 questions one at a time on Playwright (locators/actions/assertions/POM), API testing (requests/pytest/schema/auth), mobile (Appium/locators/gestures), Allure, and CI (GitHub Actions). Give brief feedback after each; at the end give a score and a personalized study list. Start with question 1.
```

## ✅ Milestone

✅ You have a working test suite with UI + API + Mobile tests and HTML reports running in CI.

---

## 📌 Phase 2 Key Takeaways

- Playwright > Selenium for new projects (auto-wait, faster, better API)
- POM is essential for maintainable suites
- pytest fixtures + parametrize = powerful test design
- Always capture screenshots/videos/traces on failure
- Allure gives rich, shareable reports
- CI integration is non-negotiable for real-world QA
- Mobile: risk-based matrix; device farms cost/time; avoid flakes

---
*Next: [Phase 3 — AI Fundamentals](../phase-3-ai-fundamentals.md)*
