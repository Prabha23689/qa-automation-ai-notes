# Phase 2 — Test Frameworks: Web + API + Mobile (Days 43–84)

> **Goal:** Automate UI, API, and Mobile tests with modern tools.  
> **Time:** ~1.5 hrs/day weekdays, 3 hrs/day weekends.

---

## 🌐 WEB AUTOMATION (Playwright) — Days 43–56

### Day 43 — Playwright Setup & First Test

**Topic:** Install Playwright, write first test, run it.

**Practice:**
```python
# test_first.py
from playwright.sync_api import sync_playwright

def test_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://playwright.dev")
        assert "Playwright" in page.title()
        browser.close()
```

**Self-Check:**
1. Q: What is headless mode? → A: Browser runs without UI (faster, for CI)
2. Q: sync vs async API? → A: sync = simpler; async = for high concurrency

---

### Day 44 — Locators: CSS, XPath, Role-based

**Topic:** Different locator strategies; best practices.

**Practice:**
```python
page.locator("#username").fill("user")
page.locator("button:has-text('Login')").click()
page.get_by_role("button", name="Submit").click()
page.get_by_text("Welcome").is_visible()
```

**Self-Check:**
1. Q: Best locator strategy? → A: Role-based > text > CSS > XPath
2. Q: Why avoid XPath when possible? → A: Brittle, slow, hard to read

---

### Day 45 — Actions: click, fill, select, hover, drag

**Topic:** All user actions in Playwright.

**Practice:**
- Automate: fill form, select dropdown, check checkbox, hover menu, drag element

**Self-Check:**
1. Q: `fill` vs `type`? → A: fill = clear + set; type = keystroke by keystroke

---

### Day 46 — Assertions & Auto-waiting

**Topic:** Playwright assertions; auto-waiting concept.

**Practice:**
```python
from playwright.sync_api import expect
expect(page.locator("#msg")).to_have_text("Success")
expect(page).to_have_url("**/dashboard")
expect(page.locator(".item")).to_have_count(5)
```

**Self-Check:**
1. Q: What is auto-waiting? → A: Playwright waits for elements to be actionable before performing action
2. Q: expect vs assert? → A: expect = auto-retrying assertions; assert = one-time check

---

### Day 47 — Page Object Model (POM)

**Topic:** POM design pattern for maintainable tests.

**Practice:**
```python
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_btn = page.locator("#login")

    def login(self, user, pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.login_btn.click()
```

**Self-Check:**
1. Q: Why POM? → A: Separates page structure from test logic; easier maintenance

---

### Day 48 — pytest-playwright Integration

**Topic:** Using pytest with Playwright fixtures.

**Practice:**
```python
# conftest.py
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        yield page
        browser.close()

# test_login.py
def test_login(page):
    page.goto("https://saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    assert "inventory" in page.url
```

**Self-Check:**
1. Q: What is conftest.py? → A: Shared fixtures/config for pytest

---

### Day 49 — Screenshots, Videos, Traces

**Topic:** Capturing evidence on failure.

**Practice:**
```python
page.screenshot(path="screenshot.png", full_page=True)
context = browser.new_context(record_video_dir="videos/")
# Trace
context.tracing.start(screenshots=True, snapshots=True)
context.tracing.stop(path="trace.zip")
```

**Self-Check:**
1. Q: How to view trace? → A: `playwright show-trace trace.zip`

---

### Day 50 — Parallel Execution & Retries

**Topic:** pytest-xdist, retries, flaky handling.

**Practice:**
```bash
pytest -n 4  # 4 parallel workers
pytest --reruns 2  # retry failed tests
```

**Self-Check:**
1. Q: pytest-xdist flag? → A: `-n <workers>`

---

### Day 51 — Handling Alerts, Frames, Windows

**Topic:** Dialogs, iframes, multiple tabs.

**Practice:**
```python
page.on("dialog", lambda d: d.accept())
frame = page.frame_locator("#iframe")
frame.locator("button").click()
with page.expect_popup() as popup_info:
    page.click("a[target='_blank']")
new_page = popup_info.value
```

---

### Day 52 — Network Interception & Mocking

**Topic:** Intercept requests, mock responses.

**Practice:**
```python
page.route("**/api/users", lambda route: route.fulfill(json={"name": "Mocked"}))
```

**Self-Check:**
1. Q: Why mock network? → A: Test edge cases, speed up tests, avoid real backend

---

### Day 53 — Visual Testing Basics

**Topic:** Screenshot comparison.

**Practice:**
```python
expect(page).to_have_screenshot("homepage.png")
```

---

### Day 54 — Test Data & Environment Config

**Topic:** .env files, config files, environment switching.

**Practice:**
- Use `python-dotenv` to load BASE_URL, credentials from `.env`

---

### Day 55 — Mini Project: SauceDemo Full Suite

**Topic:** 15 test cases covering login, inventory, cart, checkout.

**Practice:**
- Build POM for all pages
- Add Allure reporting
- Run in CI locally

---

### Day 56 — Web Automation Review

**Topic:** Consolidate; debug a failing test suite.

---

## 🔌 API TESTING — Days 57–63

### Day 57 — REST Concepts & Status Codes

**Topic:** HTTP methods, status codes, headers, REST principles.

**Practice:** Memorize status codes: 200, 201, 204, 400, 401, 403, 404, 500.

