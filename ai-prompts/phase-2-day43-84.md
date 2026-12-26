# Phase 2 AI Prompts (Days 43–84)

Each prompt is copy-paste ready. Replace `<placeholders>`.

---

## How to use

- Paste the prompt for the day you're studying into ChatGPT / Claude / Gemini / Copilot / Cursor / Antigravity.
- Replace `<placeholders>` with your specifics.
- If output is too generic, add: "Ask me clarifying questions before answering."
- Always **review** AI output; it can be wrong, outdated, or unsafe.

---

## Day 43 — Playwright Setup and First Test

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright setup and first test in ~200 words: install commands, sync vs async API, headless mode, basic navigation/assertion. Include a table: Selenium (Java) | Playwright (Python). Then give me an exercise: install Playwright, write a first test that opens playwright.dev and asserts the title. Provide the code skeleton and expected output, not the full script.
```

## Day 44 — Locators: CSS, XPath, Role, Text

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright locators in ~200 words: CSS, XPath, role-based (get_by_role), text (get_by_text), label, placeholder, test-id. Include a table: Strategy | Example | When to use | Robustness. Then give me an exercise: on SauceDemo, locate the login button using 4 strategies and document which is most robust. Provide the locator code snippets, not a full test.
```

## Day 45 — Actions: Click, Fill, Select, Hover, Drag

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright actions in ~200 words: click, fill, type, select_option, check/uncheck, hover, drag_to, press, set_input_files. Include a table: Action | Use case | Auto-wait? Then give me an exercise: automate a form (fill, select, check, hover, drag) on a demo site. Provide code snippets, not a full test.
```

## Day 46 — Assertions and Auto-Waiting

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain Playwright assertions and auto-waiting in ~200 words: expect() web-first assertions (to_have_text, to_be_visible, to_have_count, to_have_url, to_have_attribute), auto-retrying, custom timeouts, and how auto-waiting works for actions. Include a table: Java/C# (Assert/WebDriverWait) | Playwright. Then give me an exercise: write 5 assertions and observe auto-waiting by removing an explicit wait. Provide code snippets, not a full test.
```

## Day 47 — Page Object Model

```
You are a Playwright/POM tutor mentoring a Java/C# developer.

Explain Page Object Model in ~200 words: structure (locators as attributes, action methods), benefits (maintainability, reusability), and how it maps to Java/C# PageFactory. Then give me an exercise: create a LoginPage POM for SauceDemo with login(user,pwd) and write 2 tests using it. Provide the POM class skeleton and test structure, not the full suite.
```

## Day 48 — pytest-playwright Integration and conftest

```
You are a pytest/Playwright tutor mentoring a Java/C# developer.

Explain pytest-playwright integration in ~200 words: fixtures (page, context, browser, browser_name), conftest.py, overriding fixtures, running with --browser. Include a table: TestNG (@BeforeMethod) | pytest-playwright. Then give me an exercise: create conftest.py with a page fixture setting base URL, write a test, run with --browser chromium. Provide skeleton, not full suite.
```

## Day 49 — Screenshots, Videos, and Traces

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain screenshots, videos, and traces in ~200 words: page.screenshot(), record_video_dir, context.tracing.start/stop, playwright show-trace. Include a table: Artifact | When to capture | How to view. Then give me an exercise: capture screenshot on failure via pytest hook, record video, enable trace, view with show-trace. Provide code snippets, not a full suite.
```

## Day 50 — Parallel Execution and Retries

```
You are a pytest tutor mentoring a Java/C# developer.

Explain parallel execution and retries in ~200 words: pytest-xdist (-n), pytest-rerunfailures (--reruns), combining, and independence requirement. Include a table: Tool/Flag | Purpose | Caution. Then give me an exercise: run tests with -n 4, time it, retry a flaky test with --reruns 2, combine both. Provide commands and expected output, not a tutorial.
```

## Day 51 — Alerts, Frames, and Multiple Windows

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain alerts, frames, and multiple windows in ~200 words: page.on("dialog"), frame_locator, expect_popup. Include a table: Java/C# (Selenium) | Playwright (Python). Then give me an exercise: handle an alert, interact inside an iframe, and open a new tab. Provide code snippets, not a full test.
```

## Day 52 — Network Interception and Mocking

```
You are a Playwright tutor mentoring a Java/C# developer.

Explain network interception and mocking in ~200 words: page.route(), route.fulfill(), route.abort(), route.continue_(), mocking responses, blocking resources. Include a table: Use case | Method | Example. Then give me an exercise: mock an API to return custom JSON, simulate a 500, block images for speed. Provide code snippets, not a full test.
```

