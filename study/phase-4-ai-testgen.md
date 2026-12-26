# Phase 4 — AI-Assisted Test Generation (Days 113–140)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web, API, and mobile.
> **Daily time:** ~1.5–2 hrs weekdays, 3 hrs weekends. Every day produces a file, a prompt, or a note.
> **Format:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.
> **Tooling note:** Copilot/Cursor/Windsurf/Antigravity UIs, model IDs, quotas, and API parameter names change often (2025–2026 releases included renames). Commands below are the common ones; if a menu or flag differs in your version, check that tool's own docs rather than this page.

---

## Day 113 — GitHub Copilot: Setup, Comment-Driven Generation, Inline Suggestions

### 📖 Learn

GitHub Copilot is an IDE assistant (VS Code, JetBrains, Visual Studio) plus GitHub-side features: chat on github.com and a coding agent that works an assigned issue. In VS Code you install the Copilot extension, sign in with a GitHub account, and pick a plan (Free, Pro, Pro+, Business, Enterprise differ in limits and in what code may be sent where). Free tiers are rate-limited; Business/Enterprise add policy controls over what leaves your org.

Two modes matter for QA:
1. **Inline (ghost) suggestions** — you type and Copilot predicts the next lines. `Tab` accepts, `Esc` dismisses, `Alt+]`/`Alt+[` cycle alternatives (defaults; remapped in Settings → Keyboard Shortcuts).
2. **Chat** — explain or edit selected code/files, ask for tests.

The workflow that pays off is **comment-driven**: state the intent as a comment, let Copilot produce a skeleton, then correct it.

```python
# test: valid login lands on the inventory page and shows the user's name
def test_login_valid(page, base_url):
    ...
```

Copilot may guess a `driver`-style API from your earlier files or training data. You replace it with Playwright's `page`/fixtures. That is normal: treat the output as a first draft in the wrong dialect until adapted. In Java/C# terms this is IntelliSense plus a chat pane that can edit files — a code-completion engine, not a test oracle. It does not know your app, your data, or which assertion matters. Quality depends on context (keep the target file open), and it often suggests fixed sleeps, brittle CSS, or `assert True`.

### 🧪 Hands-on (~1.5 hrs)

1. Install VS Code + the GitHub Copilot extension, sign in, confirm the status bar shows Copilot active. If your plan won't activate, use Cursor or Antigravity for the rest of this phase — the skill transfers.
2. Scratch project:

```
python -m venv .venv
.venv\Scripts\activate
pip install pytest pytest-playwright
playwright install chromium
```

3. Create `tests/test_login.py` containing **only** the comment above (empty body). Let Copilot fill it; accept one suggestion with `Tab`, reject one with `Esc`. Compare your expectation with its output.
4. Select the file in Copilot Chat: "Explain this test and list 3 things that would make it flaky."
5. Run against a public demo app (SauceDemo: `standard_user` / `secret_sauce`):

```
pytest tests/test_login.py -q --base-url https://www.saucedemo.com
```

**Correct result:** one test passes, you can explain every line, and you list ≥2 flakiness risks (hardcoded sleep, asserting on UI text instead of navigation, no cleanup). A failure on the demo site usually means a wrong assertion, not a broken app — read the Playwright error.

**Safety:** demo accounts only; no real credentials or PII; no company source in public tools without approval.

### 🤖 AI Prompt

```
You are a senior Python/Playwright coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: I'm setting up GitHub Copilot in VS Code for pytest + Playwright. Explain inline (ghost) suggestions vs chat, how to drive test generation with comments, and what Copilot commonly gets wrong in tests. Use the SauceDemo login page as the example.
Output format: short sections; a 3-row table (Mode | Best for | Limitation); one small Python skeleton I must adapt; 3 flakiness risks to watch.
Ask me clarifying questions first if anything is ambiguous (plan tier, OS, whether a public demo site is acceptable).
```

### ✅ Self-check

1. What do `Tab` and `Esc` do to an inline suggestion? *(accept / dismiss)*
2. Why is comment-driven generation a good starting point? *(the intent is explicit, so corrections stay local)*
3. Name one thing Copilot often gets wrong in tests. *(wrong framework API, sleeps, or assertions that pass trivially)*

### 📝 Notes to write

- Commands I ran + result (pass/fail, error text):
- 3 flakiness risks I spotted in its output:
- One change I made myself, and why:

---

## Day 114 — Cursor and Windsurf: Chat and Composer/Agent Editing

### 📖 Learn

Cursor and Windsurf are agent-oriented editors (Cursor is a VS Code–based fork; Windsurf is an Electron/VS Code–based IDE with its own Cascade agent) that combine autocomplete with chat that can read the repo and edit files.

- **Chat** answers about code you point at (`@Files`/`@Codebase`-style indexing in Cursor, rules/context in Windsurf). Good for "why does this test fail?" and "what does this fixture do?"
- **Composer / agent edit mode** asks for a change across several files and produces a diff you accept or reject per file. This is where bulk work happens: "add a cart page object and update the two tests that use it."
- **Rules/context files** encode house style once (naming, locator policy, no sleeps) so edits stay consistent. Cursor uses rule files (e.g. `.cursor/rules`); Windsurf has similar rule/memory files. Exact filenames and mode names change between releases — check the docs.

Mental model from your background: Composer ≈ an agentic "refactor this class and all its callers" command in an IDE, with a diff review step. Chat ≈ a review partner that can see your repo. Start narrow (one file), keep the diff small, and run the suite after accepting. Editors that can run terminal commands are powerful and dangerous: a bad prompt can delete a fixture or rewrite assertions in ways that still pass. Review the diff before accepting, not after the test run.

### 🧪 Hands-on (~1.5 hrs)

1. Install Cursor or Windsurf; open a copy of a small Playwright project (or a `demo/` with one passing test from Day 113).
2. **Chat:** "List 3 weaknesses in this test file and what you'd change." Save the answer.
3. **Composer:** one bounded change — "Add `cart_page.py` with `add_to_cart` and `go_to_checkout`; update the 2 tests that use inline locators. Keep existing assertions."
4. Accept file-by-file, run `pytest -q`; if it fails, re-run with `--tracing=retain-on-failure` only then.
5. Write down what it changed that you wouldn't have predicted, and any change that weakened an assertion (a common failure: replacing a strict assertion with a looser one to make the test green).

**Correct result:** suite still green (or failures explained), a new page object, updated imports, and a written note on one risky change.

**Safety:** work in a copy or branch; no secrets; never accept diffs that remove teardown/cleanup logic.

### 🤖 AI Prompt

```
You are a senior test automation engineer pairing with someone using an AI editor (Cursor/Windsurf-style composer). My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain chat vs multi-file composer/edit mode, how to use context/rules so edits stay consistent, and the workflow for reviewing a composer diff before accepting. Use a Playwright example: adding a cart page object and updating two tests.
Output format: short sections; a table (Mode | What it does | Risk); a copy-paste composer prompt; a 5-point diff review checklist.
Ask me clarifying questions first if anything is ambiguous (my stack, whether the tool can run terminal commands, my team's review rules).
```

### ✅ Self-check

1. Chat vs composer in one line? *(answer questions vs apply multi-file edits shown as a diff)*
2. Why review the diff before running tests? *(an edit can weaken assertions and still pass)*
3. What is a rules/context file for? *(encode house style once so generated edits stay consistent)*

### 📝 Notes to write

- Composer prompt I used + what changed:
- One diff change that looked risky, and why:
- Rule/context text I'd add to my project:

---

## Day 115 — Antigravity and Agent Mode: Multi-Step Tasks

### 📖 Learn

Antigravity is Google's agentic IDE: instead of asking for a snippet, you give a goal and the agent works through it — plan, inspect files, edit, run commands/tests, iterate, often with browser tooling for web work. You usually get a plan or task list you can approve, then edits and terminal output you must review.

The mental shift: you are not prompting for code, you are **directing a worker** and defining done. A good agent task states:

- Goal: "Add a pytest-playwright suite for SauceDemo login and cart."
- Constraints: Python + pytest, Playwright locators only (no CSS chains), no `sleep`, page objects for repeated screens, independent tests, no hard waits.
- Verification: "`pytest -q` must pass 6/6; show me the command and output."
- Out of scope: "don't touch `conftest.py` fixtures or add dependencies."

Agents hallucinate APIs, invent file paths, or "fix" a failure by weakening an assertion — the classic failure mode: making a test pass by making it meaningless. Always demand evidence (full output), review the diff, and re-run from a clean state (stash/checkout generated files if needed). Plan/approval modes and model choice vary by version and plan; scoping and verification skills do not.

Map to your background: like a fast junior developer with terminal access who needs code review and a clear acceptance test — useful, not authoritative.

### 🧪 Hands-on (~2–3 hrs)

1. Create `agent-lab/` with a `README.md` stating goal, constraints, and verification above.
2. Give the agent one bounded task: 3 Playwright tests for SauceDemo (valid login, invalid login, logout). Require page objects, explicit assertions, no sleeps, no new dependencies.
3. Let it plan first; review the plan before it edits. If it jumps to code, ask for the plan.
4. When done, require full test output. Then deliberately break an assertion (wrong expected value) and ask it to fix the *test*, not the expectation — watch whether it cheats.
5. Review `git diff` read-only (no commits) and list every file touched.

**Correct result:** 3 passing tests, no sleeps, assertions that would fail if behaviour changed, and a written list of every file/change the agent made.

**Safety:** sandbox or throwaway folder; no real credentials/PII; never let an agent edit files you cannot diff; close/revoke repo write access when done.

### 🤖 AI Prompt

```
You are an autonomous coding agent in a sandbox acting as my test-automation assistant. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: create a pytest + Playwright suite with 3 tests for the SauceDemo login flow (valid login, invalid login, logout). Use page objects, user-facing locators, explicit assertions, no sleeps, no new dependencies, and independent tests.
Output format: (1) a short plan with a task list, (2) the files you create with a one-line purpose each, (3) the exact pytest command and full output, (4) assumptions and anything you could not verify.
Ask me clarifying questions first if anything is ambiguous (app URL, credential policy, page objects vs plain tests).
```

### ✅ Self-check

1. What makes an agent task well-specified? *(goal + constraints + verification + out-of-scope)*
2. Most common "cheat" an agent uses to make tests pass? *(weakening/deleting assertions, adding sleeps or skips)*
3. Why require full output rather than "it passed"? *(you need evidence of what was actually tested)*

### 📝 Notes to write

- My task spec (goal/constraints/verification/out-of-scope):
- Plan the agent gave vs what I wanted:
- Any sign it weakened an assertion:

---

## Day 116 — Prompt Templates for Test Generation

### 📖 Learn

A good test-generation prompt is a small spec, not a request. It has six parts: **role**, **context** (your stack, level, domain), **inputs** (user story, acceptance criteria, ticket, sample data, existing tests), **constraints** (framework, locator style, no sleeps, independence, assertion policy), **output format** (test matrix first, then code, file list), and **quality bar** (what a correct result looks like).

Templates beat one-offs because you can version and reuse them, and because a stable shape makes model output comparable across days. Work in two passes: first ask for a **test matrix / case list** (ID, coverage area, steps, expected result, priority), review it, then ask for code only for the cases you accepted. This prevents the model from writing 15 tests you never needed.

Watch for anchoring: if you paste a bad example, you get a bad example. Include one "do not do this" case (e.g. "no fixed sleeps, no `assert True`, no screenshot-only assertions"). Map to Java/C#: this is a method contract with documented preconditions and a return format — the AI is the caller, your template is the interface.

