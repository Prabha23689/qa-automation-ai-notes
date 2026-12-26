# Phase 5 — Self-Healing & Smart Tests (Days 141–168)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web/API/mobile.
> **Daily time:** ~1.5 hrs weekdays, 3 hrs weekends (Phase 5 mini project spans Days 162–168).
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.
> **Stack assumption:** Python + pytest (+ `pytest-rerunfailures`, `pytest-playwright`), Playwright for web, Healenium/LLM heuristics for self-healing, Percy/Applitools/BackstopJS for visuals, GitHub Actions.

**Phase goal:** stop treating every broken test as a coding problem. Learn to *detect* flakiness with data, *contain* it (quarantine) without hiding it, and *heal* selectors with a deliberate, observable fallback chain — then build a small self-healing framework and a visual-regression pipeline you can defend in review.

---

## Day 141 — Common Failure Causes (Break 5 Locators on Purpose)

### 📖 Learn

A failing assertion is rarely one thing. Group causes so you triage fast: **locator fragility** (too broad/narrow, positional, text-based), **timing** (element appears late/early, animation, network slow), **data** (leftover rows, duplicate IDs, wrong fixture), **state** (session, cookie, storage, previous test), **environment** (browser/OS/device, service down, cert, locale), and **expectation** (wrong assertion, stale requirement). Most real "flaky" suites are 40% locator fragility, 30% timing, 20% data/state, 10% environment — roughly, and it shifts with your app. Knowing the bucket tells you the fix: a stronger locator (149) vs a wait fix (144) vs a reset (146). Don't "fix" by adding sleeps; that hides the bucket. In Java/C# terms: a brittle `findElementByText` is a hard-coded index; a well-structured locator is an abstraction with one replacement point.

**Deliverable:** a failure-cause triage table you will reuse for the whole phase (cause → symptom → first check → typical fix).

### 🧪 Hands-on (~1–1.5 hrs)

1. Open a demo site you control or a public demo (e.g. `saucedemo.com` on Playwright docs examples) and write `test_break_locs.py` with 5 tests, each asserting correctly but locating badly:
   - `page.locator("div > div:nth-child(3) > button")` (positional)
   - `page.get_by_text("Add to cart")` when the same label appears twice (ambiguous)
   - `page.locator("//input[@type='text']")` (broad)
   - a class name like `.btn_primary` / `.input_large` (generated, changes with CSS/theme)
   - an XPath that depends on a wrapper div added later
2. Run each: `python -m pytest test_break_locs.py -q` and record the exact error.
3. For each, rewrite with a stable strategy: `get_by_role(button, name="Add to cart")`, `get_by_test_id("...")`, `data-testid`, or scoping (`locator(".cart").get_by_role(...)`).
4. Keep both versions in the repo (branch or commented block) so you can compare error messages.

**Correct result:** 5 documented failures (screenshot of error + one-line diagnosis) and 5 passing replacements, with no `time.sleep`.

**Safety:** demo/public sites only; no real accounts, no PII, no load testing; respect the site's terms and rate limits.

### 🤖 AI Prompt

```
You are a senior QA automation coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: for a beginner Python/Playwright learner, explain the 6 common failure causes of automated UI tests (locator fragility, timing, data, state, environment, wrong expectation) with a one-line symptom and first diagnostic step each. Then give me an exercise: write 5 deliberately brittle Playwright tests (positional selector, ambiguous text, broad tag, generated class, fragile XPath), run them, and ask me to fill a triage table (test → error → cause → stable replacement). Provide the table template and 2 worked examples, but not all 5 fixes.
Output format: short intro, the table template, and 2 worked examples. Ask me clarifying questions first if anything is ambiguous (which app/demo site I'm using, or whether I want Python/Playwright or Java/Selenium).
```

### ✅ Self-check