## Day 53 — Visual Regression Basics

```
You are a Playwright/visual testing tutor mentoring a Java/C# developer.

Explain visual regression in ~200 words: to_have_screenshot, baseline/update-snapshots, tools (Percy/Applitools/BackstopJS), and flaky causes (animations, dynamic content, fonts). Include a table: Approach | Pros | Cons. Then give me an exercise: write a visual test, create baseline, update on change, note flaky causes. Provide code snippets, not a full suite.
```

## Day 54 — Test Data and Environment Configuration

```
You are a QA config tutor mentoring a Java/C# developer.

Explain test data and environment config in ~200 words: .env files, python-dotenv, .env.example, config files, environment variables, .gitignore. Include a table: Approach | Best for | Security. Then give me an exercise: create .env with BASE_URL/USERNAME/PASSWORD, .env.example, load in tests, gitignore .env. Provide code snippets, not a full suite.
```

## Day 55 — Mini Project: SauceDemo Full Suite (15 Tests)

```
You are a QA project coach mentoring a Java/C# developer.

Help me build a SauceDemo test suite (15 tests) with POM (Login/Inventory/Cart/Checkout pages), Allure reporting, and screenshots on failure. Provide: folder structure, POM class skeletons, test list with IDs, and a conftest.py. Do not write the full implementation; give structure and checklists.
```

## Day 56 — Web Automation Review and Debugging

```
You are a Playwright code reviewer mentoring a Java/C# developer.

Review my SauceDemo suite for: naming, POM correctness, assertion quality, wait strategy, flakiness risk. Give a table: Issue | Severity | Fix. Then give me 3 debugging scenarios (broken locator, timing, assertion) with how to diagnose each using traces/screenshots. Be practical.
```

## Day 57 — REST Concepts and Status Codes

```
You are an API testing tutor mentoring a Java/C# developer.

Explain REST concepts and status codes in ~200 words: HTTP methods (GET/POST/PUT/PATCH/DELETE), status codes (200,201,204,400,401,403,404,422,500), headers, params, body. Include a table: Status code | Meaning | When to use. Then give me an exercise: hit JSONPlaceholder with GET/POST/PUT/DELETE and document request/response. Provide expected status codes, not a full tutorial.
```

## Day 58 — requests Library Deep Dive

```
You are a Python API tutor mentoring a Java/C# developer.

Explain requests deep dive in ~200 words: Session, auth (Basic/Bearer), timeouts, retries (urllib3.Retry), streaming, file upload, cookies. Include a table: Feature | How to use | Example. Then give me an exercise: use Session with Bearer auth, configure retries for 5xx, download a file with streaming. Provide code snippets, not a full script.
```

## Day 59 — API Tests with pytest

```
You are an API testing tutor mentoring a Java/C# developer.

Explain API tests with pytest in ~200 words: fixtures (base_url, auth), test structure, assertions (status, body, headers, timing), parametrize. Include a table: RestAssured (Java) | pytest+requests. Then give me an exercise: write 5 API tests (GET/POST/PUT/DELETE) with fixtures and assertions, run with Allure. Provide skeleton, not full suite.
```

## Day 60 — JSON Schema Validation

```
You are an API testing tutor mentoring a Java/C# developer.

Explain JSON Schema validation in ~200 words: jsonschema library, validate(), schema definition (type, required, properties), error messages. Include a table: Validation level | What it checks | Example. Then give me an exercise: define a user schema, validate a real API response, and test an invalid response. Provide schema skeleton and validation code, not full suite.
```

## Day 61 — Authentication: Bearer, OAuth, API Keys

```
You are an API security tutor mentoring a Java/C# developer.

Explain API authentication in ~200 words: API key, Bearer token, OAuth 2.0 (client credentials, auth code), token storage (env vars/secrets), refresh. Include a table: Auth type | Header/Param | Use case. Then give me an exercise: test Bearer, OAuth client credentials, and API key auth against demo APIs. Provide code snippets, not full suite.
```

## Day 62 — Postman and Newman Basics

```
You are an API testing tutor mentoring a Java/C# developer.

Explain Postman and Newman in ~200 words: collections, environments, tests, pre-request scripts, Newman CLI, CI integration, HTML reports. Include a table: Feature | Postman (GUI) | Newman (CLI). Then give me an exercise: create a 5-request collection with tests and environment, run with Newman, generate HTML report. Provide commands and structure, not a tutorial.
```

## Day 63 — API Mini Project: 10 Tests with Schema Validation and Allure