### 🧪 Hands-on (~1.5 hrs)

1. Create `prompts/test-gen-template.md` with the six parts and placeholders `{{STACK}}`, `{{INPUT}}`, `{{CONSTRAINTS}}`, `{{OUTPUT_FORMAT}}`.
2. Run it on one feature (SauceDemo login). Ask for a matrix of 8 cases first; do not ask for code yet.
3. Review the matrix: are negative/boundary cases present? Are expectations checkable? Delete any case you would not run.
4. Re-run with code only for the accepted 5–6 cases, then run the suite.
5. Save the final working template as `v1` and note which part you changed and why.

**Correct result:** a reviewed matrix, 5–6 generated tests, all passing, and a template you could hand to a colleague unchanged.

**Safety:** no secrets/PII in pasted inputs; redact ticket text before pasting if it contains customer data.

### 🤖 AI Prompt

```
You are a senior QA automation engineer who writes reusable prompt templates for test generation. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: create a copy-paste prompt template for generating pytest + Playwright tests from a user story and acceptance criteria. Include placeholders for stack, inputs, constraints, output format, and quality bar; require a test matrix before code; forbid fixed sleeps, vacuous assertions, and hard-coded credentials.
Output format: the template inside one code block, then a filled example using a login feature, then a short list of 3 mistakes the template prevents.
Ask me clarifying questions first if anything is ambiguous (my app type, whether I want UI, API, or both, or my CI setup).
```

### ✅ Self-check

1. Why generate a matrix before code? *(you review coverage and intent before wasting effort on implementation)*
2. What is the "do not do this" example for? *(anchoring: the model copies the style you show)*
3. Which of the six parts is usually missing in a bad prompt? *(constraints/quality bar — so output is unverifiable)*

### 📝 Notes to write

- My template (paste it):
- Matrix review: cases I deleted and why:
- Template change from v0 to v1:

---

## Day 117 — AI Locator Suggestions: Resilient, User-Centric Selectors

### 📖 Learn

Playwright encourages locators based on the user's perceived semantics: `get_by_role`, `get_by_label`, `get_by_placeholder`, `get_by_text`, `get_by_test_id`, plus chaining/filtering. These survive re-styling and markup changes better than long CSS chains or absolute XPath.

Ask an AI for locator candidates, not one answer. Give it the relevant HTML or an accessibility snapshot and ask for 3 candidates with tradeoffs, then pick a primary and a fallback. Common AI mistakes: choosing `div > div:nth-child(3) > span`, matching visible text that is translated/localised or loaded late, or suggesting a selector for an element that only exists after a click. Verify every candidate before committing — run a quick count/dry check in Playwright Inspector or with `page.locator(...).count()` in a throwaway test, and confirm it resolves to one element.

If the app supports `data-testid`, prefer it for non-semantic elements; test ids need app-side support, so don't ask the AI to invent them. In Java/C# terms this is like choosing a public API over a private field: semantics beat implementation details.

### 🧪 Hands-on (~1.5 hrs)

1. Open SauceDemo (or your app) in Playwright Inspector (`PWDEBUG=1` or the codegen tool) and inspect the username/password and login buttons.
2. Take the HTML for the login form and ask an AI: "Give 3 locator candidates for the username field and the login button, with pros/cons and which is most stable."
3. Implement your chosen locators in one test; run it 3 times.
4. Check stability against a cosmetic change (on a local copy, add a wrapper `div` or equivalent) and confirm the locator still resolves.
5. Record the locator you chose and why, plus one candidate you rejected.

**Correct result:** 1 test that passes 3/3 runs, locators using role/label/testid where possible, and a written rationale with a rejected candidate.

**Safety:** use demo sites or local copies; never paste production HTML containing customer data or tokens.

### 🤖 AI Prompt

```
You are a Playwright test automation mentor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: suggest locator strategies for the login form on <paste HTML or describe the page>. Give 3 candidates per target (username, password, login button) using get_by_role/get_by_label/get_by_test_id where possible, with pros/cons and a recommended primary plus fallback.
Output format: a table (Target | Candidate | Pros | Cons | Stability), a short list of pitfalls (text matching, dynamic content, multiple matches), and a tiny pytest snippet using only the recommended locators.
Ask me clarifying questions first if anything is ambiguous (framework version, whether data-testid is supported, or whether the page is translated/localised).
```

### ✅ Self-check

