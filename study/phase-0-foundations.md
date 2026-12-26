# Phase 0 — Real-Time Study Material with AI (Days 1–14)

> **Format for every day:**
> - 📖 **Learn** — concise explanation (in your context: you know Java/C#)
> - 🧪 **Hands-on** — real task with sample code / concrete actions
> - 🤖 **AI Prompt** — copy-paste into ChatGPT / Copilot / Cursor / Antigravity
> - ✅ **Self-check** — questions to answer from memory
> - 📝 **Notes to write**
>
> **Daily time:** ~1.5 hrs weekdays, 3 hrs weekends.

---

# 📅 DAY 1 — What is QA, QC, and Testing?

## 📖 Learn

| Concept | Definition | Focus |
|---------|-----------|-------|
| **QA (Quality Assurance)** | Process-oriented. Prevents defects by improving processes (test plans, standards, reviews) | "How do we prevent bugs?" |
| **QC (Quality Control)** | Product-oriented. Detects defects in the product (testing, inspections) | "How do we find bugs?" |
| **Testing** | Specific activity of executing software to find defects | "Does this work?" |
| **Software Testing** | Verification & validation of software against requirements | Verify = build right product; Validate = right product |

**Key mental model (useful for Java/C# engineers):**
- QA = like enforcing coding standards + code review process (prevent)
- QC = like running unit tests and static analysis (detect)
- Testing = running the actual app

**SDLC (Software Development Life Cycle):** Requirements → Design → Implementation → Testing → Deployment → Maintenance.

## 🧪 Hands-on

1. Open a notepad and write 3 sentences explaining QA vs QC vs Testing using your own analogy (e.g., QA = building a better factory, QC = inspecting the product).
2. Draw the SDLC flow on paper with 6 boxes and arrows.
3. Write down one example of a QA activity and one QC activity for a login page:
   - QA activity: Review requirements with the business before dev starts
   - QC activity: Run a login test with wrong password

## 🤖 AI Prompt (Day 1)

```
You are a senior QA coach. I have basic Java and C# background and some manual QA experience, and I'm learning QA automation with AI.

Explain QA vs QC vs Testing using an analogy from software engineering that I'll understand because I know Java/C#. 
Use a table with: Concept | Focus (process vs product) | Example in a login feature | Analogy from programming.
Then give me 5 quiz questions with answers at the end.
Keep it under 400 words. Be concrete, no fluff.
```

**Follow-up AI prompt (deepen):**
```
Now give me a real-world example of a defect that QA process prevented vs a defect that testing found. 
Explain how my Java/C# OOP knowledge helps me write better test cases (classes = page objects, interfaces = interfaces).
```

## ✅ Self-check

1. QA is ___oriented while QC is ___oriented. *(process / product)*
2. Give one QA and one QC activity for a "checkout" feature.
3. What does "verification" mean vs "validation"?

## 📝 Notes to write

- My own analogy:
- 5 SDLC phases + what happens in each:
- One Java/C# mapping (class → page object, interface → API contract):

---

# 📅 DAY 2 — STLC (Software Testing Life Cycle)

## 📖 Learn

STLC phases (7):

1. **Requirement Analysis** — understand what to test, traceability
2. **Test Planning** — scope, approach, resources, schedule, estimate
3. **Test Case Design** — write cases, reviews, entry criteria
4. **Environment Setup** — build/test env, data, tools
5. **Test Execution** — run, log defects, compare actual vs expected
6. **Defect Closure / Re-testing** — verify fixes
7. **Test Closure** — reports, metrics, lessons learned

Each phase has entry criteria, activities, exit criteria, deliverables.

## 🧪 Hands-on

Create a table:

| Phase | Entry Criteria | Activities | Exit Criteria | Deliverables |

Fill it for a "login + logout" feature (10–15 rows total is fine).

## 🤖 AI Prompt (Day 2)

```
You are a QA lead mentoring a manual QA engineer with Java/C# background.

Create a table for STLC for an e-commerce "user login" feature. Columns: Phase | Entry Criteria | Activities | Exit Criteria | Deliverables.
Include 7 phases. Be specific and realistic. Then list 3 common mistakes teams make in STLC and how to avoid them.
Format as markdown table.
```

## ✅ Self-check

1. First STLC phase? *(Requirement Analysis)*
2. Which phase produces the Test Plan? *(Test Planning)*
3. What happens after defect fix? *(Re-testing / defect verification)*

## 📝 Notes to write

- My filled STLC table (paste it here)
- One thing I found surprising:

---

# 📅 DAY 3 — Types of Testing

## 📖 Learn

**By level:**
- Unit — smallest piece (function/method); developer usually
- Integration — pieces together
- System — whole system end-to-end
- Acceptance — validates user/business needs (UAT)

**By type:**
- Functional — what the system does (login, cart)
- Non-functional — how well: performance, security, usability, reliability, compatibility, accessibility

**Test pyramid** (concept): many unit, some integration, few E2E. Faster/cheaper at base; E2E slow/flaky at top.

## 🧪 Hands-on

For an e-commerce app, write 3 tests at each level:

| Level | Test example | Why this level |
|-------|-------------|----------------|
| Unit | discount calculation returns correct % | fast, deterministic |
| Integration | cart + payment gateway integration | services together |
| System | full checkout flow | end-to-end |

## 🤖 AI Prompt (Day 3)

```
You are a QA architect. For an e-commerce app (users browse, add to cart, checkout with payment), list 3 test examples at each level: Unit, Integration, System, Acceptance. 
For each, say why that level is the right choice and what would go wrong if you only tested at another level.
Then explain the test pyramid and test trophy in simple terms with a small diagram (ASCII or mermaid).
```

## ✅ Self-check

1. Which level is fastest? *(Unit)*
2. Name 3 non-functional test types. *(Performance, Security, Usability)*
3. Why few E2E tests? *(Slow, expensive, brittle)*

## 📝 Notes to write

- Your 12 tests table:
- One insight about pyramid:

---

# 📅 DAY 4 — Writing Good Test Cases

## 📖 Learn

A good test case has:
- **ID** (TC-001)
- **Title** (action + expected behavior, e.g., "Login with valid credentials shows dashboard")
- **Preconditions** (account exists, not locked)
- **Steps** (numbered, reproducible)
- **Test Data** (username, password)
- **Expected Result** (specific, observable)
- **Priority** (High/Medium/Low)
- **Type** (functional/non-functional)

Good = independent, atomic, clear, one behavior per case, no implementation details.

## 🧪 Hands-on

Write 5 test cases for SauceDemo login:
1. Valid user + valid password → inventory page
2. Invalid password → error message
3. Empty username → validation error
4. Locked-out user → specific message
5. Password shown/hidden toggle

Use the template above.

## 🤖 AI Prompt (Day 4)

```
You are a senior QA engineer mentoring a beginner.

Here is a login feature: username/password, locked user, empty fields, password toggle. 
Write 5 test cases in a markdown table with columns: ID | Title | Preconditions | Steps | Test Data | Expected Result | Priority.
Make them independent and atomic. Then give me a checklist of "what makes a bad test case" with examples of each.
```

## ✅ Self-check

1. Should one test case check multiple behaviors? *(No — atomic)*
2. Why "expected result" must be observable? *(So it can be verified objectively)*

## 📝 Notes to write

- Your 5 test cases:
- One improvement you made after AI review:

---

# 📅 DAY 5 — Bug Reports (Severity vs Priority)

## 📖 Learn

Bug report fields: Title, Environment (OS/browser/build), Steps to Reproduce, Expected, Actual, Severity, Priority, Attachments (screenshots/video), Notes.

- **Severity** = impact on system (critical/major/minor/trivial)
- **Priority** = how urgently business wants it fixed

Examples:
- Critical severity + low priority: typo on rarely used admin page (impact low? no—choose: app crashes on launch = high severity + high priority; spelling error on login button = low severity + high priority maybe)
- Good example: Login button misspelled → severity low, priority high (blocks all users)

## 🧪 Hands-on

File 3 bug reports for SauceDemo (use the demo app's known behaviors or simulate):
1. A layout/visibility issue
2. A validation issue
3. A minor typo

Include screenshots (use a phone/PC screenshot).

## 🤖 AI Prompt (Day 5)

```
You are a QA lead. Here is a bug I found in a demo e-commerce app: <describe it>.
Help me write a professional bug report with: Title | Environment | Steps to Reproduce | Expected | Actual | Severity | Priority | Suggested Fix.
Then explain severity vs priority with 5 real examples (including one where severity is high but priority is low, and one where severity is low but priority is high).
```

## ✅ Self-check

1. Most important part of a bug report? *(Clear repro steps)*
2. Give high-severity/low-priority example.

## 📝 Notes to write

- Your 3 bug reports (paste)
- Severity vs priority examples:

---

# 📅 DAY 6 — Agile/Scrum Testing

## 📖 Learn

- Sprint (1–4 weeks), backlog, user stories, story points
- Testing happens throughout sprint (shift-left), not just at end
- Definition of Done (DoD): e.g., code reviewed, tests pass, docs updated, acceptance criteria met
- Daily standup, sprint review, retrospective
- Test activities: refinement, planning, automation, regression, UAT support

## 🧪 Hands-on

Write a DoD checklist for a "User Login" story (5–8 items).

Example items:
- Acceptance criteria verified
- Unit/integration tests pass
- Automated UI test added (if applicable)
- Code review approved
- Security/accessibility check (if relevant)
- Documentation updated

## 🤖 AI Prompt (Day 6)

```
You are an Agile QA coach. I have basic Java/C# and some manual QA experience.

Write a Definition of Done checklist for a user login story. Make it practical (8 items), split into "developer", "QA", and "team" responsibilities.
Then explain how testing is distributed across a 2-week sprint (day-by-day rough plan) for a team of 1 dev + 1 QA.
```

## ✅ Self-check

1. When does testing happen in Agile? *(Throughout the sprint)*
2. What is shift-left? *(Testing/quality activities earlier in lifecycle)*

## 📝 Notes to write

- Your DoD checklist:
- Sprint plan you wrote:

---

# 📅 DAY 7 — Exploratory Testing

## 📖 Learn

- Scripted = predefined steps; exploratory = simultaneous learning/design/execution
- Session-based: time-boxed (e.g., 30–60 min), charter: "Explore [area] to discover [bugs/insights]"
- Heuristics: SFDPOT (Structure, Function, Data, Platform, Operations, Time) or FEW HICCUPPS
- Session notes: what you did, observations, bugs, ideas

## 🧪 Hands-on

Run a 30-min exploratory session on SauceDemo. Charter example: "Explore checkout flow to discover usability and validation issues."
Log a table: Time | Area | Action | Observation | Bug? (Y/N) | Notes

## 🤖 AI Prompt (Day 7)

```
You are a QA mentor. Teach me session-based exploratory testing in 200 words.
Give me 3 example charters for an e-commerce site (checkout, search, login) and the SFDPOT heuristics as a checklist I can use during a 30-min session.
Then suggest a session note template I can fill during testing.
```

## ✅ Self-check

1. Difference between scripted and exploratory? *(Predefined steps vs learning/executing simultaneously)*
2. What is a charter? *(Time-boxed exploration goal)*

## 📝 Notes to write

- Your session notes table:
- 2 findings:

---

# 📅 DAY 8 — Test Planning & Risk-Based Testing

## 📖 Learn

Test plan contents: scope (in/out), approach, test types, environment, data, roles, schedule, risks, entry/exit criteria.

Risk-based testing: prioritize by Risk = Likelihood × Impact. High-risk areas get more tests.

Risk examples: payment processing (high impact) vs cosmetic text (low impact).

## 🧪 Hands-on

Write a 1-page test plan for SauceDemo: Scope, In/Out of scope, Approach, Environments, Risks + mitigation, Schedule, Entry/Exit criteria.

## 🤖 AI Prompt (Day 8)

```
You are a QA manager. Create a concise test plan template for a small e-commerce web app (login, catalog, cart, checkout). 
Include: Scope (in/out), Test approach, Environments, Test data needs, Risks with likelihood/impact/mitigation, Schedule (2-week), Entry/Exit criteria.
Then show how to prioritize 8 features by risk (list likelihood, impact, risk score, priority).
```

## ✅ Self-check

1. Risk-based testing formula? *(Likelihood × Impact)*
2. Why include "out of scope" in a plan? *(Avoids ambiguity and disputes)*

## 📝 Notes to write

- Your 1-page plan:
- Top 3 risks + mitigations:

---

# 📅 DAY 9 — Smoke, Sanity, Regression

## 📖 Learn

- Smoke: broad, shallow; build verification ("is it stable enough to test?")
- Sanity: narrow, deep; after a fix, check the specific area
- Regression: re-run existing tests to ensure changes didn't break anything
- Retest: verify the specific defect is fixed

## 🧪 Hands-on

List 10 tests for a regression suite for an e-commerce app (e.g., login, search, add to cart, checkout, payment, order confirmation, profile edit, logout, password reset, coupon).

Mark which would be smoke (3–4) vs regression (rest).

## 🤖 AI Prompt (Day 9)

```
You are a QA lead. For an e-commerce app, give 10 regression test cases (title + what it verifies) and clearly mark which 3–4 would be part of a smoke suite and why.
Then explain smoke vs sanity vs retest vs regression with a simple example scenario (a bug fix is deployed).
```

## ✅ Self-check

1. Smoke vs Sanity? *(Broad/shallow vs narrow/deep)*
2. What does regression protect against? *(New changes breaking existing behavior)*

## 📝 Notes to write

- Your 10 tests with smoke/regression marks:
- One insight:

---

# 📅 DAY 10 — Test Data: Equivalence Partitioning & BVA

## 📖 Learn

- Equivalence Partitioning (EP): divide inputs into classes; one representative per class is enough
- Boundary Value Analysis (BVA): test boundaries (min, min-1, min+1, max, max-1, max+1)
- Decision tables for business rules

Example: age 18–60
- EP: <18 invalid, 18–60 valid, >60 invalid
- BVA: 17, 18, 19, 59, 60, 61

## 🧪 Hands-on

For "quantity field: 1–10":
- List EP classes
- List BVA values

For a "discount: 10% if order > 100, 20% if > 500":
- Build a decision table / boundary cases

## 🤖 AI Prompt (Day 10)

```
You are a QA testing coach. Explain equivalence partitioning and boundary value analysis with 2 examples (one numeric range, one business rule).
Then give me a practice exercise: a "quantity 1–10" field and a "discount 10% >100, 20% >500" rule. Provide the answers separately at the end (so I can try first).
```

## ✅ Self-check

1. BVA values for range 1–10? *(0,1,2,9,10,11)*
2. Why EP reduces test count? *(Inputs with same behavior grouped)*

## 📝 Notes to write

- Your EP/BVA lists:
- Decision table (if used):

---

# 📅 DAY 11 — Test Metrics & Reporting

## 📖 Learn

- Pass rate = passed / total executed
- Defect density = defects / size (e.g., per KLOC or per module)
- Defect leakage = defects found in production / total defects (higher is worse)
- Test coverage = % of requirements/code covered (context matters)
- Flaky rate = flaky tests / total tests

Be careful: metrics guide decisions, not vanity.

## 🧪 Hands-on

Calculate:
- 100 tests, 85 pass, 15 fail, 3 escaped to production.
- Pass rate? Defect leakage (assuming total defects = 20)?

Then decide: what would you report to a manager (3 bullet points)?

## 🤖 AI Prompt (Day 11)

```
You are a QA metrics expert. Explain pass rate, defect density, defect leakage, coverage, and flaky rate with formulas and a small example.
Then give me a scenario: 100 tests, 85 pass, 15 fail, 3 escaped; total defects 20. Ask me to compute and then tell me what I should report to a manager in 3 bullets.
```

## ✅ Self-check

1. Defect leakage formula? *(Prod defects / total defects)*
2. Why not rely only on pass rate? *(Doesn't show severity/coverage/leakage)*

## 📝 Notes to write

- Your calculations:
- Your 3-bullet manager report:

---

# 📅 DAY 12 — QA Tools Landscape (2026)

## 📖 Learn

Categories and examples:
- UI automation: Playwright, Selenium, Cypress
- API: Postman, REST Assured, requests/pytest, pytest + requests
- Mobile: Appium, Espresso, XCUITest
- Performance: k6, JMeter, Gatling
- Security: OWASP ZAP, Burp Suite
- Visual: Percy, Applitools, BackstopJS
- Reporting: Allure, TestRail/Xray (management), CI (GitHub Actions, Jenkins)
- AI-assisted: Copilot, Cursor, Antigravity, Healenium (self-healing)

Choose by: language, team skill, budget, cloud/CI, maintenance.

## 🧪 Hands-on

Build a comparison table: Tool | Category | Language | Cost | Best for.

Pick your stack: Playwright (Python) + requests/pytest + Appium (mobile) + Allure + GitHub Actions.

## 🤖 AI Prompt (Day 12)

```
You are a QA tooling consultant. I have basic Java/C# and some manual QA experience; I want to learn QA automation with AI across web, API, and mobile.

Build a comparison table of tools in these categories: UI web automation, API testing, mobile automation, performance, security, visual regression, reporting, CI. Columns: Tool | Category | Language | Cost | Best for | Learning curve (1-5).
Then recommend a stack for me and explain why, with a 4-week learning order.
```

## ✅ Self-check

1. Name 2 UI automation tools. *(Playwright, Selenium)*
2. Name 2 API tools. *(Postman, requests/pytest)*

## 📝 Notes to write

- Your tool comparison table:
- Your chosen stack + why:

---

# 📅 DAY 13 — Review & Mini Project

## 🧪 Hands-on (no new concepts)

Project: For SauceDemo (or a similar demo app):
1. Write a test plan (1 page)
2. Write 15 test cases (use Day 4 template)
3. File 5 bug reports (Day 5 template) with screenshots
4. Do a 30-min exploratory session (Day 7 charter) and log notes
5. Apply EP/BVA to 2 fields (Day 10)

Deliverable: a single `phase0-project.md` file with all of the above.

## 🤖 AI Prompt (Day 13)

```
You are a QA reviewer. Review my phase 0 project artifacts (test plan, 15 test cases, 5 bug reports, exploratory notes, EP/BVA exercise).
For each, give: what's good, what's missing (using standard QA checklists), and 3 concrete improvements. 
Then ask me 10 quiz questions about Phase 0 and wait for my answers before giving the key.
```

## ✅ Self-check

Can you answer all self-checks from Days 1–12 without notes?

## 📝 Notes to write

- What you'd improve:
- Top 5 concepts you must remember:

---

# 📅 DAY 14 — Phase 0 Assessment

## 🧪 Hands-on

Self-quiz (20 questions). Suggested areas:
- QA vs QC vs Testing
- SDLC/STLC phases
- Test levels/types
- Test case quality
- Severity vs priority
- Agile/DoD
- Exploratory/charter
- Risk-based testing
- Smoke/sanity/regression/retest
- EP/BVA
- Metrics formulas
- Tool categories

Score yourself: <70% → revisit weak days; 70–85% → okay, move on; >85% → solid.

## 🤖 AI Prompt (Day 14)

```
You are a Phase 0 examiner. Ask me 20 multiple-choice or short-answer questions one at a time about software testing fundamentals (QA/QC, STLC, test types, test cases, bug reports, Agile, exploratory, risk, smoke/sanity/regression, EP/BVA, metrics, tools).
After each answer, give brief feedback. At the end, give a score and a personalized study list of weak areas.
Start with question 1 now.
```

## ✅ Milestone

✅ You can write professional test cases and bug reports, and explain shift-left testing.

---

## 📌 Phase 0 Key Takeaways (paste into your notes)

- QA = prevent defects (process); QC = detect defects (product)
- STLC: Requirement Analysis → Planning → Design → Setup → Execution → Closure → Re-test/verify
- Test pyramid: many unit, some integration, few E2E
- Good test cases are atomic, independent, observable
- Severity = impact; Priority = urgency
- Risk-based testing: prioritize by likelihood × impact
- Smoke = broad/shallow; Sanity = narrow/deep; Regression = prevent regressions; Retest = verify fix
- EP/BVA reduce effort by testing representative/boundary values
- Metrics guide decisions; don't chase vanity numbers
- Choose tools by language, team, budget, maintenance

---
*Next: [Phase 1 — Programming Refresher](../phase-1-programming.md) and its study folder*