```
You are an API QA project coach mentoring a Java/C# developer.

Help me build a 10-test API suite against ReqRes/JSONPlaceholder with: GET (list+single), POST, PUT, DELETE, schema validation, error cases (404,400), Allure reporting. Provide: folder structure, test list with IDs, schema skeletons, conftest.py. Do not write the full implementation; give structure and checklists.
```

## Day 64 — Mobile Testing Concepts

```
You are a mobile QA tutor mentoring a Java/C# developer.

Explain mobile testing concepts in ~200 words: native vs hybrid vs web, Android vs iOS tools (UiAutomator2/Espresso/XCUITest), Appium (cross-platform), device farms, and 5 key challenges. Include a table: App type | Testing approach | Tool. Then give me an exercise: list 5 mobile testing challenges and decide on a tool for cross-platform automation. Provide a comparison, not a tutorial.
```

## Day 65 — Appium Setup

```
You are a mobile DevOps tutor mentoring a Java/C# developer.

Explain Appium setup in ~200 words: Node, Appium, drivers (uiautomator2), Android Studio/emulator, Python client. Include a table: Component | Install command | Verify. Then give me an exercise: install Appium + uiautomator2, create an emulator, install Python client, start server. Provide exact commands and expected output, not a tutorial.
```

## Day 66 — First Appium Test on Android

```
You are an Appium tutor mentoring a Java/C# developer.

Explain first Appium test in ~200 words: capabilities (platformName, deviceName, app, automationName), webdriver.Remote, find_element, click, screenshot. Include a table: Capability | Example | Notes. Then give me an exercise: write a first test that launches an app, enters login, clicks login, captures screenshot. Provide code skeleton, not full implementation.
```

## Day 67 — UiAutomator2 Locators

```
You are an Appium tutor mentoring a Java/C# developer.

Explain UiAutomator2 locators in ~200 words: id, accessibility id, xpath, class name, -android uiautomator. Include a table: Locator | Example | Robustness. Then give me an exercise: use Appium Inspector to find 5 elements and document locators; write tests using 2 different strategies. Provide code snippets, not a full suite.
```

## Day 68 — Gestures: Swipe, Scroll, Pinch

```
You are an Appium tutor mentoring a Java/C# developer.

Explain mobile gestures in ~200 words: swipe, scroll, pinch/zoom, long press, drag; TouchAction vs W3C Actions. Include a table: Gesture | Command | When to use. Then give me an exercise: swipe to scroll a list, scroll to a specific element, long press. Provide code snippets, not a full suite.
```

## Day 69 — Permissions and System Alerts

```
You are an Appium tutor mentoring a Java/C# developer.

Explain permissions and system alerts in ~200 words: autoGrantPermissions capability, manual dialog handling, interruption handling. Include a table: Scenario | Approach | Notes. Then give me an exercise: set autoGrantPermissions, test permission-denied, handle a system alert. Provide code snippets, not a full suite.
```

## Day 70 — Mobile Page Object Model

```
You are an Appium/POM tutor mentoring a Java/C# developer.

Explain mobile Page Object Model in ~200 words: screen classes, locators (accessibility id/resource-id), action methods, driver vs page. Include a table: Web POM | Mobile POM. Then give me an exercise: create a LoginScreen POM for an Android app and write 2 tests. Provide the POM class skeleton and test structure, not the full suite.
```

## Day 71 — iOS/XCUITest Overview

```
You are an Appium/iOS tutor mentoring a Java/C# developer.

Explain iOS testing with XCUITest in ~200 words: XCUITest framework, Appium XCUITest driver, locators (accessibility id, predicate, class chain, xpath), capabilities, macOS/Xcode requirement. Include a table: Android (UiAutomator2) | iOS (XCUITest). Then give me an exercise: research differences, list iOS capabilities, and if possible run one test. Provide a comparison, not a full tutorial.
```

## Day 72 — Device Farms: BrowserStack/Sauce Labs/Firebase Test Lab

```
You are a mobile DevOps tutor mentoring a Java/C# developer.

Explain device farms in ~200 words: BrowserStack/Sauce Labs/Firebase Test Lab, remote capabilities, auth, parallel runs, artifacts, cost control. Include a table: Consideration | Why it matters | Best practice. Then give me an exercise: run one Appium test on a device farm, capture artifacts, document config. Provide config skeleton and commands, not a full setup.
```

## Day 73 — Mobile Mini Project: 5 Flows on an Emulator

```
You are a mobile QA project coach mentoring a Java/C# developer.

Help me build a 5-flow mobile test suite (login, product list, add to cart, checkout, logout) with POM, Allure, screenshots on failure. Provide: folder structure, POM skeletons, test list with IDs, conftest.py. Do not write the full implementation; give structure and checklists.
```

## Day 74 — Mobile Review