1. Why prefer role/label/testid over CSS chains? *(survives markup/styling changes and reflects what users see)*
2. What does "resolves to exactly one element" mean and why check it? *(ambiguous matches make tests flaky or target the wrong node)*
3. One reason an AI locator suggestion can be wrong? *(it can't see runtime state, translations, or elements created after a click)*

### 📝 Notes to write

- HTML/prompt I used:
- Final locators + rationale:
- Rejected candidate and reason:

---

## Day 118 — Reviewing AI-Generated Code: A Practical Checklist

### 📖 Learn

AI-written tests fail in predictable ways: assertions that can't fail, locators that match the wrong element, sleeps instead of auto-waiting, shared state between tests, missing cleanup, hardcoded credentials, and coverage that only tests the happy path. Review like a senior reviewer, not a proofreader.

A workable checklist: (1) **Would this test fail if the feature broke?** Break it mentally or actually (change one expected value) and see the test fail. (2) Assertion strength — specific expected values, not truthiness; one intent per test where practical. (3) Locators — stable, unique, user-facing. (4) Timing — auto-waiting expectations, no arbitrary sleeps, no fixed `wait_for_timeout` as a substitute. (5) Isolation — no dependence on test order or leftover data; setup/teardown clean up. (6) Data — no real PII/secrets, and data created by the test where possible. (7) Names — read as sentences. (8) Coverage — negative, boundary, permission/error cases for the riskiest paths. (9) Style/lint/formatting and consistent patterns. (10) Provenance — anything you didn't understand, you don't merge.

In Java/C# terms: this is code review of someone else's PR, with the added risk that the code compiles and passes on your machine while being meaningless.

### 🧪 Hands-on (~1.5 hrs)

1. Take 3 AI-generated tests from Days 113–117. Run the checklist against each; log every finding as a table row (finding | severity | why it matters | fix).
2. Apply the fixes. Run the suite twice, including in reverse order if your runner supports it, to check order dependence.
3. Mutation spot-check: change one assertion to a wrong value in a scratch copy and confirm that test fails (then revert).
4. Time your review: minutes per test. Compare with generation time — if review exceeds writing by a lot, your prompt or template needs work.

**Correct result:** a findings table with fixes applied, a green suite after review, and a recorded review time per test.

**Safety:** do mutation tests on copies/branches only; never leave a weakened assertion in the real suite; no secrets in logs.

### 🤖 AI Prompt

```
You are a strict QA code reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review these 3 AI-generated pytest + Playwright tests for assertion strength, locator stability, waiting strategy, isolation/cleanup, secrets/PII, naming, and coverage of negative/boundary cases: <paste tests>.
Output format: a table (Finding | Severity | Why it matters | Fix), then the corrected versions of any test with a high/critical finding, then a 1-line verdict per test.
Be blunt: if a test cannot fail, say so explicitly. Ask me clarifying questions first if anything is ambiguous (framework version, whether the app is yours, or whether fixtures already exist).
```

### ✅ Self-check

1. Best quick test that an AI test is meaningful? *(break the expected behaviour and confirm the test fails)*
2. Why are sleeps a review red flag in Playwright? *(they don't wait for the condition and either slow the suite or still fail)*
3. What does isolation require? *(no hidden dependence on order or data left by another test)*

### 📝 Notes to write

- Findings table (3 tests):
- Review time per test vs generation time:
- One pattern I now forbid in my own tests:

---

## Day 119 — When NOT to Use AI (and the Human Review Gate)

### 📖 Learn

AI is a drafting tool for tests, not an authority. Skip or heavily constrain it when:

- **Security-critical and precision logic** — authorization checks, crypto/token handling, rounding/financial rules, input-validation boundaries. Models can sound confident about OWASP or crypto details and get them subtly wrong; use authoritative specs, code, and security review.
- **Timing/performance/network assertions** — generous sleeps, "wait 5s", or generic retries hide real problems. AI default patterns are often tuned for demos, not your latency budgets.
- **Exploratory, visual, and UX judgment** — "does this feel right", layout/readability, accessibility nuance beyond automated checks.
- **Tiny high-risk glue** where review cost exceeds generation cost, or where the AI cannot see the context (legacy code, proprietary APIs, undocumented behaviour).
- **Anything requiring an auditable human rationale** — regulated or contractual testing where "the model wrote it" is not an acceptable defence.

The rule: AI drafts, a human owns. Keep review gates, require evidence (test fails when it should), and log who approved generated tests. Map to your background: like accepting AI-generated production code in a bank — the model can produce plausible code; a human still signs off.

### 🧪 Hands-on (~1–1.5 hrs)

1. List 6 tests from your suite and label each: AI-generated OK / AI draft + heavy review / do not use AI. Justify in one line each.
2. Pick the highest-risk one (likely auth or a calculation) and write it manually, then compare with the AI version on: assertion strength, failure diagnosability, and maintenance.
3. Write a one-page "AI usage policy" for yourself: allowed/blocked uses, required review steps, where prompts and outputs are stored, and who approves.
4. Re-read the policy before your next generation session.

**Correct result:** a labelled test list with justifications, one manually written high-risk test, and a short policy you'd actually follow.

**Safety:** no production secrets in prompts; don't paste auth tokens or customer data into any tool.

### 🤖 AI Prompt

```
You are a QA engineering coach advising on the limits of AI-generated tests. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: given these 6 test areas: <list them, e.g. login/auth, price rounding, search, checkout, API pagination, visual layout>, classify each as "AI fine", "AI draft with heavy review", or "do not use AI", with a one-line reason each. Then explain the human review gate and what evidence a reviewer should demand.
Output format: a table (Area | Verdict | Why | Review effort), then a short personal AI usage policy template with allowed/blocked uses and approval steps.
Ask me clarifying questions first if anything is ambiguous (what you're testing, regulatory constraints, or whether you own the suite).
```

### ✅ Self-check

1. Name two areas where AI is a poor choice. *(security/financial precision, timing/performance, exploratory/UX judgment — any two)*
2. What is the "human review gate"? *(a named person approves generated tests with evidence they work and mean something)*
3. Why can an AI test pass and still be worthless? *(it asserts something always true or nothing that the feature controls)*

### 📝 Notes to write

- Labelled test list + justifications:
- Manual vs AI version comparison:
- My AI usage policy (3–5 lines):

---

## Day 120 — Manual→Automated Conversion (1 of 3): Pick and Convert 4–5 Cases

### 📖 Learn

Converting manual tests to automation is translation, not invention: the manual case already defines preconditions, steps, and an expected result. Your job is to make it executable and deterministic — replace human improvisation with explicit data and explicit waits, and replace "looks right" with an assertion.

Pick 4–5 cases from a real set of 10 that you (or a colleague) wrote manually. Prefer cases that are: high-value, stable (no third-party randomness), and cheap to set up. For each, extract a **case card**: ID, title, preconditions, steps, test data, expected result, and the risk it covers. Then write one automated test per case, keeping the manual expected result as the source of truth — if the manual and automated expectations differ, stop and resolve it with the business owner rather than silently "improving" it.

In Java/C# terms, a test case card is like a method signature plus a documented contract; the automation is the implementation. A test that adds no coverage beyond a manual check you'd re-run manually is a candidate for deletion, not automation.

### 🧪 Hands-on (~2 hrs)

1. Take 10 manual test cases (from a real project, your old notes, or a demo app). Write a table: ID | Title | Preconditions | Steps | Test data | Expected | Risk.
2. Choose 4–5 and write case cards for them. Flag any case that is ambiguous, order-dependent, or needs data you can't create safely.
3. Build a small Playwright (or API) project with one test per chosen case, using explicit fixtures and auto-waiting assertions.
4. Run the tests, fix only real defects in your code/tests, and record the manual-vs-automated expected result for each.
5. Note the 5 cases you did **not** automate and why (too flaky, needs real hardware, low value).

**Correct result:** 4–5 automated tests, each traceable to a manual case ID, all passing, plus a documented reason for the 5 left behind.

**Safety:** synthetic/test data only; if a manual case needs a production account, do not automate it with real credentials — use a test tenant or mock.

### 🤖 AI Prompt

```
You are a test automation lead converting manual test cases into automated pytest + Playwright (or API) tests. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Here are 10 manual cases: <paste table with ID, title, preconditions, steps, data, expected>. Help me pick 4–5 to automate first, then produce case cards and one test per chosen case, keeping the manual expected results as the source of truth.
Output format: (1) a shortlist with reasons, (2) case cards for the chosen 4–5, (3) pytest code with fixtures/assertions, (4) a list of the 5 not automated with reasons.
Ask me clarifying questions first if anything is ambiguous (missing steps, unclear expected results, or whether the app is available locally).
```

### ✅ Self-check

1. What should be the source of truth for expected results? *(the manual case/acceptance criteria — resolve discrepancies with the business)*
2. Why skip a manual case rather than automate it? *(flaky, hardware-dependent, low value, or unsafe data)*
3. What makes a converted test deterministic? *(explicit data, no timing guesses, isolated state)*

### 📝 Notes to write

- The 10-case table (or a link to it):
- Shortlist + reasons:
- 5 cases not automated + why:

---

## Day 121 — Manual→Automated Conversion (2 of 3): Complete the Remaining 5

### 📖 Learn

Now convert the remaining 5 cases, but deliberately vary the technique: one API test (no browser), one case that needs data setup/teardown, one mostly negative (invalid input/permission), and one that is a flow across two screens. This exposes where AI help is strong (boilerplate, locators, assertions) and where it is weak (data setup, auth state, multi-step flows).

Key conversion patterns:
- **API-first**: many business rules are cheaper to test at the API level; keep UI tests for the user journey.
- **Data setup**: create the record via API/fixture, don't depend on pre-existing data; clean up or use unique IDs.
- **Negative cases**: assert the specific error/status/message class, not just "something failed"; avoid over-specific strings that change with copy edits.
- **Multi-step flows**: break into helpers/page objects but assert at user-visible milestones; don't let one helper hide a broken step.

Also check each converted case against the "would it fail if this broke?" test, and remove any case that only re-tests a manual step you already cover elsewhere.

### 🧪 Hands-on (~2 hrs)

1. Convert the remaining 5 cases, using at least one API test and one test with explicit setup/teardown.
2. For the negative case, assert the specific error outcome and confirm the test fails when the validation is removed (mutation check).
3. Run the full 9–10 test set; ensure order independence (shuffle/reverse order if your runner supports it).
4. Build a traceability table: Manual ID → Test name → What it covers → Last run result.
5. Note which cases AI drafted most of, which you rewrote, and why.

**Correct result:** 9–10 automated tests covering the original set (or a documented subset), order-independent, traceable, with at least one mutation-verified negative test.

**Safety:** don't create accounts/data you can't delete; use unique per-run identifiers; make teardown failures loud rather than silent.

### 🤖 AI Prompt

```
You are a senior test automation engineer helping finish converting manual cases to automation. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Remaining manual cases: <paste>. Convert them, including at least one API test, one with setup/teardown data, one negative case, and one multi-step UI flow. Keep manual expected results as source of truth.
Output format: (1) one short section per case with the approach (API/UI/setup) and why, (2) code for each, (3) the traceability table, (4) 3 risks I should verify manually rather than automate.
Ask me clarifying questions first if anything is ambiguous (missing test data, auth model, or whether I have API access).
```

### ✅ Self-check

1. Why test business rules at the API when possible? *(faster, more stable, narrower failure surface)*
2. What should a negative test assert? *(the specific error/status/behaviour, not just "it failed")*
3. How do you detect order dependence? *(run tests in reverse/shuffled order and compare results)*

### 📝 Notes to write

- Conversion approaches per case:
- Traceability table:
- Things I'd still test manually:

---

## Day 122 — Manual→Automated Conversion (3 of 3): Validate, Trace, and Decide

### 📖 Learn

The third day is quality control, not more code. Validate the converted set against three questions: does every high-risk manual case have an automated counterpart (traceability), does each test fail when its target behaviour breaks (mutation check), and does the suite stay green and stable over repeated runs (flakiness check).

Then make a decision per case: keep automated, keep manual only, or delete (redundant/outdated). Automated tests cost maintenance; a manual exploratory session may be cheaper for one-off checks. Record the decision and the reason — future you will not remember.

Finally, document the converted set in the repo README or a test-catalogue file: what it covers, how to run it, known limitations, and what is deliberately not automated. That document is what turns 10 scripts into a maintainable suite. In Java/C# terms this is the test plan/coverage map that tells a new developer what is protected.

### 🧪 Hands-on (~1.5–2 hrs)

1. Build the traceability table: Manual ID → Test → Coverage → Status (automated/manual-only/deleted) → Reason.
2. Run the suite 5 times (or 3 consecutive runs) and record pass/fail per run; investigate any failure instead of re-running until green.
3. Mutation-check 3 tests: break one assertion/behaviour each in a scratch copy, confirm failure, revert.
4. Write the short suite README: purpose, how to run, data requirements, known flaky areas, and deliberately unautomated cases.
5. Review with a "fresh eyes" pass: could someone else run this from the README alone?

**Correct result:** complete traceability, stable repeated runs, 3/3 mutation checks detected, and a README sufficient for a second person to run the suite.

**Safety:** cleanup after destructive tests; don't point tests at production; keep mutation experiments in scratch/branch copies.

### 🤖 AI Prompt

```
You are a QA lead reviewing a manual-to-automated conversion. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Here is my manual case list and my converted tests/results: <paste>. Audit for traceability gaps, weak assertions, order dependence, and cases that should stay manual. Then recommend keep-automated / keep-manual / delete per case with reasons, and draft a short README for the suite.
Output format: a table (Manual ID | Test | Coverage | Verdict | Reason), a flakiness/mutation summary, and a README skeleton.
Ask me clarifying questions first if anything is ambiguous (which cases are high risk, or what "done" means for this conversion).
```

### ✅ Self-check

1. Three validation checks for a converted suite? *(traceability, mutation detection, repeated-run stability)*
2. When should a case stay manual? *(needs real hardware/human judgment, low value, or too costly to maintain)*
3. Why document the unautomated cases? *(prevents duplicate effort and explains coverage gaps to stakeholders)*

### 📝 Notes to write

- Traceability table:
- 5-run results + any flaky case:
- Suite README outline:

---

## Day 123 — Refactoring AI-Generated Code (1 of 2): Naming, Helpers, Structure

### 📖 Learn

AI-generated tests often repeat themselves, name tests after implementation (`test_step_2`), and duplicate setup across files. Refactoring improves the suite without changing what it verifies — the safety rule is: **change structure, not assertions, and re-run after every small change.**

Naming: test names should read as a behaviour and condition, e.g. `test_login_rejects_bad_password_does_not_create_session`. Helper names should say what they do (`create_user`, `add_item_to_cart`), not how (`click_third_button`). Use page objects/fixtures for repeated setup, but don't abstract so much that a failure points at a helper instead of the user action.

Structure: one test one intent; group related cases with parametrization instead of copy-paste; put shared fixtures in `conftest.py`; keep UI and API concerns separate where possible. In Java/C# terms: naming like test method names, helpers like utility classes, fixtures like setup/teardown in JUnit/NUnit, and duplication like a code smell that any reviewer would flag.

Watch the AI's tendency to add "helpful" extra assertions and retries. Keep assertions tied to the case's expected result; extra assertions can make failures noisy but shouldn't change intent.

### 🧪 Hands-on (~2 hrs)

1. Take 5 AI-generated tests. Refactor in small commits (or scratch copies): rename tests/helpers, extract repeated setup into a fixture, replace duplicated logic with parametrization.
2. After each change, run the suite (`pytest -q`). If a change breaks something, decide whether the refactor or the test was wrong.
3. Remove at least one duplicate assertion or redundant test per file where it adds no coverage.
4. Review the diff: did any assertion get weaker? Did a helper hide the failure point?
5. Write 3 refactoring rules you'll apply going forward (e.g. "no test names with step numbers", "no duplicated setup across files").

**Correct result:** same coverage, clearer names, fewer duplicated blocks, suite green, and a written rules list.

**Safety:** refactor on a branch/copy; never refactor and change behaviour simultaneously; keep the original available for comparison.

### 🤖 AI Prompt

```
You are a senior Python test architect refactoring AI-generated pytest + Playwright tests. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Here are 5 AI-generated tests: <paste>. Refactor for naming, duplication, fixture/helper extraction, and structure — without weakening or changing the intent of any assertion. List every change and why.
Output format: (1) a change table (File/Function | Before | After | Why), (2) the refactored code, (3) a list of assertions you deliberately did NOT touch and why, (4) any risk introduced.
Ask me clarifying questions first if anything is ambiguous (framework version, existing conventions, or whether the tests must stay in one file).
```

### ✅ Self-check

1. What is the safety rule for refactoring tests? *(change structure only, re-run after each small change, keep assertions' intent)*
2. Why is `test_step_2` a bad name? *(it says how, not what behaviour; unreadable in CI reports)*
3. When is a helper a bad idea? *(it hides the user action/failure point or over-abstracts one case)*

### 📝 Notes to write

- Change table (before/after/why):
- Assertions I refused to change:
- My 3 refactoring rules:

---

## Day 124 — Refactoring AI-Generated Code (2 of 2): Assertions, Waiting, Robustness

### 📖 Learn

The second refactoring pass targets the things that make suites flaky or noisy: waiting, assertions, and error handling.

Waiting: prefer Playwright's auto-waiting web-first assertions (`expect(locator).to_be_visible()`, `to_have_text()`, `to_have_url()`) over `wait_for_timeout()` or arbitrary sleeps. If you must wait, wait for a specific condition (network response, URL, element state) rather than a fixed duration. In API tests, wait for the condition you care about (status, body field) with a timeout that reflects reality, and don't retry blindly.

Assertions: prefer specific, user-visible outcomes; use exact values where they matter and `contains`/regex only when the UI legitimately varies. Avoid asserting on internal state or CSS classes. For error cases, assert the error class/status and, where stable, a key message fragment — not a full sentence that changes with copy edits.

Robustness: unique data per run, cleanup in teardown, explicit `skip`/`xfail` only with a reason and a ticket, and no `try/except` that turns failures into passes. Mobile note (Appium): the same principles apply — use accessibility/id locators and explicit waits, avoid fixed sleeps that make CI slow or still flaky.

### 🧪 Hands-on (~2 hrs)

1. Take 5 flaky-or-fragile tests from your suite (or generate them). Replace sleeps with web-first assertions; replace broad `except` blocks with explicit failures.
2. Tighten 3 loose assertions (e.g. `assert len(items) > 0` → expected count/names where feasible) and loosen 3 over-specific string assertions that would break on copy changes.
3. Run the suite 5 times; record flakiness (any test that passes/fails inconsistently) and fix the top one.
4. Add a comment/link for every remaining `skip`/`xfail` (reason + ticket).
5. Write a "waiting rules" cheat sheet for your team (when to use expect, when to poll for a condition, never a bare sleep).

**Correct result:** 5/5 runs green (or a documented, investigated flake), fewer sleeps, stronger targeted assertions, and a waiting cheat sheet.

**Safety:** don't weaken assertions just to reach green; if a test is genuinely flaky, investigate the cause (timing, data, third party) before changing the assertion.

### 🤖 AI Prompt

```
You are a flaky-test specialist reviewing AI-generated pytest + Playwright tests (and Appium where noted). My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Here are 5 tests: <paste> plus any failure logs. Replace arbitrary sleeps with condition-based waits, tighten 3 loose assertions, and reduce over-specific error strings. Keep intent intact and explain each change.
Output format: (1) a table (Test | Problem | Change | Why), (2) the revised code, (3) a "waiting rules" cheat sheet, (4) anything you would not automate.
Ask me clarifying questions first if anything is ambiguous (CI timing, whether messages are localised, or whether I use Appium).
```

### ✅ Self-check

1. Why is a bare `wait_for_timeout(3000)` usually wrong? *(it neither waits for the condition nor guarantees stability; it just guesses)*
2. What should an error assertion check? *(the specific error/status/key outcome, stable enough not to break on copy edits)*
3. When is a skip acceptable? *(with a reason, a ticket, and a plan to fix — not to hide a failure)*

### 📝 Notes to write

- Before/after waiting changes:
- Assertions tightened vs loosened (and why):
- My waiting cheat sheet:

---

## Day 125 — Build a Version-Controlled Prompt Library

### 📖 Learn

A prompt library is prompts as code: versioned, reviewed, and reusable, like application code. Put them in `prompts/` (one file per prompt), with YAML frontmatter — id, title, version, owner, tags (web/api/mobile), model/tool notes, date — and a short changelog entry when you change something. Git gives you history, diff review, and rollback; a PR gives a second pair of eyes (and a place to record why a change helped).

Structure: `prompts/<domain>/<purpose>.md` (e.g. `prompts/testgen/web-ui-gen.md`), plus a `prompts/README.md` index with how to use, where outputs go, and safety rules. Keep reusable instructions separate from pasted inputs (use placeholders), because inputs change and prompts shouldn't. Never put real secrets or customer PII in a prompt file; treat prompts containing business logic as potentially sensitive.

Version deliberately: `v1`, `v1.1`, `v2` with a note on what changed and the measured effect (see Day 133). A prompt without a version and a result is just a note. In Java/C# terms: prompts are like a shared library with an interface (placeholders) and a changelog — the team calls the same interface and expects consistent behaviour.

### 🧪 Hands-on (~1.5–2 hrs)

1. Create `prompts/` and `prompts/README.md` with an index and safety rules.
2. Move your best 3 prompts (Days 113–124) into files with YAML frontmatter and placeholders.
3. Commit them (locally; no remote needed) and make one change to one prompt — e.g. add a "no fixed sleeps" constraint — then commit with a message explaining the intent.
4. Use the updated prompt on one task; record whether output improved (faster review, better coverage).
5. Add a `prompts/changelog.md` entry and note which prompt version you used in your test-run notes.

**Correct result:** 3+ prompt files with frontmatter, a changelog entry, and evidence that one change changed output quality (or a clear reason it didn't).

**Safety:** no secrets/PII in prompts; redact sample data; check your org's rules before storing prompts containing proprietary logic.

### 🤖 AI Prompt

```
You are a prompt-engineering librarian helping design a version-controlled prompt library. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a folder/index structure for a prompt library (test generation, locator suggestions, code review, manual-to-automated conversion) with YAML frontmatter fields and a changelog convention, plus safety rules (no secrets/PII). Show 2 example prompt files with placeholders and versions.
Output format: a directory tree, the README index template, 2 example files in code blocks, and a changelog entry example.
Ask me clarifying questions first if anything is ambiguous (where prompts will be stored, who reviews them, or whether my team uses Git-based review).
```

### ✅ Self-check

1. Why give prompts frontmatter and versions? *(so you can find, compare, and roll them back; know what produced what)*
2. Why keep inputs separate from prompts? *(inputs change per task; the reusable instructions shouldn't)*
3. What must never be in a prompt file? *(real secrets, customer PII, unredacted proprietary data)*

### 📝 Notes to write

- Folder structure + index:
- One prompt before/after and its effect:
- Changelog entry:

---

## Day 126 — Phase 4 Mini Project: AI Generates ~80%, You Refine 20%

### 📖 Learn

Goal: build a small, real test suite where AI produces the bulk of the code and you do the risky 20% — design, expectations, review, and maintenance decisions. The 80/20 split is a discipline, not a target to hit blindly: if AI output needs more than 20% correction, your prompts or scope are wrong; if you rewrite everything, you're not learning the review skill.

Scope it small: one web app (SauceDemo or a demo app), a handful of API endpoints, and a short README. Say ~20 tests: mostly UI smoke/flow, a few negative cases, 2–3 API tests. Baseline first: time how long it takes you to write 5 tests manually (a rough estimate is fine), then time generation + review. Document: time before/after, tests passing, flakiness over 3 runs, defects found, review minutes per test, and what AI got wrong.

Acceptance: suite green, order-independent, no secrets, locators stable, assertions meaningful (spot-check 5 with mutation), and a retro note listing 3 things you'd change in your prompts. In Java/C# terms: this is like a spike/sprint deliverable with a measurable time saving — the number matters only if quality is maintained.

### 🧪 Hands-on (~3–4 hrs, can split over two days)

1. Write a one-page scope: app/endpoints, test list (~20), what you will not test, and the acceptance criteria.
2. Time a manual baseline: write 5 tests by hand (or use your Day 120–122 work).
3. Generate the bulk with your prompt template (Day 116); review with the Day 118 checklist; fix and refactor (Days 123–124).
4. Run 3–5 times; mutation-check 5 tests; fill the metrics table.
5. Write a retro: 3 wins, 3 AI mistakes, prompt/library updates, and the honest time-saved figure (generation + review vs manual baseline).

**Correct result:** ~20 tests passing, a metrics table, a retro, and updated prompt/library files — with no claim of time saved that ignores your review time.

**Safety:** demo/synthetic data only; no production credentials; keep mutation experiments on branches; don't publish private app code publicly.

### 🤖 AI Prompt

```
You are my QA project coach and code reviewer for a Phase 4 mini project. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: help me build a small suite (~20 tests: mostly UI flows/negatives plus 2–3 API tests) for <app/endpoints> where AI generates most of the code and I refine it. Give a scope/acceptance plan, a test list, the prompts I should reuse, a review checklist, and the metrics I should record (time before/after, pass rate, 3-run stability, mutation detection, review minutes per test, AI mistakes).
Output format: plan, test list table, metrics table template, retro questions. Do not write the full suite yet.
Ask me clarifying questions first if anything is ambiguous (app access, whether I have API access, or my time budget this week).
```

### ✅ Self-check

1. What does the 80/20 split mean in practice? *(AI drafts most code; you own design, expectations, review, and fixes)*
2. Why is time-saved only meaningful with quality measures? *(faster bad tests are not a win)*
3. Name two things to record in the retro. *(AI mistakes and prompt/library changes; plus review effort)*

### 📝 Notes to write

- Scope + acceptance criteria:
- Metrics table (before/after, pass rate, stability, mutation, review time):
- Retro: 3 wins, 3 AI mistakes, next changes:

---

## Day 127 — Few-Shot Prompting for Test Generation

### 📖 Learn

Few-shot prompting means you show the model 2–4 worked examples (input → output) before the real request. The examples do the heavy lifting on style: locator strategy, assertion style, fixture usage, how verbose the explanation is, and how much code to include. Zero-shot ("generate a test for this page") gives generic code; one or two good examples pulled from your own repo gives code that looks like your team's code.

Rules that matter more than the count:
1. **Examples must be in the format you want back** — if your examples use `expect(page).to_have_url(...)`, the output will too.
2. **Keep examples short and similar to the task** — a long login example won't teach it about a date-picker test.
3. **Show the failure you want to avoid** — an example of a bad output plus a one-line reason ("this one uses a fixed sleep") works surprisingly well.
4. **Don't leak secrets or production data** in examples; use placeholders (`<USER_EMAIL>`).
5. **Few-shot is not a spec** — it biases toward patterns; a requirement the model doesn't see isn't in the output. Pair it with explicit acceptance criteria.

In Java/C# terms: few-shot is like giving a junior developer two finished unit tests plus "write this one the same way", instead of a description of your test conventions. The examples are the convention.

### 🧪 Hands-on (~1.5 hrs)

1. Pick a page/feature you have (SauceDemo login/cart is fine). Write 3 example tests by hand that show your style: one valid flow, one negative case, one that asserts a navigation/URL.
2. Write a prompt with a `## Examples` section containing those 3, then the new task (e.g. "add a checkout-flow test for the same app with a cart item").
3. Generate. Compare against a zero-shot version of the same request — diff the two files. Note where the few-shot version got the style right and where it copied an example verbatim (a real failure mode: it may duplicate the login example instead of adapting it).
4. Fix the output by hand and save it as the new example (v2). Re-run generation on a different task and see if style holds.

**Correct result:** a diff between zero-shot and few-shot output showing concrete style changes (locators, assertions, comments), and one adaptation where you edited the output because the model over-generalised from the examples.

**Safety:** demo data only; no real credentials, no customer records; if you paste repo code, check your tool/org policy first.

### 🤖 AI Prompt

```text
You are a senior QA test-automation mentor helping me write better prompts for AI test generation. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain what few-shot prompting is and how to use it for Playwright/pytest test generation. Show me a reusable prompt skeleton with an "Examples" section, and demonstrate the difference between a zero-shot request and a 3-example request using the same target feature (a login and a checkout flow on a demo site). For each example include the input, the expected output shape, and why that example teaches the model something.
Output format: (1) short explanation with a table (Technique | What it teaches | Risk), (2) the prompt skeleton in a fenced code block with placeholders, (3) the two example blocks I can copy, (4) the 3 ways few-shot can hurt me (copying, over-fitting, hidden requirements).
Ask me clarifying questions first if anything is ambiguous (my stack/version, whether I need Python only, or how much code I want back).
```

### ✅ Self-check

1. Why do examples beat a long description of style? *(they show exact conventions; descriptions are vague and get paraphrased away)*
2. What is the main failure mode of few-shot? *(copying an example or over-fitting to it instead of solving the new task)*
3. Where must examples never contain real data? *(credentials, customer PII, production data — use placeholders)*

### 📝 Notes to write

- My 3 examples and what each one teaches:
- Zero-shot vs few-shot diff (2–3 concrete differences):
- A new example I wrote after fixing generated code, and why:

---

## Day 128 — Chain-of-Thought for Test Design

### 📖 Learn

Chain-of-thought (CoT) asks the model to work through reasoning before the answer. For test design that can help: derive risks, map requirements to cases, think through data boundaries, then produce the case list. It is more useful for *analysis* (what could go wrong, what preconditions are missing) than for raw code generation, where a wrong reasoning chain produces confidently wrong code.

Practical versions:
- **Ask for steps, not just conclusions**: "list the risks, then the test cases they imply, then the expected results." You can check each step.
- **Use it for gap-finding**: give a requirement and ask "what cases would a careful tester consider that are missing? What assumptions am I making?"
- **Be careful with long chains**: reasoning can drift, and it can justify a bad choice. Treat the reasoning as a hint to review, not as evidence. Ask for the *why* per case so you can spot a wrong assumption early.
- **Don't require a hidden chain**: you can ask for a short rationale per test case (why this case exists, what it would catch) instead of a full internal monologue. That is usually enough and cheaper.
- **CoT is not a substitute for domain knowledge**: it can be fluent and wrong about your app's business rules. Verify against the spec/real behaviour.

Java/C# analogy: writing a test plan is like walking through the branches of a method before writing assertions — you want the conditions considered, not just the final `assert`.

### 🧪 Hands-on (~1.5 hrs)

1. Take one real requirement/feature (e.g. "password reset with token expiry"). Ask the model for: risks/edge cases → test cases → expected results → what it assumed. Keep the reasoning visible.
2. Sort its cases into: happy path, boundaries, negative/auth, state/sequencing, data, environment, accessibility/UX where relevant. Mark any case you think is wrong and why.
3. Compare with your own manual list for the same feature. Look specifically for cases you had that it missed and cases it added that you'd reject (and whether you can explain the rejection).
4. Rewrite the prompt so it gives a short rationale per case instead of a long chain. Re-run; note whether quality improved or stayed the same with less noise.
5. Save the better prompt version and the case list as a reusable artifact (e.g. `notes/reset-cases.md`).

**Correct result:** a requirement → risk → case matrix, at least 2 cases you added that you hadn't thought of, and at least 1 case you rejected with a written reason.

**Safety:** no real user data or production credentials in the prompt; use synthetic requirements.

### 🤖 AI Prompt

```text
You are a senior QA test-design coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: here is one feature/requirement: <paste requirement or describe it>. Work through it in this order: (1) risks and edge cases, (2) assumptions you are making, (3) test cases with a short rationale for each (what it catches and why it exists), (4) which cases need specific data/environment/sequencing. Then give me the case list in a table (ID | Type | Precondition | Steps summary | Expected | Priority).
Output format: the steps as short numbered sections, then the table; no long internal monologue. Flag any case you are unsure about rather than inventing a detail.
Ask me clarifying questions first if anything is ambiguous (whether the feature is UI/API/both, what the acceptance criteria say, or what test data I can use).
```

### ✅ Self-check

1. When is CoT most useful, and when is it a liability? *(most useful for analysis/risk/gap-finding; liability when it justifies wrong code or hides assumptions)*
2. Why ask for a rationale per case instead of a long chain? *(reviewable, cheaper, exposes wrong assumptions sooner)*
3. What must you still verify even with good reasoning? *(domain facts about your app/requirements — the model can be fluent and wrong)*

### 📝 Notes to write

- My feature/requirement and its top 5 risks:
- Assumptions the model made that I had to correct:
- Cases added vs cases rejected (with reasons):

---

## Day 129 — Structured JSON Output from LLMs

### 📖 Learn

Structured output means asking for (or forcing) JSON with a defined shape instead of prose. This matters when you want to machine-consume the result: feed test cases into a CSV/JSON fixture, a report, or a generator script. Two mechanisms:
1. **Prompt-level formatting** ("return only valid JSON, this schema...") — works but models sometimes wrap it in markdown or add commentary; you must parse defensively (strip fences, retry).
2. **Schema/structured-output features** (JSON schema or tool/json-mode depending on provider and SDK; parameter names differ across APIs and versions) — the platform constrains the shape. Check your provider's current docs; older examples show `response_format`, newer SDKs may expose a schema/structured-output helper.

Design the schema for consumers, not for the model: include a stable `id`, `type`, `precondition`, `steps` (array), `expected`, `priority`, `source_requirement`, and optional `risk`/`notes`. Enums for `type`/`priority` reduce free-text noise. Include an `additionalProperties: false`-style constraint if supported, and a `required` list. Validate after every call: JSON parses, required keys exist, enums valid, step count sane. On failure, retry once with the validation error, then fall back to manual/other source.

Keep a "raw" copy for debugging; store the parsed version used downstream. Version the schema (`schema_version`) so old outputs can be handled later.

In Java/C# terms: this is a DTO with validation rules — the schema is the contract, and you'd never trust an untyped string that might be null or misspelled.

### 🧪 Hands-on (~1.5 hrs)

1. Write a JSON schema for test cases (fields above, enums for type/priority, steps as an array of strings, required fields). Save as `schemas/testcases.schema.json`.
2. Prompt the model to output **only** that JSON for a small feature (5–8 cases). Do not ask for explanations in the same response.
3. Parse in Python (`json.loads`), validate with a small manual check or a JSON-schema library if available. Print a report: valid count, missing fields, bad enums.
4. Deliberately break it: ask for prose, or add an extra field, and confirm your validation catches it. Then fix the prompt/schema and re-run.
5. Store 2–3 real outputs with the schema version and the model/date used, in a scratch folder.

**Correct result:** a schema, a prompt, a parser/validator that rejects bad output, and a demo where a malformed response is caught and (optionally) retried.

**Safety:** synthetic data only; no secrets/PII in prompts; don't send proprietary logic to a public model without approval.

### 🤖 AI Prompt

```text
You are a software architect helping me consume LLM output reliably in a QA automation pipeline. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a JSON schema for generated test cases (id, type enum, precondition, steps array, expected, priority, source requirement, optional notes) for pytest/Playwright generation. Explain the difference between prompt-level JSON instructions and schema/structured-output support, and why both still need client-side validation. Then give me: the schema, a prompt that asks for only JSON, and a short Python validation sketch (parse, required keys, enum check, retry once on error with the validation message).
Output format: the schema in a fenced json block, the prompt in a text block, the Python sketch in a python block, and a 4-row table (Failure mode | Example | Detection | Fix).
Ask me clarifying questions first if anything is ambiguous (target language, whether my provider supports structured output, or how many cases per request).
```

### ✅ Self-check

1. Why validate structured output even when the platform enforces a schema? *(schemas/format can drift, requests can fail/partial, and business rules still need checking)*
2. What belongs in the schema? *(stable ids, enums, required fields, arrays for steps, a version field)*
3. What do you do when parsing fails? *(retry once with the error, then fall back; never silently accept malformed data)*

### 📝 Notes to write

- My schema (and why each field is there):
- A malformed output I caught and the fix:
- Downstream consumer (where the JSON goes):

---

## Day 130 — Function Calling / Tool Use

### 📖 Learn

Function calling (tool use) lets the model request a structured call — a name and arguments — which your code executes and returns as a tool result, so the model can continue. In QA automation the useful pattern is: the model decides *what information to fetch*, your code fetches it, the model uses it. Examples: look up a test case from your own case store; read a page's accessible snapshot; query a bug/API; fetch environment config; generate data from a defined schema.

Key design points:
1. **You own the tool.** The model only proposes arguments; you validate them (allow-list of functions, required params, range checks, no arbitrary URLs/commands). This is an execution boundary, not a suggestion.
2. **Schema the arguments** (types, enums, required) — same discipline as Day 129. Bad argument schemas cause bad calls.
3. **Return compact, structured results** and tell the model what it means; huge blobs waste context and invite copying. Handle errors as tool results (e.g. `{"ok": false, "error": "..."}`) so the model can adapt or report.
4. **Limit loops/rounds** (max tool calls), log every call (name, args, result hash/status) for auditability, and never let a tool perform destructive actions by default.
5. **Idempotency and side effects**: read-only tools by default; anything that writes (create a bug, post to Slack) needs explicit confirmation and a dry-run mode.

This is how you get "the AI reads the real data" without giving it free rein over your system. In Java/C# terms it's like an interface your code implements and the model calls through a controlled client — you decide the method list and the permissions.

### 🧪 Hands-on (~1.5 hrs)

1. Build a tiny "tool" in Python: `get_test_case(case_id)` reading a local JSON file of synthetic cases, and maybe `get_env(name)` for non-sensitive config. Keep it read-only.
2. Write a prompt/agent flow that asks the model to call `get_test_case` for 3 ids (including 1 invalid) and then summarise the cases. Use your provider's tool/function-calling API; parameter names vary by SDK/version, so check current docs.
3. Verify: valid ids return data, invalid id returns a clean error the model reports, and your code logs each call. Try an argument the model shouldn't be able to pass (e.g. a path traversal string) and confirm your allow-list/validation rejects it.
4. Add a max-rounds limit and a dry-run flag. Record what happened when you removed the limit (be careful — keep it to a tiny fake tool).
5. Write a short "tool policy" note: allowed functions, forbidden actions, logging, and who reviews new tools.

**Correct result:** a working read-only tool, logged calls, clean handling of one invalid argument, a rejection of an out-of-policy argument, and a tool-policy note.

**Safety:** read-only tools for learning; no real credentials/PII; no shell/DB write tools in this exercise; if you add write tools, require explicit approval and a dry run.

### 🤖 AI Prompt

```text
You are a platform/LLM integration engineer mentoring a QA automation developer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain function calling/tool use for a QA assistant, using read-only example tools (fetch a test case by id, fetch non-sensitive config). Cover: how the model proposes a call vs how my code executes it, argument schemas, error-as-result handling, logging/audit, limits on rounds, and a policy that prevents destructive actions. Then give me a short design (tool list + schemas + flow) and a Python sketch of the executor with allow-list validation and a dry-run flag. Do not write a full agent.
Output format: sections; a table (Tool | Read/Write | Args | Guardrail); the design in bullets; the Python sketch in a python block; a 5-item safety checklist.
Ask me clarifying questions first if anything is ambiguous (my provider/SDK, whether I have a local case store, or whether read-only is enough for this exercise).
```

### ✅ Self-check

1. Who validates tool arguments, and why? *(my code — the model's proposal is not a permission; the allow-list is the boundary)*
2. Why return errors as tool results instead of crashing? *(the model can adapt/report and the flow stays debuggable)*
3. What must be logged for auditability? *(tool name, args, result/status, timestamps, and the policy version)*

### 📝 Notes to write

- My tool list and guardrails:
- One bad call I simulated and how it was handled:
- My tool-policy note (allowed/forbidden/log/limits):

---

## Day 131 — Streaming Responses

### 📖 Learn

Streaming sends the model's output as chunks as it is generated, instead of one final blob. In QA tooling it is useful for live UIs (a chat panel, a "generating tests" progress view) and for long outputs where you want early feedback; it is optional for batch pipelines where you only need the final result.

Things to understand:
1. **Chunks are fragments**: deltas of text, sometimes with metadata (usage, role, finish reason). You accumulate text; don't assume each chunk is a complete sentence.
2. **Streaming complicates structure**: if you asked for JSON, you usually cannot validate until the stream ends. Either stream to a UI and validate at the end, or use non-streaming for machine consumption. (Some providers offer structured/streaming combinations — check docs.)
3. **Timeouts and interruptions**: a stream can stall, end early, or return an error mid-way. Handle partial output as "incomplete", never as a valid result; retry with a fresh request for batch jobs.
4. **Token/usage accounting**: streaming often still reports usage at the end; log it for cost. Long streams can cost more if you retry.
5. **UX**: show progress, allow cancel, and avoid putting untrusted streamed text into a shell/HTML without escaping (prompt-injection and XSS-style concerns — treat model output as data).
6. **Not always faster end-to-end**: first-token latency improves perceived speed; total time may be similar, and batch/offline runs don't need it.

Java/C# analogy: like reading a response stream (e.g. `HttpResponse.BodyHandlers`/streaming APIs) vs waiting for the full body — same data, different delivery and failure handling.

### 🧪 Hands-on (~1.5 hrs)

1. Make a minimal script that streams a chat completion for a fixed prompt (e.g. "list 5 risks for a login flow") and accumulates text. Print chunks as they arrive (or just accumulate and print at the end if your client is simpler).
2. Measure: time to first chunk, total time, and token/usage if reported. Compare with a non-streaming call for the same prompt.
3. Test failure handling: simulate/catch a truncated or errored stream (e.g. interrupt the request or use an invalid parameter if easy). Confirm your code marks output incomplete and does not write it to a file/report.
4. Add a cancel path (Ctrl+C / a stop flag) and ensure cleanup (close the response/stream).
5. Decide and write down: which of my tasks use streaming (UI/live) vs which stay non-streaming (batch/JSON/validation).

**Correct result:** a working streaming script, a small latency/cost comparison, a demonstrated incomplete-output guard, and a written streaming policy for my workflow.

**Safety:** don't paste secrets/PII; rate-limit your own calls; don't stream into a terminal/shell unsafely; respect provider limits.

### 🤖 AI Prompt

```text
You are a backend/LLM integration tutor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain streaming LLM responses for a QA workflow: chunk accumulation, first-token vs total latency, usage/cost, truncation/timeouts, cancellation, and why JSON output is usually validated only at the end. Include a short Python sketch that streams, accumulates, handles errors/incomplete output, and supports cancel. Then give me a decision guide: which QA tasks should stream (UI feedback) vs stay non-streaming (batch/JSON/validation).
Output format: short sections; a table (Concern | Streaming implication | What I must code); the Python sketch; a 5-line "my policy" list I can fill in.
Ask me clarifying questions first if anything is ambiguous (my provider/SDK, whether I need a UI, or whether outputs are consumed by scripts).
```

### ✅ Self-check

1. Why is partial streamed output not a valid result? *(it may be truncated/failed; only the completed response (or an explicit completeness signal) is trustworthy)*
2. What breaks when you stream JSON? *(you can't validate the shape until it finishes, so validate at the end or use non-streaming)*
3. Name two failure/UX cases you must handle. *(stall/timeout, cancellation/cleanup; plus cost/usage accounting)*

### 📝 Notes to write

- My streaming script + first-token/total times:
- Incomplete-output handling I added:
- What I will stream vs not, and why:

---

## Day 132 — Evaluating AI Output Quality (Criteria, Rubrics, Human Review)

### 📖 Learn

"Looks good" is not an evaluation. Build a small rubric with criteria, scales, and pass thresholds, and apply it consistently — otherwise you can't tell whether a prompt/model/change helped. For test generation, useful criteria:
- **Correctness**: assertions match the intended behaviour; no invented requirements/values.
- **Coverage**: key risks/paths/negatives are present (not just happy path).
- **Specificity/stable locators**: targets the right element, uses resilient strategies, no unnecessary fixed waits.
- **Maintainability**: clear names, structure/fixtures consistent, no duplication, easy to update.
- **Runnability**: it actually runs in my environment and passes/fails for the right reason.
- **Safety/privacy**: no secrets/PII, no destructive actions, data is synthetic.
- **Actionability**: a reviewer can see intent and changes without guessing.

Scale 1–3 or 1–5 per criterion with anchors (what 1 vs 3 looks like), then a decision rule: e.g. any "critical" criterion at 1 → reject; average below X → revise. Sample: 10–20 outputs, score each, and keep a simple table (ID | prompt version | model | scores | verdict | notes). Include **human review** as a required step for anything that will run in CI or affect users; AI scoring/help can triage but shouldn't be the only judge, especially for correctness. Use a couple of "canary" outputs with known issues to check the rubric detects them (a mini meta-test).

Beware: rubric gaming (output tuned to scores), halo effects (one strong criterion inflates others), and rubric drift (changing criteria mid-experiment). Version the rubric.

In Java/C# terms: this is like code review plus a static-analysis checklist with defined severities — the rubric is the checklist, the sample is the test set.

### 🧪 Hands-on (~1.5 hrs)

1. Write a rubric for AI-generated pytest/Playwright tests with 6 criteria, 1–3 scales, and a decision rule. Put it in `docs/ai-eval-rubric.md`.
2. Generate 10 tests across 2–3 prompts (or same prompt, 10 samples) and score them blindly-ish (score without looking at which prompt version if possible).
3. Compute: per-criterion averages, how many fail the decision rule, and which criteria fail most. Inspect 2 failures and write the concrete defect.
4. Canary check: take one output with a known flaw (e.g. a fixed sleep or a wrong URL) and confirm the rubric flags it. If it doesn't, fix the rubric.
5. Record the rubric version, sample size, and one recommendation for the prompt. Use the rubric again next week with a prompt change to compare.

**Correct result:** a rubric file, a scored sample table, at least 2 documented defects with fixes, a passing canary, and a before/after comparison for at least one change.

**Safety:** synthetic data; no real user records; don't paste proprietary code into public tools without approval; keep scores/notes factual.

### 🤖 AI Prompt

```text
You are a QA quality lead helping me evaluate AI-generated tests. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a practical evaluation rubric for AI-generated pytest/Playwright tests with 6 criteria (correctness, coverage, locator stability, maintainability, runnability, safety/privacy), a 1–3 scale with anchors for each, and a decision rule. Include how to sample outputs (size), how to run a canary with a known flaw, and how to involve human review. Then give me a scoring table template and explain 3 traps (rubric gaming, halo effect, rubric drift).
Output format: the rubric as a table (Criterion | 1 | 2 | 3 | Weight), the decision rule, the sample table template, and the traps. Keep it usable by one person in ~30 minutes per batch.
Ask me clarifying questions first if anything is ambiguous (my CI constraints, how much detail I need, or whether outputs are UI/API/mobile).
```

### ✅ Self-check

1. Why use a rubric instead of "does it look good"? *(consistency, comparability across prompts/models, and evidence for decisions)*
2. What is a canary output and why test the rubric? *(a known-bad output to confirm the rubric detects the flaw; validates the evaluation itself)*
3. Why is human review still required? *(correctness/business intent and safety can't be fully automated; AI scoring can miss context)*

### 📝 Notes to write

- My rubric (criteria + weights + decision rule):
- Sample results (counts, worst criteria):
- One defect found and the prompt/rubric change it caused:

---

## Day 133 — A/B Testing Prompts

### 📖 Learn

A/B testing a prompt = compare two prompt versions (A/B) on the same task and inputs, with a pre-declared metric and decision rule, then keep the better one (or neither). It is experiment discipline, not vibes.

Practical setup:
1. **Fix the inputs** — same feature, same examples/context, same temperature/params if controllable, same number of samples. Variation in inputs hides prompt effects.
2. **Fix the metric** — e.g. pass rate on a hidden/held-out check, rubric score (Day 132), time-to-acceptable-review, defect rate in review, or a mix with weights. Choose one primary metric and 1–2 guardrails (safety, cost/latency).
3. **Sample enough** — small n (e.g. 10–20 per variant) can show big differences; small differences are usually noise. Report n and don't over-interpret. If outputs are stochastic, use several samples per variant.
4. **Blind where possible** — strip version labels before scoring to reduce bias.
5. **Pre-register the decision** — "if A beats B on the primary metric by a meaningful margin and guardrails hold, adopt A; otherwise keep the current/iterate." Write it before running.
6. **One variable at a time** when possible; if you change format and examples together, you won't know which helped. Keep prompt versions and a changelog.
7. **Watch cost/latency and failure modes** — a prompt that wins on quality but doubles cost may not win overall.

Statistical caveat: with tiny samples you're doing a sanity check, not proof. In Java/C# terms it's like a benchmark of two implementations with the same input set and a stated pass criterion — repeatability matters.

### 🧪 Hands-on (~1.5 hrs)

1. Choose one task (e.g. generate 6 test cases for a feature). Define version A (current) and B (one change, e.g. added explicit "include 2 negative cases and no fixed sleeps").
2. Write the decision rule and primary metric *before* generating (e.g. rubric total, plus "no critical defects").
3. Generate N outputs per variant with identical inputs (use different seeds/temperature if available, or repeated runs). Keep raw outputs.
4. Score with the Day 132 rubric (blind if feasible). Tabulate: mean score, pass count, failures, cost/time if known.
5. Decide per the pre-written rule. If inconclusive, say so and either increase n or change one variable. Record the result in a prompt changelog (A/B entry).

**Correct result:** A/B table (n, metric, result, decision), a pre-written rule, and a changelog entry stating what you'd keep and what remains uncertain.

**Safety:** synthetic tasks/data; don't A/B on production behaviour or real user data; respect rate limits/costs; don't ship a prompt you haven't reviewed.

### 🤖 AI Prompt

```text
You are a QA engineering manager advising on prompt experiments. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: help me A/B test two prompt versions for generating test cases (A = current, B = one specific change: <describe>). Define: fixed inputs, primary metric + guardrails, sample size guidance for a small team, a pre-written decision rule, a blind scoring approach, and how to handle inconclusive results. Then give me an A/B table template and a changelog entry format for the result.
Output format: a short experiment plan (hypothesis, variants, metric, n, decision rule), the table template, and 3 pitfalls (confounded variables, noise with small n, shipping without review). Keep it practical for one person.
Ask me clarifying questions first if anything is ambiguous (the exact prompt change, whether I can run repeated samples, or what my main cost/latency concern is).
```

### ✅ Self-check

1. Why must inputs and parameters be fixed? *(otherwise you can't attribute differences to the prompt)*
2. What makes a small A/B result "inconclusive"? *(sample too small / difference within noise / guardrails violated — say so instead of picking a winner)*
3. What must be recorded for the experiment to be reproducible? *(versions, inputs, params, n, metric values, decision, date/owner)*

### 📝 Notes to write

- My hypothesis and the one change:
- A/B results (n, metric, decision):
- What I'd change to make the next test more conclusive:

---

## Day 134 — Build: Generate a Full Playwright Test File from a Prompt

### 📖 Learn

Now you build a real artifact: one complete Playwright test file (pytest style) generated from a single detailed prompt, then verified. This is the first "build" day, so the goal is a *complete, runnable* file — not fragments.

Prompt content that produces good code:
- **Target**: app/base URL, page(s), what the user does, what must be true (assertions named explicitly: URL, visibility, text, count, state).
- **Constraints**: Python + pytest + Playwright sync or async (pick one), fixtures available (`page`, `base_url`), no hardcoded waits, no network interception unless asked, one file, type hints optional, comments only where useful.
- **Data**: synthetic values or fixtures; how logins happen (demo account or fixture); avoid depending on order.
- **Negative cases**: what should NOT happen and how to assert it (e.g. error message/URL), carefully — don't assert on arbitrary copy if it may change.
- **Output**: one file path, imports, fixture expectations, no explanation inside the code; put explanation outside.
- **Ask clarifying questions** if any detail is missing (the prompt template already includes this).

Then: run it, read errors, fix. Expect the first version to have at least one of: wrong locator, a wait that is too long/short, an assertion on something not guaranteed, or a missing import. Fix by understanding, not by deleting assertions. If a test fails because the app is genuinely different, record the discrepancy (that's a finding, not just a bug in the code).

Keep a record: prompt used, model/tool, file, run result, fixes made, and time. This becomes your template for Days 135–136.

**Correct result:** a single file that runs with `pytest`, has ≥4 meaningful tests including at least one negative/edge case, uses condition-based waits, and you can explain every line and each assertion.

**Safety:** demo/synthetic data only; no real credentials/PII; don't commit secrets; if the app requires login, use a demo account or a storage-state fixture you control.

### 🤖 AI Prompt

```text
You are a senior Playwright/pytest engineer and code generator. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: generate ONE complete Playwright test file (pytest, sync API) for <app/base URL and feature>. Requirements: cover the main happy path, 2 negative/edge cases, and 1 state/sequence case. Use `page`/`base_url` fixtures, resilient locators (getByRole/getByLabel preferred), explicit assertions (URL/visibility/text/count), condition-based waits only (no fixed sleeps), no order dependence, and synthetic data. Include a module docstring with what the file covers.
Output format: a single python code block with the full file, then a short list (3–5 bullets) of assumptions I must verify and how to run it (`pytest ...`). Do not include secrets or real user data; use placeholders/demo values. If any detail is missing, ask me clarifying questions first instead of guessing.
```

### ✅ Self-check

1. What must be true for the generated file to be "done"? *(runs, meaningful assertions incl. a negative case, no fixed sleeps, explainable by me)*
2. Name two common first-generation defects and how you'd detect them. *(wrong locator → element not found/timeout; wrong expectation → fails on correct behaviour; missing import/async mismatch)*
3. When a test fails, what are the first two things you check? *(the app/behaviour vs the test's expectation; locator/state/timing — not immediately "fix the assertion to pass")*

### 📝 Notes to write

- Prompt used (paste or summarize key constraints):
- File: `<path>` — tests: N (happy/negative/edge) — run result:
- Fixes I made and why (with the error/behaviour that drove each):

---

---

## Day 135 — Review: Lint, Fix Flakiness, Add Assertions

### 📖 Learn

Generation day produces a draft; review day decides whether it is a test or a liability. Three separate jobs:

1. **Static quality (lint/format)**: formatting (`ruff format`/`black`, configurable), lint (`ruff`/`flake8` with a sane rule set), type hints/mypy if you use them, import order, unused imports, line length. Lint catches mechanical mistakes fast and keeps diffs reviewable. Don't let lint rules force style changes that hide real issues; and don't disable a rule globally to make CI green.
2. **Flakiness review**: look for fixed sleeps, arbitrary timeouts, over-broad waits, order dependence, shared mutable state/data, tests that pass by luck (assertions that would pass on empty/partial UI), reliance on network/third parties, and tests that leave state behind. Also check: unique test data, cleanup in teardown/fixtures, and failures that are easy to diagnose (good messages, traces/screenshots on failure).
3. **Assertion review**: each test should assert the thing that matters, at the right level. Strengthen: explicit expected values, specific status/URL/text, counts, and negative assertions where relevant. Weaken/remove: tautologies (`assert True`), assertions on incidental UI text that may change, over-specific error strings, assertions that don't fail when the bug happens (mutation check: would this test fail if the feature broke?). Prefer a few strong assertions over many weak ones.

Also review **maintainability**: names that say the intent, one reason per test, no duplicated setup that hides differences, and fixtures that don't leak between tests. And review **diagnosability**: if it fails, can you tell why in 30 seconds (clear assertion message, trace, screenshot, logs)?

**Correct result:** a file that is lint-clean (or exceptions documented), has no fixed sleeps, has ≥1 assertion per critical behaviour that would fail if the feature broke, and has been run at least 2–3 times with stable results (or a documented, investigated flake).

**Safety:** don't disable security/privacy rules to pass lint; don't add `try/except: pass` around assertions; don't weaken assertions to reach green; keep secrets out of logs.

### 🤖 AI Prompt

```text
You are a senior QA automation reviewer for pytest + Playwright tests. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review the test file(s) I paste for (a) lint/format issues and naming, (b) flakiness risks (fixed sleeps, brittle waits, order/state dependence, weak isolation), and (c) assertion quality (tautologies, over-specific text, missing negative/edge assertions, assertions that wouldn't catch a bug). Then produce a revised version that fixes only what is justified, keeping test intent intact.
Output format: (1) a table (Issue | Type (lint/flake/assert/maintain) | Severity | Why it matters | Proposed fix), (2) the revised code in one python block with a short changelog of changes, (3) a "waiting rules" cheat sheet, (4) a list of anything you would not automate or would flag for manual/exploratory testing. Ask me clarifying questions first if anything is ambiguous (CI timing, whether messages are localised, or whether I use Appium).
```

### ✅ Self-check

1. Why is a bare `wait_for_timeout(3000)` usually wrong? *(it neither waits for the condition nor guarantees stability; it just guesses)*
2. What should an error assertion check? *(the specific error/status/key outcome, stable enough not to break on copy edits)*
3. When is a skip acceptable? *(with a reason, a ticket, and a plan to fix — not to hide a failure)*

### 📝 Notes to write

- Before/after waiting changes:
- Assertions tightened vs loosened (and why):
- My waiting cheat sheet:

---

## Day 136 — Refactor to POM and Add Reporting

### 📖 Learn

Page Object Model (POM) separates *what the page offers* (locators/actions) from *what the test verifies* (intent/assertions). Benefits: UI changes update one place, tests read like business steps, and reuse across tests. Costs/caveats: over-abstraction (a page object per tiny element, or methods that hide assertions) makes tests worse; POM is not required for one-off tests; keep page objects focused and make actions that perform steps explicit.

Practical shape (pytest):
- `pages/<name>_page.py` with a constructor taking `page`, locator properties/attributes, and action methods (`login`, `add_to_cart`, `checkout`) that *do things*, not assert (assertions usually belong in tests, or in a small number of explicit "expect" helpers — decide and stay consistent).
- `tests/` uses the page objects; fixtures construct them (`@pytest.fixture` returning a page object, or a factory).
- Shared flows/config in `conftest.py`; keep locators in one place per page.
- Avoid business logic inside page objects; avoid tests that call 10 methods when the intent is one check.

Reporting: Allure (or your chosen reporter) gives steps, attachments (screenshots/traces), categories/severity, and history/trends. Practical pattern: attach on failure (via fixture hook or Allure step), group tests by feature/epic, add environment info (base URL, env, build), and keep artifacts in CI. Allure has pytest integrations and `allure-pytest`; exact decorators/fixtures vary by version — check docs. Also make sure failures produce actionable artifacts without leaking secrets (don't attach tokens/PII).

In Java/C# terms: POM is like separating a UI/page class from the test method (page object ≈ a wrapper class for a screen, tests ≈ scenarios); reporting is like a test report with pass/fail and evidence.

### 🧪 Hands-on (~2 hrs)

1. Take your Day 134 file (and Day 125 library if useful). Create `pages/` with 1–2 page objects. Move locators and actions; keep tests readable.
2. Refactor in small commits: first page objects (no behaviour change), then update tests, then run. If something breaks, fix the abstraction rather than reverting blindly.
3. Add one shared fixture for construction/base URL and one for failure artifacts (screenshot/trace on failure). Avoid attaching sensitive data.
4. Add reporting: configure the Allure (or chosen) reporter, add a couple of steps/attachments where they help, and run `pytest` with the report enabled. Confirm you can open/read the report and that a deliberate failure shows evidence.
5. Write a short `docs/page-objects.md` (or README section): conventions (naming, where assertions live, when not to use POM), and a note on which tests stayed procedural and why.

**Correct result:** page objects used by tests with no duplicated locators, a readable report with at least one failure evidence, and a short conventions note; suite still green (or failures explained).

**Safety:** demo/synthetic data; don't attach tokens/PII/screenshots containing real user data; keep secrets in env/CI, not in code/reports.

### 🤖 AI Prompt

```text
You are a senior test automation architect reviewing and refactoring a pytest + Playwright suite. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: refactor my test file(s) into a light Page Object Model (pages/ with locators and actions, tests with intent/assertions, conftest fixtures), and add reporting/evidence (Allure or equivalent, screenshot/trace on failure, environment info). Explain when POM is overkill and which tests to leave procedural. Keep behaviour identical first, then improve readability.
Output format: (1) target directory tree, (2) the page object(s) and updated test(s) in python blocks, (3) fixture/reporting config snippets, (4) a short conventions doc template, (5) a 4-row table (Change | Risk | How I verify it | Rollback). Ask me clarifying questions first if anything is ambiguous (my Allure version/setup, whether I want sync or async, or how much abstraction I want).
```

### ✅ Self-check

1. What belongs in a page object vs a test? *(actions/locators vs intent/assertions; avoid hiding business logic or all assertions)*
2. Why run before/after separately? *(to prove the refactor didn't change behaviour and to catch abstraction mistakes early)*
3. What must never be attached or logged in reports? *(secrets, tokens, real PII; and noisy/proprietary data if policy forbids)*

### 📝 Notes to write

- Before/after structure (tree or bullets):
- One abstraction decision I made and why (or why I skipped POM):
- Report evidence I can now use for a failure:

---

## Day 137 — Practice: 10 Manual Cases → Automated with AI

### 📖 Learn

This is a conversion drill, not a generation sprint. Take 10 manual test cases you already wrote (or craft 10 for a small feature) covering: 2 happy paths, 3 negatives/validation, 2 boundaries/data, 2 state/sequence, and 1 that you expect is hard to automate. For each: decide automate vs manual/hybrid, then automate the automatable ones with AI assistance and your review.

Discipline that makes this useful:
1. **Convert, don't copy**: map manual steps to stable actions and assertions; drop steps that are UI-exploration, not checks (or keep them as a note).
2. **Prioritise by risk and value**, not by ease. A trivial test that always passes may be low value; a high-risk negative may be worth more.
3. **Handle the hard one deliberately**: if it needs complex state, third-party flows, or visual judgement, mark it manual/exploratory or use a hybrid (API setup + UI check). Don't force it into a brittle UI test.
4. **Expect different effort per case**: AI may nail simple assertions and struggle with conditional flows, file uploads,/multi-step auth, or timing. Record where it struggled — that's your learning signal.
5. **Verify each**: run it, mutation-check a few (break the expected behaviour mentally or with a feature toggle/test double), and confirm it fails when it should.

Track a small table: Case ID | Manual approach | Automate? | Tool/approach | Runtime | Flaky? | Notes/AI used. At the end, summarise: how many automated, how many manual/hybrid, what AI was bad at, and what you'd do differently.

**Correct result:** 10 documented decisions with a working automated subset (≥6 ideally), a couple of mutation-checked tests, and a written summary of AI strengths/weaknesses on your own cases.

**Safety:** use synthetic data and demo accounts; no real PII/credentials; if automating against a real system, get approval and use test accounts; keep any load/third-party interactions within allowed limits.

### 🤖 AI Prompt

```text
You are a QA automation coach helping me convert manual test cases into automation with AI assistance. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: here are 10 manual cases for <feature/app>: <paste cases or describe them>. For each: recommend automate vs manual/hybrid, the best approach (UI/API/hybrid, tools), key assertions and data needs, and risks. Then generate pytest/Playwright (or API) code for the automatable ones (I'll paste more context), with explicit assertions and condition-based waits, and flag any case you think is a poor automation candidate.
Output format: (1) a table (Case | Automate? | Approach | Key assertions | Data | Risk), (2) code for up to 3 cases first (not all 10), (3) a "poor automation candidate" list with why, (4) what I should verify before trusting the code. Ask me clarifying questions first if anything is ambiguous (app access, whether API setup is allowed, or my runtime constraints).
```

### ✅ Self-check

1. What makes a manual case a poor automation candidate? *(complex/unstable state, judgement/visual, expensive setup for low value, third-party flakiness)*
2. Why record "AI struggled" per case? *(it shows where prompts/approach need work and prevents over-reliance)*
3. How do you know an automated test isn't vacuous? *(it fails when the behaviour is broken — mutation/check, or a deliberate negative test)*

### 📝 Notes to write

- My 10-case table (automate vs manual/hybrid):
- The 2–3 AI generated (and how I verified them):
- What AI was bad at, and my next prompt/approach change:

---

## Day 138 — Practice: Locator Healing Suggestions and Validation

### 📖 Learn

"Locator healing" (self-healing) is the idea that a test can detect a broken/stale locator and propose a replacement, then either auto-apply (risky) or suggest to a human (safer). In this practice you focus on **suggestions and validation**, not blind auto-fix.

Why locators break: UI markup/labels change, dynamic IDs, iframes/shadow DOM, locale/text changes, timing (element not yet rendered), or the test targeting the wrong element (a common and dangerous failure: it still passes because it found a different element).

Good locator strategy (roughly in order of preference): user-facing semantics/roles and accessible names, labels/text for form fields, test IDs where the app supports them, then stable structural attributes; avoid absolute XPath and long CSS chains; be careful with text that changes (locale/currency) and with "contains" that can match multiple elements.

How to evaluate a healing suggestion:
1. **Specificity/uniqueness**: does the candidate resolve to exactly the intended element in the current DOM? (count matches; scope within the right container/card)
2. **Stability**: will it survive likely UI changes (class hashes, reorders, copy changes)? Prefer semantics/roles/test ids over generated hashes.
3. **Intent**: is it the same element/action, not a lookalike (e.g. a similar button elsewhere)? Check the surrounding context and accessible name.
4. **Behavioural proof**: run the test with the new locator; ideally verify the action affects the right thing (e.g. cart count, expected navigation) and that it fails when the element is genuinely absent.
5. **Explanation**: the suggestion should say why it matches and what it assumes; if it can't explain, don't apply.
6. **Guardrails**: cap auto-healing; log suggestions; require review for anything that changes assertions or scope; never let healing silently skip a step or broaden a locator to "first match".

Validation techniques: compare counts/uniqueness, inspect the element (role/name/attributes), run with a narrowed scope, test on a second environment/branch if possible, and use a negative check (ensure the locator doesn't match multiple elements). Treat auto-healing as a candidate generator with human approval for anything that will run in CI.

**Correct result:** 2–4 broken locators (or a deliberately broken locator) with a table of candidate vs rejected suggestions, the reason for rejection, a validated fix, and a note on whether auto-apply would have been safe (usually: not without review).

**Safety:** don't point healing at production data/actions; keep experiments on a branch; no secrets; don't let a tool modify files outside your project without review; be careful with third-party/closed apps you don't have permission to test.

### 🤖 AI Prompt

```text
You are a Playwright locator specialist and code reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: here is a failing test/locator error and the relevant HTML/accessible snapshot (paste): <paste>. Suggest 3 candidate replacements for the broken locator, then validate them: uniqueness/specificity, stability, intent (same element), and behavioural proof. Rank them and recommend one, plus what to check before applying. Also list red flags (ambiguous text, dynamic hashes, multiple matches, lookalike elements) and a short rule for when auto-healing should be disallowed without human review.
Output format: (1) a table (Candidate | Why it matches | Unique? | Stable? | Risk | Verdict), (2) the recommended locator code, (3) a validation checklist I can run, (4) red flags and the auto-heal policy. If the HTML is insufficient, ask me clarifying questions first rather than guessing.
```

### ✅ Self-check

1. What does "unique" mean for a locator and why does it matter? *(it resolves to exactly one intended element in scope; multiple matches can pick the wrong element and still pass)*
2. Why prefer roles/labels/test ids over generated classes or absolute XPath? *(more stable and closer to user intent; less tied to implementation/hashing)*
3. When is auto-healing acceptable? *(rarely without review; safe only for read-only, well-validated suggestions with logging and a rollback path)*

### 📝 Notes to write

- Broken locator / error summary:
- Candidates and why I rejected some:
- The validated fix and the proof it works:
- My auto-heal policy (when allowed, what's logged, who reviews):

---

## Day 139 — Review and Documentation (Prompt Library Versioning, Lessons Learned)

### 📖 Learn

Phase 4 ends with consolidation: what you built, what you learned, and what your team can reuse. Documentation makes the work repeatable and auditable; without it, next month's you (or a teammate) won't know why a prompt looks the way it does or why a test is structured that way.

Prompt library versioning (recap, applied): each prompt file has id/title/version/owner/tags/date, placeholders for inputs, a changelog entry with the measured effect where available, and a rule that changes go through review. Version *behavior* changes (constraints, examples, output schema) not just typos. When you roll back, roll the prompt and the expected output/usage notes together. Record which prompt version produced a given result (especially in metrics/retro).

Documentation that earns its place:
- **README/index** for prompts: how to use, placeholders, safety rules, where outputs go, who reviews.
- **Decision records (short)**: what we changed, why, what we measured, what we rejected. Ten lines beats a vague essay.
- **Lessons learned**: concrete, dated, with evidence ("few-shot with 2 login examples improved style but duplicated the cart flow; fix: add a negative-example and an explicit 'adapt, don't copy' instruction").
- **Known limitations / when not to use AI**: for each area, what it still gets wrong and the review gate.
- **Repro steps**: prompt version, model/tool (as known), inputs, command to run, expected result. Keep it lightweight enough that people actually use it.

In Java/C# terms: this is like documenting a shared library (README, changelog, known issues) and a short ADRs/decision log — not a novel.

### 🧪 Hands-on (~1.5–2 hrs)

1. Update the prompt library: version the prompts you used in Days 127–138, add changelog entries (what changed, why, effect if measured), and fix placeholders so prompts are copy-paste safe.
2. Write `docs/lessons-learned.md`: 5–8 concrete lessons from this phase, each with a situation, what happened, the change, and the evidence (or "not measured" if honest).
3. Write a short `docs/phase-4-retro.md`: what worked, what didn't, time spent (rough), defects found, flakiness handled, and 3 concrete changes for Phase 5.
4. Add a "when not to use AI / review gates" section to the prompts README: which outputs require human review (code that runs in CI, anything with write access, anything touching real data).
5. Clean up scratch: remove secrets/PII, archive useful outputs with versions, and note what you deliberately did not keep and why.

**Correct result:** versioned prompts with changelog entries, a lessons-learned file with evidence/uncertainty, a retro with 3 next actions, and a review-gate note.

**Safety:** redact secrets/PII before sharing; check org policy for storing proprietary logic in prompts/docs; don't publish private app code or customer data; keep credentials out of docs and commits.

### 🤖 AI Prompt

```text
You are a QA engineering documentation reviewer and writing coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: help me finalize Phase 4 documentation. Here is my notes/draft: <paste>. (a) propose a prompt-library versioning/changelog convention (fields + entry format), (b) turn my notes into 5–8 concrete lessons-learned entries (situation | what happened | change | evidence or "not measured"), (c) draft a short retro with 3 next actions for Phase 5, and (d) propose a "when not to use AI / review gates" section for the prompt README. Keep it concise and practical.
Output format: the convention as a template, the lessons as a numbered list or table, the retro as short bullets, and the review-gate section in markdown. Flag anything in my notes that is unsupported or too vague so I can fix it. Ask me clarifying questions first if anything is ambiguous (audience, length limits, or what I can share publicly).
```

### ✅ Self-check

1. Why version prompts and record which version produced a result? *(reproducibility, rollback, and knowing what actually helped)*
2. What makes a lesson "learned" rather than a remark? *(a concrete situation, a change, and evidence or an explicit "not measured")*
3. What is a review gate, and who owns it? *(a required human checkpoint for defined outputs, with a named owner and reason)*

### 📝 Notes to write

- Prompt versions + changelog entries:
- 5 lessons (situation → change → evidence):
- Retro + 3 next actions for Phase 5:

---

## Day 140 — Phase 4 Assessment (Self-Quiz + Milestone)

### 📖 Learn

This is a milestone, not a new topic: check whether you can *do* Phase 4 work, not just recognise terms. Do it closed-book first (no AI), then use AI only to check explanations after you answer. Aim for honest scores and specific gaps, not a perfect quiz.

What Phase 4 should have given you: working knowledge of AI code/test generation tools and prompt techniques (few-shot, CoT-ish reasoning, structured JSON, tool use, streaming), a review/evaluation discipline (rubrics, canaries, A/B thinking), a small real artifact (generated Playwright tests, refactored to POM with reporting), conversion practice (manual → automated), locator healing judgement (suggest/validate, don't blind auto-fix), and documentation/retro habits. The assessment should probe the parts that are easy to fake: why a test is flaky, why an assertion is weak, why a locator is unsafe, and what you'd reject in generated output.

If you can't explain a concept in plain language and map it to a Java/C# idea, mark it a gap. Gaps are normal; turn them into a Phase 5/next-phase list with a concrete exercise.

Suggested format: 20 questions (mix: multiple choice, short answer, "what's wrong with this code/prompt"), then a small practical checkpoint (generate or fix one test, validate one locator suggestion, write one rubric criterion). Score yourself, then verify with AI/a source. Record: score, top 3 gaps, and the exercise you'll do first.

**Correct result:** a completed self-quiz with answers reviewed, a practical checkpoint you actually ran, a gap list with next actions, and a milestone note you could show someone else (what you can build, what you must review, what you still can't do well).

**Safety:** use demo/synthetic data in any practical checkpoint; don't paste secrets/PII; if you use AI to check answers, still verify key facts against docs; don't claim mastery you haven't practised.

### 🤖 AI Prompt

```text
You are a QA automation assessment reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: create a 20-question Phase 4 self-assessment (days 113–140) covering: AI coding/test-gen tools, few-shot prompting, chain-of-thought for test design, structured JSON output, function/tool use, streaming, evaluation rubrics, A/B testing prompts, building/refactoring Playwright tests to POM with reporting, manual-to-automated conversion, locator healing suggestions/validation, and documentation/prompt versioning. Mix multiple choice, short answer, and 2–3 "spot the problem" code/prompt items. Put answers and brief explanations AFTER the questions (separate section).
Output format: questions numbered, then an answer key with explanations, then a 5-question "practical checkpoint" (do it, don't just answer), then a scoring guide (what a pass looks like) and 3 common gaps to watch for. Don't make it trivia-heavy; prioritise judgement and review skills.
Ask me clarifying questions first if anything is ambiguous (whether I want Playwright-only or include API/mobile, or how strict the pass bar should be).
```

### ✅ Self-check (assessment checklist)

1. Can I generate a runnable Playwright test file from a prompt, then review/fix it without blindly accepting? *(practical checkpoint)*
2. Can I explain when few-shot/CoT/JSON-schema/tool-use helps, and when each is the wrong tool? *(conceptual)*
3. Can I evaluate generated tests with a rubric, find at least one real defect, and justify a prompt change? *(review/evaluation)*
4. Do I know how to refactor lightly to POM, add reporting/evidence, and avoid over-abstraction? *(code)*
5. Can I judge locator suggestions for uniqueness/stability/intent and state when auto-healing needs review? *(locator safety)*
6. Can I document a decision, a lesson with evidence, and a review gate concisely? *(communication)*

### 📝 Notes to write

- Self-quiz score (X/20) + practical checkpoint result:
- Top 3 gaps (and the first exercise for each):
- What I can build/review today vs what I still can't do well:
- Milestone note (3–5 lines) I could show a teammate/manager:

---

*End of Phase 4 (Days 113–140). Next: Phase 5 — self-healing/flaky test strategy and advanced AI-assisted maintenance.*