---

### Day 58 — requests Library Deep Dive

**Topic:** GET/POST/PUT/DELETE, headers, params, body.

**Practice:**
```python
import requests
resp = requests.post("https://reqres.in/api/users", json={"name": "QA"})
assert resp.status_code == 201
assert resp.json()["name"] == "QA"
```

---

### Day 59 — API Testing with pytest

**Topic:** Structured API test suite.

**Practice:**
```python
def test_get_user():
    resp = requests.get("https://reqres.in/api/users/2")
    assert resp.status_code == 200
    assert "email" in resp.json()["data"]
```

---

### Day 60 — Schema Validation

**Topic:** JSON Schema validation with jsonschema.

**Practice:**
```python
from jsonschema import validate
schema = {"type": "object", "required": ["id", "name"]}
validate(instance=resp.json(), schema=schema)
```

---

### Day 61 — Authentication: Bearer, OAuth, API Keys

**Topic:** Auth patterns in API testing.

**Practice:**
- Test an API requiring Bearer token
- Test OAuth flow (client credentials)

---

### Day 62 — Postman & Newman Basics

**Topic:** Postman collections, environments, Newman CLI.

**Practice:**
- Create a Postman collection with 5 requests
- Run with Newman: `newman run collection.json`

---

### Day 63 — API Mini Project

**Topic:** 10 API tests against ReqRes/JSONPlaceholder with schema validation + Allure.

---

## 📱 MOBILE TESTING (Appium) — Days 64–77

### Day 64 — Mobile Testing Concepts

**Topic:** Native vs hybrid vs web; Android vs iOS; device farms.

---

### Day 65 — Appium Setup

**Topic:** Install Appium, Android Studio, emulator.

**Practice:**
```bash
npm install -g appium
appium driver install uiautomator2
```

---

### Day 66 — First Appium Test (Android)

**Topic:** Launch app, find element, interact.

**Practice:**
```python
from appium import webdriver
caps = {
    "platformName": "Android",
    "deviceName": "emulator-5554",
    "app": "/path/to/app.apk",
    "automationName": "UiAutomator2"
}
driver = webdriver.Remote("http://localhost:4723", caps)
driver.find_element("id", "com.app:id/login").click()
```

---

### Day 67 — Locators: UiAutomator2

**Topic:** id, accessibility id, xpath, class name.

---

### Day 68 — Gestures: Swipe, Scroll, Pinch

**Topic:** Mobile-specific gestures.

**Practice:**
```python
from appium.webdriver.common.touch_action import TouchAction
# swipe
driver.swipe(start_x, start_y, end_x, end_y, duration)
```

---

### Day 69 — Handling Permissions & Alerts

**Topic:** Runtime permissions, system dialogs.

---

### Day 70 — Mobile POM

**Topic:** Page Object Model for mobile screens.

---

### Day 71 — iOS Basics (XCUITest)

**Topic:** Overview of iOS testing; differences from Android.

---

### Day 72 — Device Farms: BrowserStack / Sauce Labs

**Topic:** Cloud mobile testing.

**Practice:**
- Run one test on BrowserStack free tier

---

### Day 73 — Mobile Mini Project

**Topic:** 5 mobile flows on Android emulator (login, scroll list, form fill, swipe, back navigation).

---

### Day 74 — Mobile Review

---

## 📊 REPORTING & CI BASICS — Days 75–84

### Day 75 — Allure Reports

**Topic:** Setup Allure, generate reports.

**Practice:**
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

---

### Day 76 — Screenshots on Failure

**Topic:** Auto-capture screenshots in pytest.

**Practice:** Add hook in conftest.py to capture screenshot on failure.

---

### Day 77 — Logging & Debugging Tests

**Topic:** Python logging, test debugging.

---

### Day 78 — Test Organization & Naming

**Topic:** Folder structure, naming conventions.

**Practice:**
```
tests/
├── ui/
│   ├── pages/
│   └── test_login.py
├── api/
│   └── test_users.py
├── mobile/
└── conftest.py
```

---

### Day 79 — Data-Driven Testing

**Topic:** External test data (CSV, JSON, Excel).

**Practice:**
- Read test data from CSV using pytest parametrize

---

### Day 80 — Environment Management

**Topic:** .env, config files, environment switching (dev/staging/prod).

---

### Day 81 — GitHub Actions Basics

**Topic:** Workflow YAML, triggers, jobs, steps.

**Practice:**
```yaml
# .github/workflows/tests.yml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: playwright install
      - run: pytest
```

---

### Day 82 — Running Tests in CI

**Topic:** Headless mode, browser install in CI, artifacts.

---

### Day 83 — Phase 2 Mini Project

**Topic:** Full suite: Web (15) + API (10) + Mobile (5) + Allure + GitHub Actions.

---

### Day 84 — Phase 2 Assessment

**Milestone:** ✅ You have a working test suite with UI + API + Mobile tests and HTML reports running in CI.

---

## 📌 Phase 2 Key Takeaways
- Playwright > Selenium for new projects (auto-wait, faster, better API)
- POM is essential for maintainable suites
- pytest fixtures + parametrize = powerful test design
- Always capture screenshots/videos on failure
- CI integration is non-negotiable for real-world QA

---
*Next: [Phase 3 — AI Fundamentals](phase-3-ai-fundamentals.md)*