1. Name 4 failure buckets and one first check for each. *(locator → inspect element in DevTools/Playwright trace; timing → trace/network; data → inspect fixture/DB; state → fresh context/run; env → browser/OS/version; expectation → re-read requirement)*
2. Why avoid `sleep`? *(It hides timing bugs, slows suites, and doesn't fix the real cause; auto-wait/explicit waits are condition-based.)*
3. What does "locator fragility" mean? *(A selector breaks when the UI markup/structure changes even though the behaviour is correct.)*

### 📝 Notes to write

- My 5 broken locators + error messages:
- My triage table (cause → check → fix):
- One pattern I now avoid and why:

---

## Day 142 — Flaky Test Detection and Causes

### 📖 Learn

Flaky = passes and fails on the same code, same data, same environment (definition is stricter: identical inputs and conditions). Detect by **repeated runs**, not one run: run the suite N times (e.g. 10–20) on a fixed commit with fixed data, and record pass/fail per test. A test that passes once tells you nothing. Classify causes: **timing/race** (async UI, slow endpoint, animation, startup), **data** (shared/unique collisions, order dependence), **state** (session/DB/queue not reset), **environment/network** (flaky proxies, third-party, resources), **parallelism** (same resources, DB locks, port conflicts), and **genuine nondeterminism** (random IDs, timestamps, sorting, floating point, geolocation). Important nuance: a test that fails because of *your* code's race is still flaky from the suite's perspective but needs a code fix, not a retry. Record run metadata: commit SHA, branch, env, seed, browser/OS, worker count, timestamp. In Java/C#: a flaky test is like a race condition — retries mask it, fixes remove it; and like a unit test that depends on static/global state.

**Deliverable:** a flakiness measurement plan (how many runs, what metadata, how you'll classify).

### 🧪 Hands-on (~1–2 hrs)

1. Take your existing small suite (or 10–15 Playwright tests against a demo app) and freeze a commit.
2. Run 10 times sequentially: `python -m pytest -q` in a loop (`for i in $(seq 1 10); do python -m pytest -q; done`) — or use a script that logs each run to `runs/run_$i.txt`.
3. Build a simple tally: per test, pass/fail counts; compute flake rate = tests failing at least once / total tests, and report per-test counts.
4. For any failing test, reproduce with `--headed` and `--tracing=on` (Playwright) or `--setup-show`/`-x` to see the step; capture trace/screenshot, and note time-to-fail (immediately vs 20s).
5. Classify each flake into one cause; if you can't, mark "unknown — needs more data" rather than guessing.

**Correct result:** a table of 10–15 tests × pass/fail over 10 runs, plus a cause for every flake (or an honest "unknown"), and a note on which tests are 100% stable.

**Safety:** local/demo app only; no secrets; don't hammer third-party services with 10× runs without checking their limits; clear generated data between runs.

### 🤖 AI Prompt

```
You are a QA reliability analyst. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain how to detect flaky tests empirically, in ~250 words: repeated-run design, how to compute flake rate and "failed at least once" vs "always failed", the metadata you must record (commit, env, seed, browser/OS, parallelism), and a taxonomy of causes with a distinguishing signal for each. Then give me an exercise: a 10–15 test suite run 10 times on a fixed commit, and ask me to produce a results table and classify every flake. Give the table template and the classification rules, not the results.
Output format: definition, a table template (test | runs | passes | fails | cause | evidence), and a short "don't do this" list (e.g. retry-everything). Ask me clarifying questions first if anything is ambiguous (suite size, whether I have API access, or whether I run locally or in CI).
```

### ✅ Self-check

1. Define flaky precisely. *(Same code/data/environment, different outcome on repeat runs.)*
2. Why is one passing run insufficient? *(A flake can be rare; you need repetition and metadata to see it and attribute it.)*
3. Flaky vs "buggy test": what's the practical difference? *(A buggy test fails consistently and needs fixing/review; flaky fails intermittently and needs cause analysis, not just a retry.)*

### 📝 Notes to write

- My run plan (N times, metadata):
- My results table summary:
- Flakes I classified vs "unknown":

---

## Day 143 — Retry Strategies (pytest-rerunfailures, Playwright Retries) and Tracking Flaky Rate

### 📖 Learn

Retries are a **containment** tool, not a fix. In Python/pytest: install `pytest-rerunfailures` (`pip install pytest-rerunfailures`), then `--reruns 2 --reruns-delay 1` (seconds between attempts); you can scope it per test with `@pytest.mark.flaky(reruns=2)` (from pytest-rerunfailures) or globally in config, and `--only-rerun <nodeid>` to retry a specific test — check `pytest --help` for your installed version, since option names evolve. In Playwright: `retries` in `playwright.config` (or CLI `--retries=1`) replays the whole test on failure, and `expect` retries assertions within a test (auto-retrying web-first assertions) up to the timeout. Key distinctions: Playwright's retry re-runs setup+test (state must be clean), pytest-rerunfailures re-runs the test function (fixtures re-created if function-scoped); a retry can hide a real defect and costs time, so cap it (1–2), log why a rerun happened, and treat "rerun needed" as a signal, not a green result. Measure: rerun ratio = reruns / total test executions; flaky rate from Day 142. Also know `pytest.mark.flaky` ambiguity: that marker belongs to pytest-flaky, a different plugin — don't mix assumptions. In Java: Surefire/FailSafe retry rules are similar; C# xunit/dotnet test retries are plugins/settings.

**Deliverable:** a retry policy document (defaults, per-test exceptions, max, delay, logging) with before/after rerun metrics.

### 🧪 Hands-on (~1–1.5 hrs)

1. `pip install pytest-rerunfailures`; add `--reruns 2 --reruns-delay 2` to a config (or CLI) and run a known-flaky test.
2. Capture evidence that a rerun worked: `pytest -q --reruns 2` output showing `RERUN`/`PASSED` (names/format depend on version), and the number of attempts in your logs.
3. Compare three configs on the same 10 runs: no retries; `--reruns 1`; `--reruns 2`. Record total wall time and pass counts. Show why unlimited retries inflate CI time and hide failures.
4. Add a marker for a genuinely flaky test (or use `--only-rerun`) and document the reason in the test docstring: "retried because <cause>; fix tracked in <ticket>".
5. Compute rerun ratio and flaky rate from your logs (Day 142 table).

**Correct result:** 3 compared runs with a time/pass table, a written retry policy with a cap, and every retry annotated with cause + ticket (or a clear "needs fix").

**Safety:** local/demo env; don't point retries at production or rate-limited APIs; ensure clean state between attempts or you'll mask state bugs; no secrets in logs.

### 🤖 AI Prompt

```
You are a test reliability engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain retry strategies in Python/pytest (pytest-rerunfailures: --reruns, --reruns-delay, --only-rerun, per-test marking, fixture re-creation implications) and Playwright (config retries vs auto-retrying expect assertions, whole-test retry, state-clean requirement), in ~250 words. Include a table: Approach | What repeats | What resets | Risk. Then give me an exercise: run a known-flaky test with 0/1/2 retries, capture attempts and wall time, and fill a comparison table plus a retry policy with a cap and annotations. Do not invent option names — tell me how to confirm them with pytest --help for my version.
Output format: the comparison, policy, and a note on version differences. Ask me clarifying questions first if anything is ambiguous (pytest version, whether I use Playwright config or CLI, or CI time budget).
```

### ✅ Self-check

1. Why is a retry not a fix? *(It can mask real defects, inflate time/cost, and hides state/timing issues unless logged and tracked.)*
2. What must be true for a Playwright whole-test retry to be valid? *(Clean/reset state and deterministic setup; otherwise you're testing leftover state.)*
3. What metric makes retries visible? *(Rerun ratio plus a log/annotation per rerun tied to a cause and ticket.)*

### 📝 Notes to write

- My retry policy (cap, delay, scope):
- 0/1/2 retry comparison (time, passes, reruns):
- Rerun ratio and what it tells me:

---

## Day 144 — Wait Strategies Deep Dive (Auto-Wait, Explicit Waits, networkidle)

### 📖 Learn

Playwright's **auto-waiting**: actions wait for the element to be attached, visible, stable (not animating), enabled, and receive events (actionability checks), and web-first assertions poll until timeout or pass. That's why `page.click` usually needs no sleep. **Explicit waits** are condition-based code: `expect(locator).to_be_visible(timeout=...)`, `expect(locator).to_have_text(...)`, or `page.wait_for_selector`/`wait_for_response`/`wait_for_url` for specific conditions; prefer asserting on UI state over guessing delays. `page.wait_for_load_state("networkidle")` waits until there are no network connections for ~500ms (network is "idle") — useful for some legacy apps, but **discouraged as a general sync point**: polling/analytics/long-lived connections (WebSockets, SSE, beacons) can keep it from idling, and it can add seconds. Better: wait for a specific API response, a DOM element, or app-level readiness. For APIs/Python `requests`/clients, use timeouts and retry-with-backoff for transient errors; for mobile (Appium), explicit waits on element visibility/availability and avoid fixed sleeps. In Java/C#: explicit wait ≈ `WebDriverWait`/`Thread.Sleep` is the anti-pattern; abstraction = one `wait_for_ready()` helper used everywhere.

**Deliverable:** a wait-strategy decision rule (when auto-wait suffices, when explicit wait, when never networkidle) applied to 3 real flows.

### 🧪 Hands-on (~1–1.5 hrs)

1. Write `test_waits.py` with three flows on a demo app: (a) click that navigates — rely on auto-wait + `expect` on destination element; (b) content loaded via XHR/fetch — wait for a specific response or element, not `networkidle`; (c) a slow-loading widget — use `expect(...).to_be_visible(timeout=5000)` and, if needed, `expect(...).to_contain_text`.
2. Add a deliberate `networkidle` variant and measure the difference in runtime; then replace it with a condition-based wait and re-measure.
3. Deliberately cause a slow response (add a 2s delay in a demo/backend if you control it, or use a route interception `page.route("**/api/**", ...)` with a delay) and verify your wait times out with a clear message rather than hanging.
4. Document: which waits you used, why, and the failure message you'd see if the app is genuinely slow.

**Correct result:** 3 passing flows with explicit waits on conditions, a measured note on why `networkidle` was removed/replaced, and one clean timeout error example.

**Safety:** demo app/local server; use route interception for delays instead of slowing real services; avoid long global timeouts that hide failures (keep timeouts short and intentional); no PII.

### 🤖 AI Prompt

```
You are a Playwright coaching engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain wait strategies in ~250 words: Playwright auto-wait/actionability, web-first assertions and explicit expects, `wait_for_load_state` options (esp. networkidle and why it's discouraged), and when to wait for a specific response/element; include a table: Situation | Strategy | Why | Anti-pattern. Then give me an exercise: three flows (navigation, XHR-loaded content, slow widget) with a delayed route, and ask me to write the waits and explain each choice plus what the timeout failure looks like. Include how this maps to Java/Selenium explicit waits and why Thread.sleep is an anti-pattern.
Output format: the table, three short code sketches, and a decision rule. Ask me clarifying questions first if anything is ambiguous (app type, whether I control a backend, or my timeout preferences).
```

### ✅ Self-check

1. What does auto-wait check before an action? *(Attach/visible/stable/enabled/receives events, plus assertion polling.)*
2. Why is `networkidle` a poor general sync? *(Long-lived connections/polling can prevent idleness, adding delay or never firing; it doesn't prove app readiness.)*
3. Better than a fixed wait? *(A condition/expectation tied to the outcome you need, with a short timeout and a clear failure.)*

### 📝 Notes to write

- My 3 flows + waits used:
- networkidle vs condition-based (timing, risk):
- One timeout failure message I'd expect:

---

## Day 145 — Test Isolation and Independence

### 📖 Learn

Isolation = each test starts from a known state and doesn't rely on another test's side effects; independence = order doesn't matter, and running a single test alone passes. Practical levers: fresh browser context per test (Playwright isolates contexts; `storage_state` for logged-in setups but reset per suite where possible), unique data per test (UUID/suffix + cleanup), no shared mutable globals/variables, explicit teardown (delete created records/accounts), and avoid ordering assumptions (no "test A creates what test B reads"). Parallelism exposes what serial runs hide: shared DB rows, ports, files, caches, and third-party accounts. Also separate *test* isolation from *environment* isolation (a shared staging DB is a shared state problem). In Java/C#: static/singleton state and shared test fixtures are the same trap; DI/instance state vs static is the analogy — prefer per-test instances and explicit setup/teardown, and make the test's contract (preconditions) explicit. A useful test: run tests in random/reversed order and singly (`pytest -k`, or a single node id) — a test that only passes in sequence is not isolated.

**Deliverable:** an isolation checklist + a list of shared-state risks in your suite with a mitigation each.

### 🧪 Hands-on (~1–2 hrs)

1. Take 5 tests that currently pass in sequence; run them singly (`pytest path::test_name -q`) and in reverse order (`pytest --ff`? no — run explicitly reversed or `-p no:randomly` if installed; simplest: run the last test first). Record pass/fail.
2. Introduce unique data (UUID suffix in a name/email) and a teardown that deletes it; re-run singly and in sequence.
3. Add a fresh browser context per test (Playwright default per test context if you create one; check your fixture design) and remove any shared login state that leaks between tests; if you use `storage_state`, document when it's acceptable (read-only smoke) vs not (write flows).
4. Run with parallelism if available (`pytest -n 4` with pytest-xdist) and fix collisions (DB unique keys, ports, file paths).
5. Write the isolation checklist: preconditions, unique data, cleanup, no order dependence, no shared mutable state, single-run pass.

**Correct result:** all 5 tests pass singly and in both orders, parallel runs are stable (or collisions are documented with fixes), and a checklist exists.

**Safety:** use a test/sandbox database and accounts; never delete production data; clean up only records your suite created; no real PII.

### 🤖 AI Prompt

```
You are a test architecture coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain test isolation/independence in ~250 words with concrete Python/pytest + Playwright practices (fresh context, unique data, teardown, no ordering, parallel safety) and a table: Risk (shared data/session/DB/file/port) | Symptom | Fix. Then give me an exercise: take 5 sequential-passing tests, run them singly and in reverse, add unique data + teardown, and re-run; ask me to fill a before/after table and an isolation checklist. Include the "does it pass alone?" test and the Java/C# static-state analogy.
Output format: checklist, table template, and before/after table. Ask me clarifying questions first if anything is ambiguous (database access, whether I use parallelism, or app login flow).
```

### ✅ Self-check

1. What is the practical isolation test? *(Does the test pass alone and in any order/parallel with clean state?)*
2. Why does parallelism expose hidden coupling? *(Shared resources collide; serial runs can mask ordering/lock assumptions.)*
3. Is `storage_state` always bad? *(No — it can be fine for read-only/smoke setups; it's risky for write/state-changing flows and shared accounts.)*

### 📝 Notes to write

- Before/after single vs reverse vs parallel:
- Shared-state risks and fixes:
- Isolation checklist (5+ items):

---

## Day 146 — Test Data Reset Strategies

### 📖 Learn

Reset strategies restore a known baseline between tests/suites: **per-test setup/teardown** (create unique data, delete after), **per-suite snapshot/restore** (DB dump/restore, container reset, seed script), **API-driven reset** (call a reset/seed endpoint in test harness — if it exists and is safe), **environment recreation** (Docker compose up/down, ephemeral env), and **idempotent seeding** (upsert by key so re-runs don't duplicate). Prefer the cheapest mechanism that gives a guaranteed baseline for the scope: unit-ish/API tests can reset via DB transaction rollback or seed; UI flows need at least a clean data slice and a known starting state; full E2E often needs an ephemeral environment or a dedicated test tenant. Distinguish **reset** (return to baseline) from **cleanup** (remove your artifacts) and from **isolation** (no cross-test effects); you often need all three. Never rely on "someone reset the DB"; make reset executable and idempotent, and record what it touches (tables, queues, files, third-party accounts). In Java/C#: fixture setup/teardown ≈ `IDisposable`/`try-finally`; a restore script ≈ a migration/down migration pair — both should be runnable repeatedly.

**Deliverable:** a reset plan by test level (API/UI/E2E) with mechanism, scope, cost, and idempotency check.

### 🧪 Hands-on (~1–2 hrs)

1. Choose one data store you control (SQLite/Postgres in Docker, or a demo app's seed endpoint) and define a baseline (e.g. 3 users, 1 product).
2. Write `reset.py` (or a pytest fixture) that: seeds baseline, is idempotent (upsert/delete by key), and verifies counts/keys after reset. Run it twice → counts identical.
3. Add teardown for created data in UI/API tests; run the suite twice in a row and confirm no duplicate-key or leftover-count failures.
4. Test a "dirty" scenario: insert extra rows, run reset, confirm baseline restored (query the store, not just the app).
5. Document cost/time: reset duration, what it resets, what it doesn't (e.g. third-party state, files), and where it runs (local vs CI).

**Correct result:** idempotent reset (twice = same baseline), suite green twice consecutively, and a written scope/cost note including gaps.

**Safety:** dedicated test DB/tenant; never production; no real PII; if using a reset endpoint, confirm it's not exposed/usable by accident in shared environments; respect rate limits.

### 🤖 AI Prompt

```
You are a test data infrastructure engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: compare test data reset strategies in ~250 words (per-test create/teardown, snapshot/restore, API reset, ephemeral env/Docker, idempotent seeding) with a table: Mechanism | Scope | Cost | Risk | When to use. Then give me an exercise: define a baseline dataset, write an idempotent reset (seed/upsert + verification), run it twice, dirty it, reset, and verify restoration; fill a before/after table and a scope/cost note including what is not reset. Include Java/C# fixture/teardown and migration analogy. Ask me clarifying questions first if anything is ambiguous (DB type, whether I control a seed endpoint, or CI constraints).
```

### ✅ Self-check

1. Reset vs cleanup vs isolation? *(Baseline restoration / removing artifacts / no cross-test effects — often all needed.)*
2. Why must reset be idempotent? *(Reruns, CI retries, and parallel jobs call it repeatedly; duplicates or partial resets cause flakes.)*
3. What is a common gap? *(Third-party/external state, files, caches, and non-DB services that a DB reset misses.)*

### 📝 Notes to write

- My reset mechanism + scope + cost:
- Idempotency proof (twice = same):
- Gaps not covered by reset:

---

## Day 147 — Review (Days 141–146)

### 📖 Learn

Consolidation day. Re-read your triage table, flakiness data, retry policy, wait decisions, isolation evidence, and reset plan. The goal is not new content but a **decision framework**: given a failing test, what do you check first (locator → timing → data/state → environment → expectation), what do you retry (bounded, logged), what do you fix (root cause), and what do you quarantine (if unresolved and costly)? Common review mistakes: treating retries as reliability, using `networkidle` everywhere, mixing "test bug" and "app bug" without evidence, and building resets that only work locally. Also note version/tool drift: plugin options and Playwright APIs change; record the versions you used so your notes remain reproducible. Java/C# mapping: this is like a code-review pass over your test suite — behavior, error paths, maintainability, and clear contracts; and like a post-incident review that separates symptoms from root causes.

**Deliverable:** a one-page "failure playbook" (decision order + retry/quarantine rules + reset plan summary) and a list of 3 fixes you'll apply in Days 148+.

### 🧪 Hands-on (~1–1.5 hrs)

1. Write the failure playbook: triage order, first checks, retry policy (cap/delay/logging), quarantine criteria, reset scope.
2. Audit your notes from 141–146: mark any claim you did not verify, any command/version you're unsure of, and any "fix" that is really a retry.
3. Apply 3 concrete fixes (e.g. replace 3 brittle locators, remove 2 sleeps/networkidle, add unique data/teardown) and re-run the affected suite 3×; record before/after.
4. Self-quiz: 10 questions across 141–146 (answer in your notes, not just here).
5. Write a short "what I'd do differently" list and tag it for Day 148 (self-healing) prerequisites.

**Correct result:** playbook exists, 3 verified fixes with re-run evidence, an honest audit list, and 10 quiz answers.

**Safety:** no secrets/PII in playbooks or notes; redact traces/logs before sharing; don't copy production data into examples.

### 🤖 AI Prompt

```
You are a QA test-architecture reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review my notes from Days 141–146 (failure triage, flaky detection, retry strategy, waits, isolation, data reset) and produce: (1) a one-page failure playbook with a triage decision order and retry/quarantine/reset rules, (2) a list of weaknesses or unverified claims with severity and fixes, (3) 10 self-quiz questions with short answers, and (4) 3 concrete fixes I should apply next. Ask me clarifying questions first if anything is ambiguous (my suite size, app, or whether I have CI).
Output format: playbook, weakness list, quiz with answers, and 3 fixes. Keep it practical, not generic.
```

### ✅ Self-check

1. What are the 3 most common "fixes" that are actually masks? *(Retry, sleep, broad locator with no wait/assertion.)*
2. Why record tool versions? *(Reproducibility; plugin/API behavior changes across versions.)*
3. What should a playbook contain that a blog post doesn't? *(Your triage order, retry/quarantine thresholds, reset scope, and evidence/links to your own results.)*

### 📝 Notes to write

- Playbook (triage order, rules):
- 3 fixes + re-run evidence:
- Unverified claims / version notes:
---

## Day 148 — What Self-Healing Is and Tool Overviews (Healenium, Testim, Mabl, Functionize)

### 📖 Learn

Self-healing = when a selector/locator breaks, the tool (or your framework) tries another plausible way to find the same UI element, then records that suggestion so future runs use it. It is **not** magic and not "the AI understands the app": most systems score candidates by proximity, stable attributes, text/role/label, DOM structure, and sometimes visual similarity; LLM-based tools add semantic understanding. Risks: healing the *wrong* element (false positive), healing a symptom instead of fixing the app/test, drift where the "healed" locator is brittle, and hiding real defects (the element changed meaning). Tool landscape: **Healenium** (open-source, Java/Selenium-based, Dockerized stack with a database storing locator suggestions and a healing service; good for Selenium projects, needs setup/ops); **Testim** (commercial, AI self-healing in a low-code/nocode platform plus authoring; pricing/licensing, less control over internals); **Mabl** (commercial, low-code with ML-based recovery and validation; cloud-centric); **Functionize** (commercial, AI/agentic testing platform). Practical rule: open-source/self-hosted = control and cost, more maintenance; commercial = faster start/support, less flexibility and vendor lock-in. Evaluate with a pilot on your own app: measure repair success, false heals, maintenance of suggestions, and whether it replaces your fallback work or just shifts it. In Java/C# terms: this is a plugin/middleware with a learned index — like an abstraction layer that tries alternative implementations and caches the winner; you still own the contract (the assertion that the element is correct).

**Deliverable:** a comparison table of 4 tools (cost/model, healing mechanism, integration, lock-in, best fit) and a pilot plan for one of them.

### 🧪 Hands-on (~1.5–2 hrs)

1. For each of Healenium (open-source, self-host with Docker if docs allow) and one commercial trial (if access), read the official docs and write: what it heals (locators only? flows?), how suggestions are stored/used, and what you must run (DB, server, agents).
2. Build a tiny pilot: 5–10 tests against a demo app; introduce 3 controlled locator breaks (rename a class, move an element, change label slightly) and observe whether/how each is healed.
3. Record: repaired? time to repair? wrong element? did it need a re-record/update? and whether your original locator was better long-term.
4. Write a recommendation: use tool / custom fallback / neither, with a reason and a guardrail (e.g. human review for new healed locators, cap on auto-heals per run).
5. Note licensing/security constraints before touching a corporate trial (no production data/secrets).

**Correct result:** a 4-row comparison table, a pilot result for at least one tool, and an explicit decision with risks and guardrails.

**Safety:** trials/data per vendor terms; no production credentials or PII; self-host only in an isolated environment; check that healing doesn't write to shared systems; redact screenshots containing PII.

### 🤖 AI Prompt

```
You are a QA automation strategy advisor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain what self-healing is and is not in ~250 words, then compare Healenium (open-source, Java/Selenium-based, Dockerized), Testim, Mabl, and Functionize in a table: Model (open/commercial) | What heals | How it's integrated | Best fit | Lock-in/risk. Then give me a pilot plan: 5–10 tests, 3 controlled locator breaks, and what to measure (repair success, false heals, maintenance, time). Tell me what I must verify in current docs before choosing (Python/Playwright support, pricing, data handling). Do not invent pricing or feature claims.
Output format: definition, table, pilot plan, decision criteria. Ask me clarifying questions first if anything is ambiguous (my stack, cloud vs self-host, or budget/licensing constraints).
```

### ✅ Self-check

1. What is self-healing really doing? *(Finding an alternative locator/element for the same intended UI object, then often caching it — with false-positive risk.)*
2. Why can healing hide defects? *(It may select the wrong element or compensate for app/UX changes without asserting the right behaviour.)*
3. Open-source vs commercial in one line? *(Control/cost vs speed/support/lock-in — decide with a measured pilot.)*

### 📝 Notes to write

- My 4-tool comparison:
- Pilot results (repaired/wrong/failed):
- Decision + guardrails:

---

## Day 149 — Building Fallback Locators in Python

### 📖 Learn

A fallback chain tries several robust strategies in order and uses the first that resolves uniquely: (1) `get_by_role`/`get_by_label`/`get_by_placeholder`/`get_by_text` (user-facing, accessible), (2) `get_by_test_id` (app-maintained stable hook), (3) a stable CSS/XPath with scoping, (4) last resort structural/positional (avoid). "Unique" matters: Playwright strict mode fails on multiple matches, so scope or assert count. Build it as a small abstraction, not copy-pasted try/except in every test: a `LocatorResolver`/`find_with_fallback(page, spec)` that attempts candidates, collects errors, and returns the first successful locator or raises a clear error listing all attempts. Keep candidate definitions in one place (page object/registry) so changes are reviewable. Prioritize by stability and intent: test IDs and roles over CSS classes; text over structure; scope to a container to reduce ambiguity. Log the chosen strategy (and why) for debugging. In Java/C#: this is a fallback chain / strategy pattern with a common interface — `find()` returns the best match, and the caller doesn't care which candidate won. Guard against infinite/fragile chains: cap candidates, cap retries, and fail loudly if all fail.

**Deliverable:** a reusable `resolve_locator()` helper + a registry of 5+ elements with ordered fallbacks and a log of which strategy was used.

### 🧪 Hands-on (~1.5–2 hrs)

1. Create `locators.py` with a dataclass/dict per element: `{"name": "login_button", "candidates": ["get_by_role(button, name='Log in')", "get_by_test_id('login-btn')", "css=#login > button"]}`.
2. Implement `resolve(page, spec)` that tries candidates in order, catches Playwright timeouts per candidate, requires a single match (`locator.count() == 1` or use strict actions), and returns the locator; on total failure, raise an error with all candidate errors.
3. Use it in 3 tests on a demo app; temporarily rename one class/attribute and confirm the next candidate wins and your log shows it.
4. Add a `--verbose`/logging line: element, chosen strategy, attempt count, and page URL.
5. Refactor: move candidates into a page-object/registry so tests don't hold raw selectors.

**Correct result:** 3 passing tests, a fallback that activates on a controlled break, and an error message listing failed candidates.

**Safety:** demo/local app; don't scrape or automate sites in violation of terms; no PII; keep positional fallbacks out of production suites or clearly marked experimental.

### 🤖 AI Prompt

```
You are a Playwright/Python code reviewer and coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain building fallback locators in ~250 words: candidate order (roles/labels/test IDs/scoped CSS/structural), strict-mode uniqueness, a reusable resolver with per-candidate errors and a log of the chosen strategy, and anti-patterns (positional fallbacks, long chains, no cap). Then give me an exercise: a locator registry for 5 elements + a resolve() function + 3 tests where one candidate is broken on purpose; ask me to implement it and report which strategy won. Include a Java/C# strategy-pattern analogy and a sample error message format.
Output format: design, a code skeleton (not necessarily full implementation), the registry example, and acceptance criteria. Ask me clarifying questions first if anything is ambiguous (framework version, page object style, or whether I use Playwright Python or another binding).
```

### ✅ Self-check

1. Why require a single match? *(Strict mode/ambiguity: multiple matches mean the locator is not reliable or the UI changed; scope or assert count.)*
2. What should happen when all candidates fail? *(Fail with a clear, logged error listing attempts and context — not a generic timeout.)*
3. Which candidate is usually best first? *(User-facing/accessible role-label or an app-provided stable test ID.)*

### 📝 Notes to write

- My resolver + registry:
- Fallback activation evidence (break → next strategy):
- Anti-patterns I avoided:

---

## Day 150 — AI-Based Element Matching with an LLM

### 📖 Learn

LLM-based matching: give the model structured context about the target (intent/label/text, role, accessible name, nearby labels, href/alt, container semantics, sometimes a screenshot or DOM snippet) and ask it to choose/produce a locator or rank candidates. Better than free-form "find the element": provide a *candidate list* and ask for a constrained choice (JSON: index + confidence + reason), or ask for a locator strategy with validation. Always validate before use: re-resolve, check uniqueness, check the element is visible/interactable, and prefer deterministic fallbacks if the LLM is unsure. Practical constraints: latency/cost per run (cache by a hash of page signature + element context), determinism (temperature 0 isn't a guarantee), PII/secrets in DOM/prompts (redact), policy (don't send customer data), and the risk of the model "hallucinating" a plausible selector. Use it where semantic cues are strong (localized text, icon-only buttons, dynamic markup) and where stable attributes don't exist; don't use it for simple, stable IDs. Design for failure: if the LLM returns nothing/conflict, fall back to your deterministic chain and flag a "needs human fix" report. In Java/C#: this is a strategy/provider behind an interface — your code calls `match(context) -> locator|none`; the model is one implementation, and you still have tests and fallbacks.

**Deliverable:** a prompt + candidate-ranking script that, on 5–10 element contexts, picks a locator and passes validation, with a log of confidence/fallback.

### 🧪 Hands-on (~1.5–2 hrs)

1. Collect 5–10 element contexts as structured JSON (name/intent, accessible name/text, role, tag, nearby label, href/class if stable, page URL). Avoid secrets/PII; use demo data.
2. Write a small script (LLM API or a local model) that sends the context + candidate list and asks for JSON: chosen index, confidence 0–1, reason (max 1 sentence), and alternative.
3. Validate: map choice to a locator, check `count()==1`, check visible, then use it in a Playwright action. Log chosen/confidence/fallback.
4. Test 2 adversarial cases: ambiguous same-text elements, and an element that changed meaning (e.g. "Delete" now "Archive") — the model should not blindly pick; your validation/app-level expectation should catch it.
5. Measure: accuracy on your 5–10, latency, and how often you fell back.

**Correct result:** a working matcher with validation and logging, accuracy noted (even if imperfect), and explicit fallback behavior.

**Safety:** redact PII/secrets; check your org's policy for sending DOM/page content to a third-party model; use demo data; don't let the model make destructive choices (click Delete) without human confirmation; rate-limit/cost-cap calls.

### 🤖 AI Prompt

```
You are a QA automation engineer specializing in LLM-assisted element matching. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain LLM-based element matching in ~250 words: what context to provide, why candidate lists + constrained JSON output beat free-form locators, validation before use (uniqueness, visibility, intent), caching/cost/latency, determinism caveats, PII/secrets redaction, and fallback to deterministic locators. Then give me an exercise: 5–10 element contexts in JSON, a prompt that asks for {index, confidence, reason, alternative}, and a validation step; ask me to implement and test it including one ambiguous and one changed-meaning case. Include a Java/C# interface analogy (match(context) -> locator|none) and safety rules. Do not invent API names/limits — tell me how to verify them.
Output format: concept, prompt template, JSON schema, and a log format. Ask me clarifying questions first if anything is ambiguous (which model/provider, whether I can send DOM content, or my cost/latency constraints).
```

### ✅ Self-check

1. Why constrain the LLM to a candidate list? *(Reduces hallucinated selectors, makes review/validation possible, and enables deterministic fallback.)*
2. What must happen before acting on an LLM suggestion? *(Validate uniqueness/visibility/interactability and intent; otherwise risk wrong-element actions.)*
3. One security/practical constraint? *(Redact PII/secrets and respect policy before sending page/DOM content to a model; cap cost/latency.)*

### 📝 Notes to write

- My prompt + JSON schema:
- Accuracy/latency/fallback stats (5–10 cases):
- Adversarial case results + policy:

---

## Day 151 — Implementing a Simple Healer (try/except + Fallback + Optional LLM)

### 📖 Learn

Build a minimal healer rather than adopting a platform first: an action wrapper tries the primary locator; on a clear "not found/not actionable" error, it runs the deterministic fallback chain (149); optionally asks an LLM (150) only if configured and enabled; validates the result; and logs a structured event (test, step, element, attempts, chosen strategy, latency, LLM confidence, final outcome). Important: catch narrowly (Playwright timeout/strict mode/element not actionable), not bare `except`; don't retry the same broken locator in a loop; don't heal on assertion failures about *content* (that may be a real defect); and don't auto-heal destructive or security-critical actions without confirmation. Return a clear final error when everything fails, including all attempts, so debugging is fast. Record healed events to a file/DB; a high heal rate is a signal to fix locators/app, not to celebrate. Keep the healer opt-in per suite/step so you can measure with it off (A/B). In Java/C#: this is a wrapper/decorator around an action with a chain of strategies and a fallback; exceptions and logging are part of the contract, and the caller gets either a result or a descriptive failure.

**Deliverable:** a working `heal_action()` wrapper with deterministic fallback, optional LLM, structured logging, and a demo where a broken locator is repaired and logged.

### 🧪 Hands-on (~1.5–2 hrs)

1. Create `healer.py`: `heal_action(page, spec, action_fn, use_llm=False)` — resolve primary, on failure try fallbacks, optional LLM match (reuse 150 if built), validate uniqueness/visibility, execute action, log outcome; raise `HealError` with attempts on total failure.
2. Write 2 tests: one stable (no heal), one with a temporarily broken primary locator that recovers via fallback; assert the log shows the chosen strategy.
3. Add an "LLM off" mode and compare: healed count, runtime, and whether results differ.
4. Add a guard: skip healing for a list of destructive steps (e.g. delete/submit payment) or require `confirm=True`.
5. Run the suite 5× with healing on/off and record healed events, false heals (did the action do the right thing?), and total time.

**Correct result:** 2 passing tests, a log entry for the heal, and a measured on/off comparison with no unexplained silent passes.

**Safety:** demo app; no production/destructive actions; don't send PII to LLMs; cap LLM calls; ensure the healer can't turn a failing assertion into a pass — it only changes *how* the element is found, never *what* is asserted.

### 🤖 AI Prompt

```
You are a senior Playwright/Python engineer reviewing my healer design. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a minimal healer in ~250 words: action wrapper with try/except (narrow exceptions), deterministic fallback chain, optional LLM matching, validation (unique/visible/interactable), structured logging, and a clear final error; include what NOT to heal (assertion/content failures, destructive/security actions) and how to avoid masking defects. Then give me an exercise: heal_action() + 2 tests (stable and deliberately broken primary) + on/off comparison over 5 runs, with a log format and acceptance criteria. Include a Java/C# decorator/strategy analogy and a sample log line.
Output format: design, code skeleton, log format, and pitfalls. Ask me clarifying questions first if anything is ambiguous (LLM provider availability, whether I need mobile too, or my logging destination).
```

### ✅ Self-check

1. Why catch narrow exceptions? *(Bare except can mask programming errors, assertion failures, and environment problems you must see.)*
2. How does the healer avoid turning a real failure into a pass? *(It only changes element location; assertions remain unchanged and results are logged/flagged.)*
3. Why measure healing on vs off? *(To detect false heals and cost/latency, and to know whether healing is worth maintaining.)*

### 📝 Notes to write

- My healer + log format:
- Broken-locator recovery evidence:
- On/off comparison (heals, time, false heals):

---

## Day 152 — Healenium Overview (Java-Based, When to Use vs Custom)

### 📖 Learn

Healenium is an open-source self-healing layer for Selenium-based tests (Java/Selenium ecosystem; it has a Docker Compose stack typically including a database (PostgreSQL/MySQL), a healing/backend service, and agent/plugin integration that resolves locators using stored suggestions and heuristics). Conceptually: your test supplies a locator/selector; Healenium keeps a store of locator "suggestions" and can try alternatives when the primary fails, then persist good ones for reuse. Python/Playwright fit is indirect: if your suite is Selenium (or you call its API/agent), you can use it; for Playwright-native suites you may need an adapter or choose a custom/LLM approach — verify current support and integration points in official docs rather than assuming a drop-in Python plugin. When to use: many Selenium tests, stable-ish apps, you can run/operate the stack (DB, service, Docker), and you want a shared/healing index without building everything. When custom/LLM is better: Playwright-first suites, tight latency/cost constraints, unique app semantics, or when you need full control over logging/validation and guardrails. Healenium is not a substitute for good locators or for asserting correct behaviour; healing can still pick wrong elements, so keep validation, review, and metrics. Costs: ops (upgrades, DB), suggestion quality, and the risk of masking issues. In Java/C#: it's a service/client with its own data model — like adding a middleware with a repository of strategies; you own the tests and assertions.

**Deliverable:** a decision memo: Healenium vs custom healer vs neither, with conditions, costs, and a pilot plan.

### 🧪 Hands-on (~1.5–2 hrs)

1. Read current Healenium docs (installation, architecture, storage, Python/Selenium integration) and record versions/components; don't assume commands from memory.
2. If feasible, spin up the stack locally (Docker per docs) and run a small Selenium suite with one broken locator; observe healing and where suggestions are stored.
3. Document the integration path for your stack (Selenium vs Playwright) and what would be needed (adapter/API/client) — mark unknowns as "verify".
4. Compare with your 151 custom healer: setup time, ops burden, healing logic, logging, cost, and control.
5. Write the decision memo with a pilot plan: what you'd test, success criteria (repair rate, false heal rate, maintenance), and rollback/exit.

**Correct result:** a decision memo + documented architecture/integration notes + a pilot plan with explicit "verify" items; no invented pricing/commands.

**Safety:** local/isolated Docker; no production data/secrets; check vendor/open-source license and your org's policy; don't expose services publicly; clean up containers/volumes afterward.

### 🤖 AI Prompt

```
You are a test automation architecture advisor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain Healenium in ~250 words: what it is, architecture/components (Java/Selenium-based, DB-backed suggestions, Dockerized services), how healing works, and integration limits for Python/Playwright (verify current support — don't invent a plugin). Then give me a decision memo template: Healenium vs custom healer vs neither, with criteria (setup/ops, control, cost, latency, healing logic, logging, lock-in) and a pilot plan with success metrics and exit/rollback. Include a Java/C# service/client analogy and a "verify in docs" list.
Output format: concept, comparison table, memo template, pilot plan. Ask me clarifying questions first if anything is ambiguous (Selenium vs Playwright, Docker/K8s comfort, or cloud constraints).
```

### ✅ Self-check

1. Why can Healenium be a poor fit for Playwright-first suites? *(Integration/adapter and architectural fit may require work; verify current support rather than assuming drop-in.)*
2. What operational burden comes with a self-hosted tool? *(Running/upgrading services and DB, backups, security, monitoring, and disk/resources.)*
3. Why keep assertions outside the healer? *(Healing affects location, not correctness; assertions must still define expected behaviour.)*

### 📝 Notes to write

- Healenium architecture + integration notes (verified/unknown):
- Custom vs Healenium comparison:
- Decision + pilot success criteria:

---

## Day 153 — Visual Regression Testing (Percy/Applitools/BackstopJS) on 3 Pages

### 📖 Learn

Visual regression compares rendered screenshots (or visual-AI analysis) across runs/environments to catch unintended UI changes: layout, spacing, text, colors, broken images, responsive issues. It complements functional tests — a test can pass while the page looks wrong. Approaches: pixel-diff (strict, sensitive to fonts/antialiasing/dynamic content) and visual AI (tolerant/semantic, fewer false positives, more cost/opinion). Tools: **BackstopJS** (Node.js; config-driven scenarios/captures with viewports, delays, mismatch threshold, engines incl. Playwright in recent versions; `backstop test` produces a report and `backstop approve` accepts new baselines — verify flags/keys for your version), **Percy** (visual testing/platform; JS SDKs are first-class for Playwright/Cypress; for Python check current support/alternatives), **Applitools** (visual AI SDKs, including Python; cloud/normal plans, batching, and its own diff/ignore rules). Practical setup: pick 3 representative pages (home/login/key flow) and 2–3 viewports (mobile/desktop/tablet), use deterministic data and stable animations (disable animations, freeze time if possible), wait for network/hydration, ignore known-dynamic regions (carousels, ads, clocks), store baselines in git/CI artifacts carefully (secrets), and review diffs as a human would — a diff is a prompt, not a verdict. Thresholds trade false positives vs missed changes; start tight and relax only with justification. Flakiness in visuals is often environment (fonts, GPU, zoom, OS, locale, cookies), not logic. In Java/C#: screenshot diff ≈ a golden-file/approval test (like snapshot testing) with an explicit approval workflow; the "baseline" is a committed artifact you review in a PR.

**Deliverable:** a visual baseline set for 3 pages × 2–3 viewports, a diff-review process, and a written threshold/ignore policy.

### 🧪 Hands-on (~2 hrs)

1. Choose 3 pages on a demo app and a stable dataset (no login-to-personal-data if possible; use test accounts only).
2. Set up BackstopJS (`npx backstop init`, then config with scenarios/captures: `path`, `delay`, `misMatchThreshold`, `engine`, `viewports`) or a Percy/Applitools Python setup if you have access; verify current commands/config keys in docs.
3. Take baselines (`backstop approve` / tool's baseline command), then run `backstop test` (or equivalent) and inspect the HTML report for diffs.
4. Introduce 3 controlled changes: a spacing change, a text label change, and a dynamic element (clock/ad) — classify each as intended/ignored/real.
5. Write the policy: which regions/matches are ignored and why, thresholds, who approves new baselines, and how to prevent baseline churn (pin browsers/fonts, disable animations, use stable viewports).

**Correct result:** baselines exist, a diff report shows the 3 changes correctly classified, and the policy is documented; no un-reviewed baseline overwrites.

**Safety:** demo/test data only; no PII in screenshots; don't publish private pages; respect site terms; manage baseline storage/access; redact before sharing reports.

### 🤖 AI Prompt

```
You are a visual QA coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain visual regression testing in ~250 words: pixel diff vs visual AI, baseline/approval workflow, flaky causes (fonts, OS, zoom, animations, dynamic content), threshold/ignore policy, and how to review diffs like a human. Then compare BackstopJS (Node, config-driven, test/approve), Percy, and Applitools in a table: Model | Language/SDK fit | Diff style | Best for | Caveats — and tell me what to verify in current docs (Python/Playwright support, commands, thresholds). Then give me an exercise: 3 pages × 2–3 viewports, baselines, 3 controlled changes (spacing/text/dynamic), and a diff classification table plus a policy. Do not invent CLI flags or pricing.
Output format: concept, comparison, exercise with acceptance criteria. Ask me clarifying questions first if anything is ambiguous (which tool I can access, app type, or CI constraints).
```

### ✅ Self-check

1. Why can a functional test pass while a visual test fails? *(Functional assertions check behaviour/state; visuals check rendered appearance, which can break independently.)*
2. What causes "false" visual failures? *(Environment/fonts/zoom/animations/dynamic content, not real regressions.)*
3. What is the approval rule? *(Review diffs; update baselines intentionally via PR/approval with a reason, never bulk-accept.)*

### 📝 Notes to write

- 3 pages × viewports baseline map:
- 3 controlled changes + classification:
- Threshold/ignore/approval policy:

---

## Day 154 — Review (Days 148–153)

### 📖 Learn

Consolidation for the self-healing/visual half. Re-read: what healing is and isn't, tool comparisons, your fallback resolver, LLM matching constraints, your healer implementation, Healenium's fit, and your visual baselines/policy. Key synthesis: healing is a *resilience layer* with costs and risks; it should sit under stable locators, clear assertions, and observability. Review questions to answer: where did healing choose the wrong element? Where did the LLM disagree with your intent? Where did visual diffs reveal a real bug vs environment noise? What would you keep if you had to cut features? Also check accuracy: tool capabilities/commands change; mark anything you didn't verify. Java/C#: this is like a design review of a plugin/decorator plus snapshot/approval tests — simplicity, explicit contracts, and avoiding over-engineering. Deliverable: a "smart tests" design note: locator strategy order, when to heal, when to quarantine, when to skip visual tests, and the metrics you'll report.

**Deliverable:** a design note (locator/healing/visual policy) + 3 evidence-backed fixes for Days 155–161.

### 🧪 Hands-on (~1–1.5 hrs)

1. Write the design note: locator order, when healing is allowed/forbidden, LLM enablement rules, visual scope/thresholds/approvals, and what is *not* automated.
2. Audit evidence: healer logs (heals/false heals), visual reports (real vs noise), flaky data so far. Fix 3 things (e.g. remove a brittle locator, add a wait/reset, tighten a visual ignore).
3. Re-run affected tests 3× and record before/after.
4. Self-quiz: 10 questions on 148–153 with answers.
5. List risks/unknowns (tool version, LLM cost, visual environment) and what you'd verify before production.

**Correct result:** design note, 3 fixes with re-run evidence, quiz answers, and a risk/verify list.

**Safety:** no secrets/PII in notes or screenshots; redact logs; don't share private app content externally; keep baselines access-controlled.

### 🤖 AI Prompt

```
You are a QA test-architecture reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review my work on Days 148–153 (self-healing concept/tool comparison, fallback locators, LLM matching, healer implementation, Healenium fit, visual regression) and produce: (1) a one-page design note with locator/healing/visual policy and explicit non-goals, (2) a list of weaknesses or unverified claims with severity and fixes, (3) 10 self-quiz questions with short answers, and (4) 3 evidence-backed fixes to apply next. Ask me clarifying questions first if anything is ambiguous (suite size, tools I can access, or CI constraints).
Output format: design note, weakness list, quiz with answers, 3 fixes. Keep it practical and version-aware.
```

### ✅ Self-check

1. What should a healing layer never change? *(What is asserted / expected behaviour — only how an element is located.)*
2. Why is a visual diff not automatically a bug? *(It can be environment/dynamic/intended change; a human must classify.)*
3. What makes a self-healing approach maintainable? *(Clear fallback order, logging, metrics, guardrails, and periodic locator/tool review.)*

### 📝 Notes to write

- Design note (policy + non-goals):
- 3 fixes + evidence:
- Risks/unknowns to verify:

---

## Day 155 — Flaky Test Reporting

### 📖 Learn

Flaky reporting makes the problem **visible and actionable**: who/what/when/how often, with evidence and a route to fix. Minimum data: test id/suite, run id/commit/env/browser/OS, timestamp, attempt number, status (passed/failed/rerun), duration, error/stack/trace/screenshot links, and the *cause category* if known. Distinguish metrics: flake rate (tests with ≥1 failure-on-rerun / total, or executions that are "passed after failure" / total executions), always-failing (known bug/needs fix), rerun ratio, quarantine count, and time-to-fix. Avoid vanity metrics: "green suite" hides flakes. Reporting should be per-test trends (over commits/branches) and per-suite, with thresholds/alerting (e.g. new flake > X% or > N reruns) and ownership. Include context: parallelism, retries enabled, environment, data reset used, and tool/plugin versions (because retries/reporting differ). Formats: JUnit XML/Allure/CI summaries, a CSV/SQLite table, or a dashboard; keep it reproducible by storing raw run outputs. Java/C#: JUnit XML/test reports and CI annotations are analogous; the key is structured, machine-readable results rather than log grepping. Also report false positives of the metric (e.g. tests skipped or not run, retries masking failures) and clarify denominators.

**Deliverable:** a flaky report for one week/one branch: table of top flaky tests with rates, evidence links, owners/tickets, and a one-line summary.

### 🧪 Hands-on (~1–1.5 hrs)

1. Collect results from at least 5–10 runs (local or CI) in a consistent format (JUnit XML/CSV). If reruns are enabled, capture attempt/rerun info (format depends on plugin/version — inspect the XML/report).
2. Compute: per-test total runs, passes, failures, reruns, flake rate, and a "stable / flaky / always failing" classification.
3. Produce a report (Markdown/CSV is fine): top 10 flaky tests, each with rate, last failure evidence (log/trace link), suspected cause, owner, ticket, and proposed action (fix/quarantine/ignore with expiry).
4. Add a simple trend (per 10 runs) and note denominators and what is excluded (skips, not-run).
5. Share it with a "reader test": someone else should know what to do next in 2 minutes.

**Correct result:** a reproducible report from raw results, top-N flaky table with evidence and actions, and correct metric definitions/denominators.

**Safety:** redact PII/secrets from logs/traces; don't paste private URLs/tokens; store artifacts per org policy; anonymize if sharing.

### 🤖 AI Prompt

```
You are a QA metrics/reporting coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain flaky test reporting in ~250 words: required fields (test, run, commit/env/browser, attempts/status, duration, evidence), metric definitions (flake rate, rerun ratio, always-failing, quarantine) with correct denominators, trends/alerting, and how to avoid vanity metrics. Then give me an exercise: from 5–10 run result files (JUnit XML/CSV), build a top-10 flaky table with rate, evidence, suspected cause, owner/ticket, and action, plus a one-paragraph summary and a trend. Include a JUnit XML/CSV field list and a formula sheet. Tell me what to verify about rerun/attempt fields for my plugin/version.
Output format: metric definitions, template, and a filled example structure. Ask me clarifying questions first if anything is ambiguous (where results live, CI access, or report audience).
```

### ✅ Self-check

1. Why is "green suite" a poor flaky metric? *(Retries/ordering/skips can hide intermittent failures; you need per-test attempt data.)*
2. What must be in the denominator? *(Executed tests/runs under defined conditions; exclude/skips explicitly.)*
3. What makes a flaky report actionable? *(Evidence, cause/owner/ticket, and a decided action with expiry.)*

### 📝 Notes to write

- My metric definitions + denominators:
- Top flaky table (rate/evidence/action):
- Trend + alert threshold:

---

## Day 156 — Root Cause Analysis Techniques

### 📖 Learn

Root cause analysis (RCA) for flaky tests: separate **symptom** (intermittent failure) from **cause** and **contributing factors**. Techniques: **5 Whys** (ask why repeatedly to a controllable cause, not "human error"); **fishbone/Ishikawa** (people/process/environment/measurement/machine/requirements); **fault tree** (combine conditions, e.g. slow response AND no wait AND parallel DB); **timeline/correlation** (map failure to deploy, data change, dependency latency, parallelism, timezone/locale); **bisect** (narrow by test subset, commit, env, or feature flag); **reproduction studio** (same commit/data/env, vary one factor at a time; use traces/videos/network logs). Practical method: define the failure precisely (error, step, frequency, conditions), gather evidence (logs/trace/network/screenshot/DB state), form hypotheses, test one variable, document the conclusion and the fix, then add a regression test/guard if the defect could recur. Distinguish test bug (bad locator/assertion/reset), app bug (real defect), infra (network/resource), and test design (shared state/ordering). Don't stop at "retry works". In Java/C#: RCA is like debugging a race — reproduce, instrument, isolate variables, and fix the concurrency/data issue; and a code review that asks "what condition makes this fail?" rather than "why did you write it?".

**Deliverable:** a filled RCA template for one real flake (or a realistic simulated one), with hypotheses, evidence, conclusion, fix, and prevention.

### 🧪 Hands-on (~1.5–2 hrs)

1. Pick one flake from your data (or simulate: add a random 1–3s delay / shared row / parallel collision in a demo app).
2. Fill an RCA template: symptom (exact error/step/frequency), environment/metadata, evidence (trace/log/network/DB), timeline (when it started; recent changes), hypotheses (≥3), one-variable experiments, conclusion, root/contributing factors.
3. Apply the fix (locator, wait/reset, isolation, code fix if app bug) and re-run 10× to show improvement; if unfixable locally, quarantine with a ticket and a plan.
4. Write prevention: stable locator/test ID, explicit condition wait, isolation/reset, retry limit/annotation, or monitoring/alert.
5. Review: is the conclusion supported by evidence, or just a plausible story? Would someone else reproduce it?

**Correct result:** a complete RCA with evidence and a verified fix (or a documented quarantine/plan), plus a prevention item.

**Safety:** demo/sandbox only; don't change production; if reproducing with delays/load, respect limits and don't affect shared systems; redact logs/PII.

### 🤖 AI Prompt

```
You are a QA reliability engineer and RCA coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain root cause analysis for flaky tests in ~250 words: 5 Whys, fishbone, fault tree, correlation/timeline, bisection, and a disciplined reproduce-one-variable-at-a-time method; include a table: Technique | Best for | Output | Pitfall. Then give me an exercise: fill an RCA template for one flake (symptom, evidence, hypotheses, experiments, conclusion, fix/prevention), with 3 example hypotheses and how to test each. Include the test-bug vs app-bug vs infra vs test-design distinction and a Java/C# concurrency-debugging analogy. Do not invent tool commands.
Output format: technique table, RCA template, and example hypotheses. Ask me clarifying questions first if anything is ambiguous (the failure evidence I have, or whether it's local/CI).
```

### ✅ Self-check

1. What's the difference between symptom and root cause? *(Symptom = observed failure; root cause = underlying condition/contributing factors that make it happen.)*
2. Why change one variable at a time? *(Otherwise you can't attribute the effect and may introduce/miss the real cause.)*
3. What should happen after a fix? *(Verify by repetition, add a regression/guard, and document the conclusion/prevention.)*

### 📝 Notes to write

- My RCA (symptom → hypotheses → evidence → conclusion):
- Fix + 10× re-run evidence:
- Prevention/guard added:

---

## Day 157 — Quarantine Strategy

### 📖 Learn

Quarantine = temporarily removing a broken/flaky test from the *blocking* signal path while it's investigated, so it doesn't block delivery or erode trust — without hiding it. It's a controlled exception, not a graveyard. Define: criteria (intermittent, impact low, investigation underway, owner/ticket), duration/time-box (e.g. days/weeks, not indefinite), scope (exclude from blocking suite/nightly; still report), and exit criteria (fixed → re-run N times → back in; not fixed → delete/rewrite/replace; unknown → keep quarantined with review). Practical implementation: tags/marks (`@pytest.mark.quarantined` or a dedicated marker), selective deselection in CI (`--deselect`/`-m "not quarantined"` — syntax/version-dependent), separate report/dashboard showing quarantined count and trend, and visibility in standup. Rules: don't quarantine smoke/critical-path or security tests; don't quarantine to hide a real app bug; don't let quarantined tests accumulate silently (count and age alerts); keep retries inside quarantine only if it helps diagnosis, and log. In Java/C#: similar to excluding a test category in a test run/profile or a "known issues" list in a test plan — with expiry and owner, like a bug with SLA.

**Deliverable:** a quarantine policy (criteria, time-box, implementation, exit/cleanup) + a current quarantine list with owners/expiry.

### 🧪 Hands-on (~1–1.5 hrs)

1. Write the policy: who can quarantine, criteria, max duration, who reviews, and exit/cleanup rules (including deletion/rewrite when unfixable).
2. Implement one marker/tag and CI selection so quarantined tests don't block the main run but still appear in a report; verify the main run is green and the quarantine report shows the test (check your runner's syntax/version).
3. Add 2–3 "quarantined" entries from your data (or simulate) with owner, ticket, reason, and expiry date.
4. Run the main suite and the quarantine report; confirm counts/trend and that a critical-path test is *not* quarantined.
5. Schedule/record a review date; cleanup (unquarantine after N clean runs, or delete/replace).

**Correct result:** policy written, implementation verified (blocking run excludes; report includes), list with owners/expiry, and a cleanup plan.

**Safety:** don't use quarantine to hide security/prod-impacting defects; no secrets in tags/notes; keep quarantine reporting visible to the team; respect org policy on test exclusions.

### 🤖 AI Prompt

```
You are a QA test-operations coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain a quarantine strategy in ~250 words: criteria, time-box, owner/ticket, implementation (tags/marks, selective deselection, separate reporting), exit/cleanup (fix → N clean runs → reintroduce; unfixable → delete/rewrite), and anti-patterns (quarantining critical/security tests, silent accumulation, using it to hide real bugs). Then give me an exercise: write a policy, implement one marker + CI exclusion with a separate report, add 2–3 entries with owners/expiry, and verify the blocking run/report behavior. Include example syntax but tell me to verify runner/version specifics. Ask me clarifying questions first if anything is ambiguous (CI system, test runner, or team policy).
Output format: policy, implementation sketch, sample list, and verification steps.
```

### ✅ Self-check

1. What are the quarantine criteria and anti-criteria? *(Intermittent + low impact + owned/investigating; never critical/security or a real known app bug being hidden.)*
2. How do you prevent quarantine from becoming permanent? *(Time-box, owner/ticket, count/age alerts, scheduled review, exit criteria.)*
3. What must still be visible while quarantined? *(The failure, evidence, trend, and the fact that it's excluded from blocking.)*

### 📝 Notes to write

- Policy (criteria/time-box/exit):
- Implementation + verification result:
- Quarantine list (owner/expiry/reason):

---

## Day 158 — AI for Flaky Detection (Analyze Failure Logs with an LLM)

### 📖 Learn

Use an LLM to *triage* failure artifacts, not to decide tests pass/fail. Feed it redacted evidence: test name/step, error/type/stack (trimmed), console/network highlights, timing, environment, retry history, and a short code snippet of the test/page object. Ask for structured output: likely cause category (locator/timing/data/state/environment/parallelism/assertion), confidence, evidence citations (which lines), next diagnostic step, and a suggested fix (test vs app vs infra). Limitations: models can hallucinate causes, miss app context, and be biased by the error text; they can't see your whole system unless you provide it; latency/cost/PII/secret leakage matter. Best use: high-volume first-pass triage, clustering similar failures, summarizing many logs, and drafting RCA questions — with human verification and a rule that suggestions are hypotheses. Provide schema/constraints (enum categories, max bullets, cite evidence, "insufficient information" allowed) and evaluate on known cases (have a few labelled flakes). Deterministic pipelines: parse logs (regex/JSON), chunk, send, store results, and link back to the run. In Java/C#: like a static-analysis/rule engine with an LLM assistant — structured output and validation; the tool advises, you decide.

**Deliverable:** a log-triage prompt + script/output schema + a labelled evaluation set (5–10 logs) with accuracy/usefulness notes.

### 🧪 Hands-on (~1.5–2 hrs)

1. Collect 5–10 failure artifacts (redacted): stack/error, console/network, test code snippet, run metadata, and known cause (label) if you know it.
2. Write a prompt with output schema (category enum, confidence, evidence quotes, next step, suggested fix, "insufficient information"). Include redaction instructions and "do not guess".
3. Run triage (LLM API/local model), store results in CSV/JSON alongside labels.
4. Evaluate: match categories to your labels (or expert judgment), note false causes and missed signals; measure time saved per log.
5. Iterate once (add context/schema/constraints), then document the prompt version, model/version, and limits; keep human review.

**Correct result:** a working triage flow, a scored/evaluated set (even small), and documented prompt/model/version + known limits.

**Safety:** redact PII/secrets/tokens; check policy for sending logs to third parties; use demo/sanitized logs; cap cost/latency; never auto-merge suggested fixes; don't let the LLM override real failures.

### 🤖 AI Prompt

```
You are a QA test-triage analyst. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain using an LLM to analyze flaky-test logs in ~250 words: what to include (trimmed stack, console/network, timing, env, retry history, code), what to ask for (cause category enum, confidence, evidence quotes, next diagnostic step, test/app/infra fix, "insufficient information"), limitations (hallucination, missing context, bias), redaction/PII/secret safety, cost/latency, and human verification. Then give me an exercise: a prompt with a JSON schema, a 5–10 log evaluation set with labels, and a scoring table (category match, false causes, usefulness, time saved); ask me to run one iteration and refine. Tell me what to verify about API/model/version specifics.
Output format: concept, prompt template, schema, evaluation table. Ask me clarifying questions first if anything is ambiguous (log format, whether I can send logs externally, or my volume/cost constraints).
```

### ✅ Self-check

1. Why must LLM suggestions be treated as hypotheses? *(They can be wrong/hallucinated without full context; human verification and evidence are required.)*
2. What makes the output usable? *(Constrained schema/enum, evidence citations, and an explicit "insufficient information" option.)*
3. One critical safety rule? *(Redact PII/secrets and follow policy before sending logs to a model; never auto-apply fixes.)*

### 📝 Notes to write

- Prompt + schema version:
- Evaluation set results (match/false causes/time saved):
- Limits + human review rule:

---

## Day 159 — Building a Simple Flaky Dashboard

### 📖 Learn

A flaky dashboard turns raw results into decisions: trends, worst offenders, quarantine load, rerun cost, and time-to-fix. Keep it simple and truthful: ingest results (CSV/SQLite from CI/JUnit XML/rerun logs), define metrics (per-test flake rate over a window, executions, reruns, always-failing, quarantined, duration), and display per-test table + per-suite trend + alerts (new flake above threshold, quarantined count/age, rerun ratio spike). Design for reproducibility: immutable raw inputs, documented ETL (parsing rules, denominators, exclusions), and versioned queries. Avoid over-building: a static report regenerated nightly or per run may be enough; a full BI stack is unnecessary initially. Include drill-down (click test → runs/evidence) and filters (branch/env/browser/parallelism). Caveats: dashboards can be gamed/misread (retries, skips, not-run, different environments); label the window and definitions. In Java/C#: like a small reporting service/DB + charts; the hard part is consistent data contracts, not the chart library. Tools: Python + SQLite/CSV + matplotlib/plotly or Streamlit; CI artifacts; or a hosted dashboard — pick based on access.

**Deliverable:** a working dashboard (or scripted report) with 3–4 metrics, a per-test table, a trend, and at least one alert/threshold rule.

### 🧪 Hands-on (~2 hrs)

1. Collect ≥10 runs of results in one format (CSV/JUnit XML); normalize to a table (test, run, commit, env, attempt, status, duration, evidence link).
2. Load into SQLite (or a CSV pipeline) and write queries for: per-test flake rate over last N runs, top 10 flaky, rerun ratio, always-failing count, quarantined count.
3. Build a minimal UI/report: Streamlit or static HTML/charts (matplotlib) — or a Markdown report if no UI tooling; include filters and drill-down links.
4. Add a threshold rule (e.g. flake rate > 10% over 10 runs → alert; quarantined age > 14 days → review) and test it with synthetic data.
5. Document definitions/window/denominators and how to rerun ingestion; verify the dashboard reproduces from raw inputs.

**Correct result:** dashboard/report reproduces from raw data, metrics match a manual calculation, alert fires on synthetic bad data, and definitions are documented.

**Safety:** no secrets/PII in datasets/dashboards; restrict access if hosted; redact evidence links; don't expose private CI URLs/tokens; clean up data per policy.

### 🤖 AI Prompt

```
You are a QA data/reporting engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a simple flaky dashboard in ~250 words: data ingestion/normalization, metric definitions (flake rate, reruns, always-failing, quarantined, duration) with denominators, per-test/suite views, trend, drill-down, and thresholds/alerts; include a minimal architecture (raw → parsed → store → queries → UI) and a "don't overbuild" note. Then give me an exercise: 10+ runs in CSV/XML, a SQLite/CSV pipeline, 3–4 metrics, a per-test table and trend, and one alert rule tested with synthetic data; ask me to specify the schema and queries. Include a Python/Streamlit or static-report option and how to verify reproducibility. Ask me clarifying questions first if anything is ambiguous (where results live, hosting/access, or preferred stack).
Output format: architecture, schema, metric definitions, and query/report outline. Ask me clarifying questions first if anything is ambiguous (where results live, hosting/access, or preferred stack).
```

### ✅ Self-check

1. What makes dashboard metrics trustworthy? *(Clear definitions/denominators, raw inputs retained, exclusions documented, reproducible pipeline.)*
2. Why include quarantine and rerun metrics? *(They explain whether green/red is real and whether reliability is being hidden or cost is rising.)*
3. What's the anti-pattern? *(Building a heavy BI tool before you have consistent data/decisions; or alerts without owners/actions.)*

### 📝 Notes to write

- Data schema + metric definitions:
- Dashboard/report features (3–4 metrics + trend):
- Alert rules + reproducibility check:

---

## Day 160 — Practice: Analyze 10 Flaky Tests

### 📖 Learn

Applied synthesis: take 10 tests with observed failures (real or simulated) and produce a reliability workup: measurement, classification, RCA, fix vs quarantine, and expected improvement. Forces you to use everything: detection (repeat runs), retries as containment, waits/isolation/reset, fallback/healing only where appropriate, RCA, reporting, and decisions. Process: (1) freeze the suite/environment; (2) collect run data (≥10 runs) and evidence; (3) classify each (stable / flaky-timing / flaky-data / flaky-state / flaky-parallel / flaky-env / real bug / test bug); (4) RCA the top 5; (5) choose action per test: fix, add guard, quarantine with ticket/expiry, or delete/replace; (6) implement changes and re-run ≥10×; (7) report before/after rates, time, and residual risk. Watch for bias: don't "fix" by retrying everything; don't quarantine without a plan; don't claim success without repeats. Real-world constraint: you may not control the app, so some actions are test-side (locator/wait/reset/isolation) and some need dev tickets. Deliverable: a 10-row table + top-5 RCA summaries + before/after metrics + a short retrospective.

**Deliverable:** a 10-test reliability report with actions and measured before/after results.

### 🧪 Hands-on (~2–3 hrs, can split)

1. Create or select 10 tests (demo app or your suite) with known/induced flakes; record 10+ runs per test (or a shared suite run) and save evidence.
2. Fill the table: test | runs | fails | flake rate | category | evidence | hypothesis | action | owner/ticket | expected effect.
3. RCA the top 5 (5 Whys/evidence), then implement actions (fix locator/wait/reset/isolation; quarantine 1–2 only with expiry).
4. Re-run 10× after changes; recompute rates and time; note any new flakes or false heals.
5. Write a retrospective: what worked, what you'd change, and a prioritized next 5 actions with effort/impact.

**Correct result:** all 10 classified with evidence, actions implemented or explicitly planned, before/after metrics (not just "looks better"), and residual risks documented.

**Safety:** demo/sandbox; no production data/secrets; controlled delays/load only; don't damage shared systems; redact logs/screenshots.

### 🤖 AI Prompt

```
You are a QA reliability coach and reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a 10-flaky-test analysis exercise in ~250 words: data collection (10+ runs, evidence), classification categories, RCA approach for top 5, decision rules (fix vs guard vs quarantine-with-expiry vs delete/replace), before/after metrics, and retrospective prompts. Then give me a blank 10-row table template and 2 worked examples (one timing, one data/state) with the reasoning, not fabricated results. Include safety and anti-patterns (retry-everything, quarantine without plan, claiming success without repeats). Ask me clarifying questions first if anything is ambiguous (suite/app control, CI access, or time budget).
Output format: process, table template, and 2 worked examples.
```

### ✅ Self-check

1. What decision rule applies to a test with a real app bug? *(Fix/dev ticket; don't quarantine to hide it, and don't mark it green.)*
2. How do you prove an improvement? *(Before/after over repeated runs with the same conditions, plus evidence and no new flakes.)*
3. What should the retrospective include? *(What worked, what failed, changes, and prioritized next actions with effort/impact.)*

### 📝 Notes to write

- 10-row table (category/evidence/action):
- Top-5 RCA summaries (short):
- Before/after metrics + retrospective:

---

## Day 161 — Review (Days 155–160)

### 📖 Learn

Consolidation for the flaky-reporting/RCA half and the transition to the mini project. Review: reporting definitions and denominators, triage with LLMs (and their limits), RCA discipline, quarantine policy, and the 10-test practice. Look for patterns in your data: are flakes mostly timing, data/state, parallel, or environment? Are your actions evidence-based? Are alerts actionable with owners? Check tool/version accuracy and any unverified claims. Also decide what the mini project (162–165) must include: fallback locators, optional AI matching, integration, reporting/metrics, and evaluation with honest limits. Java/C#: this is like a test-strategy review and a retrospective with measurable outcomes — explicit contracts, evidence, and follow-through. Avoid the trap of "we have a dashboard/retries/healing" without demonstrating a decision it changed.

**Deliverable:** a consolidated flaky-management playbook (measure → classify → RCA → act → report → review) + 3 fixes/inputs for the mini project.

### 🧪 Hands-on (~1–1.5 hrs)

1. Write the playbook: metrics/definitions, triage prompts/schema, RCA steps, quarantine rules, reporting cadence, and owners.
2. Audit the 10-test report: mark unsupported conclusions, missing evidence, and any action that is really a retry; fix 3 items (e.g. add missing metadata, tighten a threshold, document a quarantine expiry).
3. Re-run a small slice 3× to confirm fixes; record before/after.
4. Self-quiz: 10 questions on 155–160 with answers.
5. Define the mini project scope and acceptance criteria for 162–165 (what "done" means, what's out of scope, how you'll evaluate).

**Correct result:** playbook, 3 verified fixes/inputs, quiz answers, and a scoped mini-project plan with acceptance criteria.

**Safety:** no secrets/PII in reports/notes; redact evidence; don't share private data; keep quarantine/expiry records accurate.

### 🤖 AI Prompt

```
You are a QA test-strategy reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review my flaky-management work from Days 155–160 (reporting definitions, LLM log triage, RCA, quarantine, and the 10-test analysis) and produce: (1) a one-page playbook from measure to review with metric definitions and owners, (2) a list of unsupported conclusions/missing evidence with fixes, (3) 10 self-quiz questions with short answers, and (4) a scoped mini-project plan (Days 162–165) with acceptance criteria and non-goals. Ask me clarifying questions first if anything is ambiguous (suite size, tools, or time).
Output format: playbook, gap list, quiz with answers, and project plan. Keep it practical and version-aware.
```

### ✅ Self-check

1. What are the 5 stages of the flaky-management loop? *(Measure → classify → RCA → act/fix or quarantine → report/review.)*
2. Why does the mini project need an evaluation plan? *(To prove value and limits honestly — otherwise "it heals" is an unverified claim.)*
3. What is a common review failure? *(Declaring success from one green run or from a dashboard without decisions/owners.)*

### 📝 Notes to write

- Playbook (loop + definitions + owners):
- 3 fixes/inputs + evidence:
- Mini-project scope + acceptance criteria:

---

## Day 162 — Self-Healing Framework Mini Project — Day 1: Fallback Locators + Design

### 📖 Learn

Day 1 of a small, defensible self-healing framework. Design before code: scope (which tests/elements, web only for now), goals (reduce maintenance from locator drift), non-goals (don't auto-fix assertions, don't silently replace QA decisions, don't auto-heal destructive actions), and success criteria (e.g. recovers a defined class of locator breaks with <1% false heals, logs every heal, runtime overhead bounded). Architecture: a locator registry/spec (intent, ordered candidates, stable selectors), a resolver with deterministic fallback (roles/labels/test IDs/scoped CSS, uniqueness check), an optional LLM matcher (behind a flag), an action wrapper that logs structured events, a report (heals by element/strategy/cause), and a guardrail config (enabled scopes, max attempts, destructive blocklist, timeout budget). Keep the core deterministic by default: LLM off unless explicitly enabled, and healing never changes assertions. Define data model/events now (test id, run id, step, element, attempts, chosen strategy, confidence, latency, outcome, ticket). In Java/C#: this is a small library/module with interfaces (resolver, matcher, logger, reporter) and a config object — you'd mock the matcher in tests; design for testability before adding AI.

**Deliverable:** a design doc (scope/non-goals, architecture, data model, config, guardrails) + a locator registry skeleton for 5–10 elements.

### 🧪 Hands-on (~1.5–2 hrs)

1. Write `docs/self-healing-design.md`: scope/non-goals, success criteria, architecture diagram (text/mermaid ok), data model, config keys, and guardrails (destructive blocklist, LLM off by default, max attempts, timeouts).
2. Create `locators.py` (or `pages/`) with 5–10 elements as specs: intent, ordered candidates (role/label/test ID/scoped CSS), and a `required`/`optional` flag.
3. Create `resolve.py`: try candidates in order, require unique match, collect errors, return the chosen locator or raise a descriptive error listing attempts (no LLM yet).
4. Add a `config.yaml`/constants: `heal_enabled`, `max_candidates`, `llm_enabled=False`, `destructive_steps=[]`.
5. Write 2 smoke tests using the resolver; run them and verify the chosen strategy is logged (to stdout/file).
6. Check the design: can you test the resolver without a browser (fake candidates/errors)? If not, adjust.

**Correct result:** design doc + registry + resolver + 2 passing tests, with a log line showing the chosen candidate and no LLM dependency.

**Safety:** demo/local app; no production data/secrets/PII; don't add destructive actions to the blocklist bypass; keep LLM disabled for Day 1; version-control the design and registry.

### 🤖 AI Prompt

```
You are a QA automation architect and code reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: help me design Day 1 of a small self-healing framework (web/Playwright, Python/pytest) in ~250 words: scope/non-goals, architecture (registry, deterministic resolver, optional LLM matcher behind a flag, action wrapper, events/report, guardrails), data model/events, config keys, and success criteria (repair rate, false heal rate, overhead, logging). Then give me: a locator registry example for 5–10 elements and a resolver skeleton that tries candidates, enforces uniqueness, and logs the chosen strategy — with acceptance criteria and testability notes (how to unit-test without a browser). Include a Java/C# interfaces/modules analogy. Do not write the full framework yet.
Output format: design outline, registry example, resolver skeleton, and acceptance criteria. Ask me clarifying questions first if anything is ambiguous (suite size, app type, or whether LLM access is allowed).
```

### ✅ Self-check

1. Why keep the LLM off by default? *(Cost/latency/determinism/risk; deterministic fallbacks are easier to validate and debug.)*
2. What must healing never change? *(Assertions/expected behaviour and destructive actions without explicit confirmation.)*
3. How do you know the design is testable? *(Core logic can be unit-tested with fake candidates/errors, independent of the browser.)*

### 📝 Notes to write

- Design doc link/summary (scope/non-goals/criteria):
- Registry + resolver skeleton location:
- Guardrails/config decisions:

---

## Day 163 — Day 2: AI Matching + Integration

### 📖 Learn

Wire the optional LLM matcher into the framework and integrate it with tests. Day 2 goals: a `matcher` interface with a deterministic implementation (candidate order) and an optional LLM implementation returning constrained JSON (index/confidence/reason), validated (uniqueness/visibility/interactability and intent sanity), with caching by a hash of the relevant context to reduce cost/latency and a fallback to deterministic when the LLM fails/returns invalid/low-confidence. Integration: action wrapper tries primary → deterministic fallbacks → (optional) LLM when enabled and the step is eligible; logs a structured event; and a "heal budget" per test/suite to prevent cascades. Configuration via env/config, with clear enable/disable and audit; don't let the LLM make destructive calls. Test the integration with controlled breaks (one per strategy: primary broken, all deterministic broken but LLM works, LLM unavailable) and verify outcomes and logs. Also handle schema/JSON parsing errors, timeouts, and provider outages (fail open to fallback, flag the event). Java/C#: this is a strategy/provider behind an interface with a decorator chain (primary → fallback → optional LLM) and a policy; dependency injection/mocking keeps tests fast.

**Deliverable:** integrated matcher + action wrapper with logging and a 3-scenario demo (deterministic, LLM-enabled, LLM-unavailable).

### 🧪 Hands-on (~2 hrs)

1. Implement `matchers.py`: `DeterministicMatcher` (uses your registry/order) and `LLMMatcher` (prompt + JSON schema parse + validation + cache key), both behind a common interface.
2. Implement `heal_action.py` with a policy: primary → deterministic candidates → optional LLM (only if `llm_enabled` and step eligible); max attempts/budget; broad error handling but narrow per-candidate handling; log events to JSONL/DB.
3. Run 3 scenarios on a demo app: (a) primary locator broken → deterministic fallback; (b) deterministic candidates broken, LLM enabled and correct; (c) LLM unavailable/invalid JSON → fallback/final clear error.
4. Verify logs include chosen strategy, confidence (if LLM), latency, and outcome; verify assertions still fail when the expected outcome is wrong.
5. Add one unit test for the LLM matcher with a fake client (no real API call) for valid/invalid JSON and low confidence.

**Correct result:** 3 scenarios behave as expected, logs are complete, and unit tests pass without network calls.

**Safety:** no PII/secrets in prompts; check policy for sending DOM/page content; cap LLM calls/cost; don't auto-click destructive actions; mock the provider in unit tests; clean up demo data.

### 🤖 AI Prompt

```
You are a senior Playwright/Python engineer reviewing my self-healing integration. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain integrating an optional LLM matcher into a small healer in ~250 words: matcher interface (deterministic vs LLM), constrained JSON output and validation, caching by context hash, fallback on failure/low confidence, heal budgets/eligibility (no destructive actions), structured logging, and fail-open behavior on provider errors. Then give me an exercise: implement the matcher/action wrapper and run 3 scenarios (deterministic fallback, LLM-enabled success, LLM unavailable/invalid) plus one unit test with a fake client; ask me to define the event schema and acceptance criteria. Include a Java/C# strategy/decorator and DI/mocking analogy. Do not invent API details — tell me what to verify.
Output format: design, event schema, scenario table, and acceptance criteria. Ask me clarifying questions first if anything is ambiguous (LLM provider access, logging storage, or suite scope).
```

### ✅ Self-check

1. What should happen when the LLM returns invalid JSON or low confidence? *(Fall back deterministically, log the event, and don't guess/act unreliably.)*
2. Why cap healing per test/suite? *(To prevent cascades/cost and surface systemic locator/app issues instead of masking them.)*
3. How do you test the LLM path without real calls? *(Fake/mock client returning scripted valid/invalid JSON; assert validation/fallback.)*

### 📝 Notes to write

- Matcher/action design + event schema:
- 3-scenario results (deterministic/LLM/unavailable):
- Unit test approach (fake client) + limits:

---

## Day 164 — Day 3: Reporting + Metrics

### 📖 Learn

Make healing observable: events → metrics → report. Define events (heal occurred, strategy, confidence, latency, test, step, element, run/commit/env), then aggregate: healed count/rate by element and strategy, false-heal signals (action verified wrong or downstream assertion failure immediately after a heal), LLM usage/cost/latency, fallback rate, and final pass rate. Distinguish "healed but correct" vs "healed then failed" — the latter may indicate a wrong element or a real defect. Store raw events (JSONL/DB) and derive reports reproducibly; include run metadata and denominators (actions attempted, heals, heals verified). Report to humans in a compact form: per-run summary, top healed elements, top strategies, trend, and flags (high heal rate, LLM outage, low confidence). Add thresholds/alerts (e.g. heal rate > X% over N runs → investigate locators/app; false-heal rate > 0 → review). Keep dashboards honest: don't count skipped/blocked actions, and clarify whether metrics are per action or per test. In Java/C#: like logging/telemetry with structured events and aggregate queries — the value is in definitions and drill-down, not chart polish.

**Deliverable:** an events schema + aggregation script + a report showing heal/strategy/confidence/latency and false-heal indicators.

### 🧪 Hands-on (~1.5–2 hrs)

1. Define `events.jsonl` schema (fields above; include a `verified` field: action/assertion outcome after heal).
2. Emit events from your healer (or simulate if Day 163 isn't fully integrated); ensure every heal logs attempts and final outcome.
3. Write `report.py`: read events, compute totals/heals by element/strategy, average latency, LLM usage, and "healed then failed" counts; output Markdown/CSV.
4. Validate: manually recompute 2–3 numbers from raw events; ensure the report matches.
5. Add 2 threshold rules and a synthetic false-heal example (heal then fail) to demonstrate the flag; document how you'd investigate it.

**Correct result:** reproducible report from raw events, numbers match manual calculation, false-heal indicator works on synthetic data, and thresholds are documented.

**Safety:** no secrets/PII in event payloads or reports; redact; don't log page content unnecessarily; restrict report access if shared; clean up demo data.

### 🤖 AI Prompt

```
You are a QA telemetry/reporting engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design healing reporting/metrics in ~250 words: event schema (test/run/step/element/attempts/strategy/confidence/latency/outcome/verified), aggregates (heals by element/strategy, healed-then-failed, LLM usage/latency, fallback rate), denominators, thresholds/alerts, and a repeatable report pipeline from raw events; include anti-patterns (counting skipped actions, hidden retries, no denominators). Then give me an exercise: a JSONL event schema, an aggregation script outline, and a report template with a manual-verification step (recompute 2–3 numbers) plus a synthetic false-heal case. Include a Java/C# telemetry/query analogy and tell me what to verify about my runner/plugin output formats.
Output format: schema, metrics/definitions, report template, and verification steps. Ask me clarifying questions first if anything is ambiguous (where events are stored, report audience, or data volume).
```

### ✅ Self-check

1. Why track "healed then failed" separately? *(It can reveal wrong-element heals or real defects; a heal count alone can look like success.)*
2. What must every metric have? *(A clear definition and denominator, with exclusions/skips documented.)*
3. Why verify the report against raw events? *(To catch parsing/aggregation bugs and keep the dashboard trustworthy.)*

### 📝 Notes to write

- Event schema + aggregation approach:
- Report numbers + manual verification:
- Threshold rules + false-heal investigation plan:

---

## Day 165 — Day 4: Test, Document, Evaluate

### 📖 Learn

Finish the mini project with evidence: test the framework (unit + integration), document it (README/design/runbook/limits), and evaluate honestly. Tests: resolver unit tests (candidate order, uniqueness failure, all-fail error), matcher tests with fake LLM (valid/invalid/low confidence), and integration tests with controlled locator breaks (deterministic fallback; LLM optional). Evaluate against your pre-defined criteria: repair rate on seeded breaks, false heal rate, runtime overhead, LLM cost/latency (if used), and maintenance (how many locators/registries changed). Include a "with healing vs without" A/B where feasible and a clear statement of limits (which break classes it handles; what it doesn't: wrong app semantics, assertion failures, real bugs). Document: setup, config, how to enable/disable LLM, how to read logs/reports, how to quarantine/flag, and how to roll back (feature flag/LLM off). Add a short risks/unknowns list and a retention/cleanup note. Java/C#: this is like a small service with tests, docs, and a release note; evaluation is like a benchmark with a baseline and explicit hypotheses.

**Deliverable:** tested framework (with results), README/runbook, evaluation report with numbers/limits, and a retro with next steps.

### 🧪 Hands-on (~2–3 hrs, can split)

1. Write tests: resolver (order, unique, all-fail message), matcher (fake client valid/invalid/low confidence), and integration with controlled breaks (deterministic; LLM on/off if available).
2. Run the suite; ensure tests don't require the real LLM (mock) and that integration tests are marked/skipped if unavailable.
3. Write README: purpose, architecture, install/run, config (LLM off by default), logging/reporting, guardrails, troubleshooting, and limits.
4. Run evaluation: seed 3–5 locator breaks (deterministic class/attr/label changes), measure repair rate, false heals (verify action outcome), runtime overhead (healing on/off), and any LLM latency/cost if enabled; record sample size and conditions.
5. Write evaluation + retro: results vs criteria, what failed, what you'd change, and a next-iteration plan; include a rollback/flag instruction.

**Correct result:** passing tests (mocking where needed), README/runbook, evaluation with numbers and explicit limits, and a retro; no unverified claims.

**Safety:** demo/sandbox data; no production secrets/PII; mock LLM in tests; cap real API calls/cost; don't run destructive scenarios; respect licensing for any tool code you vendor.

### 🤖 AI Prompt

```
You are a QA engineering reviewer and project coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: help me finish a small self-healing framework mini project in ~250 words: test plan (resolver/matcher unit tests with fakes; integration with controlled breaks), documentation (README/runbook/config/enable-disable/limits/rollback), and an evaluation plan (seeded breaks, repair rate, false heal rate, runtime overhead, LLM cost/latency if used, sample size/conditions). Then give me acceptance criteria and a report/retro template with honest limits and anti-patterns (overclaiming, no baseline, real LLM calls in tests). Ask me clarifying questions first if anything is ambiguous (whether I have LLM access, suite size, or time).
Output format: test plan, doc outline, evaluation plan, and retro template.
```

### ✅ Self-check

1. Why mock the LLM in tests? *(Determinism, cost/latency, no PII/secrets, and stable CI.)*
2. What makes an evaluation credible? *(Pre-defined criteria, seeded/known breaks, sample size/conditions, baselines, and explicit limits.)*
3. What must the docs include for someone else to run it safely? *(Setup/config enable-disable/guardrails/logs/report/rollback/limits.)*

### 📝 Notes to write

- Test results (unit/integration, mocks/skip reasons):
- Evaluation numbers vs criteria + limits:
- Retro + next steps + rollback notes:

---

## Day 166 — Visual Regression Pipeline Build

### 📖 Learn

Build a visual regression pipeline, not just a script: inputs (3+ pages, stable data/viewports), capture (waits for readiness, deterministic rendering, disable animations where possible, ignore dynamic regions), compare (pixel diff with threshold, or visual AI), review (diff report + human approval), and storage (baselines in repo/CI artifacts with access control), plus CI integration (trigger on PR/main, artifacts, retries limited, and clear failure semantics: visual diff fails the build only if policy says so). Design decisions: which pages/flows, viewports, browsers, and when to run (PR for changed areas vs nightly full); how to handle updates (intentional baseline change via PR/approval, not auto-accept); how to avoid flaky baselines (pin browser/fonts/zoom/OS where possible, seed data, freeze clocks, mask ads/clocks). Tooling: BackstopJS config/scenarios/captures and test/approve, or Percy/Applitools if available — verify current commands/SDK support for your language/runtime. Pipeline needs observability: capture time, diff counts/pixel ratios, ignored regions, baseline versions, and failure classification (real vs environment vs dynamic). In Java/C#: like snapshot/approval tests in CI with an artifact and an approval process; the pipeline is the automation around that contract.

**Deliverable:** a visual pipeline config + CI job (or local reproducible script) + baseline set for 3 pages × viewports + a diff-review/approval process.

### 🧪 Hands-on (~2–3 hrs)

1. Choose 3 pages and 2–3 viewports; define stable data and ignore regions (document reasons).
2. Configure BackstopJS (scenarios/captures: path, delay, misMatchThreshold, engine, viewports) or a Percy/Applitools setup you have access to; verify current flags/keys in docs.
3. Create baselines, run a full pass, and confirm the report/baseline storage works locally.
4. Add a CI job (GitHub Actions example: install deps, run visual tests, upload report/artifacts on failure) with limited retries and clear logs; keep secrets out of the repo.
5. Introduce 2 controlled changes (one real UI change, one dynamic/environment noise) and verify the pipeline classifies/reports them correctly; document the approval process for intentional changes.

**Correct result:** pipeline runs reproducibly, baselines exist, a real diff is caught, noise is explained/ignored by policy, and intentional baseline updates require review/approval.

**Safety:** demo/test data; no PII in screenshots; respect site terms; don't auto-accept baselines in bulk; manage artifact/baseline access; don't run against production; rate-limit.

### 🤖 AI Prompt

```
You are a visual QA/DevOps engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: design a visual regression pipeline in ~250 words: scope (pages/viewports/browsers), deterministic capture (waits, animations, dynamic content/ignore regions), comparison (pixel threshold vs visual AI), review/approval (no bulk baseline updates), storage/access, CI integration with artifacts and failure semantics, and observability (capture time, diff counts, baselines, classification). Then give me an exercise: 3 pages × 2–3 viewports, a BackstopJS-style config sketch (verify current keys/commands) or a Percy/Applitools option if available, a CI job sketch, and a test plan with 2 controlled changes (real vs noise) plus approval/rollback steps. Include a Java/C# snapshot/approval-test analogy. Do not invent CLI flags, pricing, or Python/Playwright SDK support — tell me what to verify.
Output format: pipeline design, config/job sketch, test plan, and approval/rollback steps. Ask me clarifying questions first if anything is ambiguous (tool access, CI system, or app stability).
```

### ✅ Self-check

1. Why must intentional visual changes require review/approval? *(To prevent silent baseline updates that hide real regressions and keep baselines meaningful.)*
2. What are common causes of visual flakiness? *(Environment/fonts/zoom/OS, animations, dynamic content, timing, data changes.)*
3. What should a visual pipeline report? *(Diffs/regions, thresholds, baseline versions, capture environment, and classification/next action.)*

### 📝 Notes to write

- Pipeline scope + config/job (verified/unknown):
- Baselines + 2 controlled-change results:
- Approval/rollback + known flakiness risks:

---

## Day 167 — Visual Pipeline Review and Hardening

### 📖 Learn

Review and harden: what breaks in visual pipelines over time and how to reduce false positives/negatives without weakening coverage. Review the config/pipeline for: viewport/browser pinning, delays vs condition-based waits, ignore regions (too broad = missed bugs), thresholds (too loose = missed changes), baseline churn (who/when/why), CI cost/time, retry usage (visual diffs shouldn't be retried blindly; environment issues may need a re-run with evidence), and flaky-environment handling (fonts/OS/zoom, GPU/rendering, locale, cookies/consent banners). Hardening ideas: pin browser/fonts, use stable test data, mask known-dynamic regions with justification, run a "known-good" smoke baseline, record environment metadata in reports, add a "diff classification" workflow (real/expected/ignore) with ticket links, and limit baselines to changed paths where possible. Add guardrails: no auto-approve, max threshold changes per PR, and a review checklist. Measure: flake/false-positive rate, time to review, and missed-defect risk (can't be measured directly — use audits/spot checks). Java/C#: like hardening a snapshot-test pipeline in CI: deterministic inputs, explicit approvals, and clear failure taxonomy; avoid over-tuning thresholds until you have data.

**Deliverable:** a hardening checklist applied to your pipeline + a review report (false positives/negatives, cost/time, and 3 concrete improvements with before/after).

### 🧪 Hands-on (~1.5–2 hrs)

1. Review your Day 166 pipeline/config/CI: list risks (environment, dynamic content, thresholds, baseline churn, retries, cost).
2. Apply 3 hardening changes (e.g. pin browser/fonts, reduce a broad ignore region, add environment metadata/labels, replace a fixed delay with a condition where possible) and re-run.
3. Create a diff-review checklist and use it on 3 recent/synthetic diffs; classify each (real/expected/ignore) and record the action/owner.
4. Measure before/after: run count/time, false positives (noise flagged), and any missed changes (via seeded real change); document.
5. Write a short hardening note with limits (what you still can't detect) and a next-review cadence.

**Correct result:** 3 changes implemented and measured, a diff-review checklist used, and a report with false positives/negatives and next actions.

**Safety:** demo/test data; no PII; don't weaken thresholds to hide real bugs; don't run against production; respect rate limits/terms; redact reports.

### 🤖 AI Prompt

```
You are a visual QA reviewer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: review/harden a visual regression pipeline in ~250 words: risks (environment, dynamic content, ignore regions, thresholds, baseline churn, retries, cost), hardening measures (pin browsers/fonts, stable data, justified ignores, environment metadata, classification workflow with owners, no auto-approve, threshold change limits), and measurement (false positives/negatives via seeded changes, review time, missed-defect risk). Then give me an exercise: a hardening checklist, a diff-review checklist, and before/after measurement plan; ask me to apply 3 changes and classify 3 diffs. Include a Java/C# snapshot-test hardening analogy and tell me what to verify about tool/version specifics.
Output format: checklist, review template, and measurement plan. Ask me clarifying questions first if anything is ambiguous (tool, app stability, or CI constraints).
```

### ✅ Self-check

1. Why is a too-broad ignore region dangerous? *(It can hide real layout/content changes and reduce coverage to near zero.)*
2. Why not auto-accept baselines? *(It can mask regressions and destroys the review signal; intentional changes need rationale/approval.)*
3. How do you estimate missed defects? *(Seeded real changes/spot audits; acknowledge it's indirect and track false negatives over time.)*

### 📝 Notes to write

- Hardening checklist + 3 changes + results:
- Diff-review checklist + classifications:
- Before/after metrics + limits + next cadence:

---

## Day 168 — Phase 5 Assessment (Self-Quiz + Milestone)

### 📖 Learn

Phase 5 assessment: consolidate flakiness, healing, visual regression, and reporting into a defensible position. The milestone is not "I used a self-healing tool" but "I can detect flakiness with data, contain it without hiding it, heal with guardrails, and report outcomes honestly". Answer from your own artifacts (logs, reports, designs), not memory alone. Expect to explain: failure triage, flake rate definitions, retry/quarantine policy, wait/auto-wait, fallback ordering, LLM matching constraints/validation, healer design and limits, Healenium vs custom, visual pipeline design/approval, metrics/denominators, RCA, and evaluation. Also articulate tradeoffs: healing vs stable locators, retries vs fixes, commercial vs open source, AI vs deterministic, visual coverage vs maintenance. Prepare a 5-minute walkthrough (problem → design → evidence → limits → next step) and a list of what you'd verify in a real project (versions, licensing, cost, environment parity). Java/C#: this is like a technical interview/design review plus a code-review of your own tests — clarity, evidence, and tradeoffs matter more than buzzwords.

**Deliverable:** a completed self-quiz (20 questions), a milestone summary with evidence links, and a personal next-30-days plan.

### 🧪 Hands-on (~2 hrs)

1. Take 20 questions (below or generated) and answer in writing; mark confidence (high/med/low) for each.
2. For low-confidence answers, verify in docs/notes and record the source/version.
3. Build a milestone summary: what I built (resolver/healer/report/visual pipeline), evidence (logs/reports/test results), metrics (before/after where available), limits/risks, and 3 next actions.
4. Do a 5-minute mock walkthrough aloud/written; note gaps.
5. Write a next-30-days plan: 3 concrete improvements (e.g. more seeded flaky breaks, LLM eval set expansion, visual baseline hygiene) with acceptance criteria.

**Correct result:** 20 answered questions with verified low-confidence items, a milestone summary with evidence, and a specific next-30-days plan.

**Safety:** no secrets/PII in summary/screenshots; redact logs; don't overstate metrics or tool capabilities; keep artifacts access-controlled.

Sample self-quiz (answer these; add your own):
1. Define flaky and why one green run isn't enough.
2. When is a retry acceptable, and what must be logged?
3. Why is quarantine time-boxed, and what are exit criteria?
4. Give a locator fallback order and why uniqueness matters.
5. What must an LLM matcher validate before acting?
6. Why keep assertions outside the healer?
7. When might Healenium be a poor fit?
8. What are 3 causes of visual flakiness and one mitigation each?
9. Define flake rate with correct denominators.
10. What's the difference between symptom and root cause?

### 🤖 AI Prompt

```
You are a Phase 5 examiner and coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: ask me 20 questions one at a time on Phase 5 (flaky detection/retries/quarantine, waits/isolation/reset, fallback locators, LLM matching, a simple healer, Healenium vs custom, visual regression/pipelines, metrics/reporting, RCA, and evaluation). Give brief feedback after each, then a score, a strengths/gaps list, and a personalized 30-day plan. Start with question 1 and wait for my answer. Also give me a checklist for a 5-minute milestone walkthrough (problem/design/evidence/limits/next step).
Output format: Q1 only first (one question at a time), with a note that I'll answer before the next. Ask me clarifying questions first if anything is ambiguous (my project context or time budget).
```

### ✅ Self-check

1. What is the Phase 5 milestone in one sentence? *(Detect flakiness with data, contain/quarantine responsibly, heal with guardrails, and report/evaluate honestly.)*
2. Name 3 things you would not let a self-healing tool do. *(Change assertions, auto-heal destructive/security actions, silently accept baselines or hide real bugs.)*
3. What belongs in a 5-minute walkthrough? *(Problem, design, evidence/metrics, limits/risks, next steps.)*

### 📝 Notes to write

- Self-quiz score + low-confidence items verified (source/version):
- Milestone summary (built/evidence/metrics/limits):
- Next 30 days (3 actions + acceptance criteria):

---

*Phase 5 ends here. Days 169+ continue in `study/phase-6-testdata.md` (test data & environments).*