```
You are a mobile QA reviewer mentoring a Java/C# developer.

Review my mobile test suite for: naming, POM, locator strategy, flakiness risks, data setup, CI readiness. Give a table: Issue | Risk | Fix. Then give 6 quiz questions on mobile testing with answers. Be practical.
```

## Day 75 — Allure Reports Setup

```
You are an Allure reporting tutor mentoring a Java/C# developer.

Explain Allure reports in ~200 words: allure-pytest, --alluredir, allure serve/generate, annotations (@allure.step, @allure.feature, @allure.story), attachments. Include a table: Feature | How to use | Benefit. Then give me an exercise: run tests with Allure, add steps and screenshots, serve report. Provide commands and code snippets, not a tutorial.
```

## Day 76 — Screenshots on Failure via pytest Hook

```
You are a pytest/Allure tutor mentoring a Java/C# developer.

Explain screenshots on failure via pytest hook in ~200 words: pytest_runtest_makereport, capturing screenshot, attaching to Allure, hook implementation. Include a table: Java/C# (TestNG @AfterMethod) | pytest hook. Then give me an exercise: implement the hook, fail a test intentionally, verify screenshot in Allure. Provide code skeleton, not full implementation.
```

## Day 77 — Logging and Debugging Tests

```
You are a Python debugging tutor mentoring a Java/C# developer.

Explain logging and debugging tests in ~200 words: logging module (levels, handlers, format), breakpoint()/pdb, VS Code debugger, Playwright traces. Include a table: Java/C# | Python. Then give me an exercise: configure logging in conftest, add logs to test/POM, debug a failure with breakpoint and trace. Provide code snippets, not a full tutorial.
```

## Day 78 — Test Organization and Naming Conventions

```
You are a QA structure tutor mentoring a Java/C# developer.

Explain test organization and naming in ~200 words: folder structure (ui/api/mobile), conftest per folder, naming convention (test_<feature>_<scenario>), pytest markers (smoke/regression). Include a table: Java/C# (Maven src/test) | Python (tests/). Then give me an exercise: restructure a suite into folders, rename consistently, add markers, run by marker. Provide structure example, not a full tutorial.
```

## Day 79 — Data-Driven Testing

```
You are a pytest tutor mentoring a Java/C# developer.

Explain data-driven testing in ~200 words: external data (CSV/JSON), fixtures reading data, parametrize with indirect, DRY benefits. Include a table: TestNG @DataProvider | pytest data-driven. Then give me an exercise: create users.csv, read via fixture, parametrize test, run 5 cases. Provide code skeleton, not full suite.
```

## Day 80 — Environment Management

```
You are a QA config tutor mentoring a Java/C# developer.

Explain environment management in ~200 words: .env files, ENV variable, config loading, validation (fail fast), dev/staging/prod switching. Include a table: Approach | Best for | Security. Then give me an exercise: create .env.dev/.env.staging, load based on ENV, validate required keys, run tests against both. Provide code skeleton, not full suite.
```

## Day 81 — GitHub Actions Basics

```
You are a CI/CD tutor mentoring a Java/C# developer.

Explain GitHub Actions basics in ~200 words: workflow YAML, triggers (push/PR/schedule), jobs, steps, uses/run, secrets. Include a table: Concept | YAML key | Example. Then give me an exercise: create .github/workflows/tests.yml that runs pytest on push/PR. Provide the YAML skeleton, not a full pipeline.
```

## Day 82 — Running Tests in CI

```
You are a CI/CD tutor mentoring a Java/C# developer.

Explain running tests in CI in ~200 words: headless mode, browser install, artifacts (upload/download), caching, matrix. Include a table: CI concern | Solution | YAML snippet. Then give me an exercise: update workflow to install browsers, run headless, upload artifacts on failure, cache pip. Provide YAML snippets, not a full pipeline.
```

## Day 83 — Phase 2 Mini Project: Full Suite (Web + API + Mobile, Allure, CI)

```
You are a QA project coach mentoring a Java/C# developer.

Help me build a complete test suite (web 15 + API 10 + mobile 5, Allure, CI) over this phase. Provide: folder structure, per-suite test lists, conftest.py per folder, CI workflow. Do not write full implementation; give structure and checklists.
```

## Day 84 — Phase 2 Assessment

```
You are a Phase 2 examiner. I know basic Java and C# and some manual QA; I'm learning QA automation with AI.

Ask me 25 questions one at a time on Playwright (locators/actions/assertions/POM), API testing (requests/pytest/schema/auth), mobile (Appium/locators/gestures), Allure, and CI (GitHub Actions). Give brief feedback after each; at the end give a score and a personalized study list. Start with question 1.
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
