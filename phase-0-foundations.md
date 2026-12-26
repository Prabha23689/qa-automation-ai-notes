# Phase 0 — QA Foundations Refresher (Days 1–14)

> **Goal:** Refresh manual QA knowledge and align on modern testing concepts.  
> **Time:** ~1.5 hrs/day weekdays, 3 hrs/day weekends.

---

## Day 1 — What is QA, QC & Testing

**Topic:** Differences between QA, QC, Testing; SDLC overview.

**Learning Objectives:**
- Define QA, QC, and Testing clearly
- Understand SDLC phases

**Resources:**
- Guru99: "What is Software Testing" (15 min read)
- YouTube: "QA vs QC vs Testing" (10 min)

**Practice:**
- Write 3 sentences explaining QA vs QC vs Testing in your own words
- Draw SDLC diagram on paper

**Self-Check:**
1. Q: Difference between QA and QC? → A: QA is process-focused (prevent defects), QC is product-focused (detect defects)
2. Q: List 5 SDLC phases? → A: Requirements, Design, Development, Testing, Deployment

**Notes:**

---

## Day 2 — STLC (Software Testing Life Cycle)

**Topic:** STLC phases and deliverables.

**Learning Objectives:**
- List all STLC phases
- Know entry/exit criteria for each phase

**Resources:**
- Guru99: "STLC" article

**Practice:**
- Create a table: Phase | Entry Criteria | Activities | Exit Criteria | Deliverables

**Self-Check:**
1. Q: What is the first STLC phase? → A: Requirement Analysis
2. Q: What deliverable comes from Test Planning? → A: Test Plan document

---

## Day 3 — Types of Testing

**Topic:** Functional vs Non-functional testing; testing levels.

**Learning Objectives:**
- Classify test types
- Understand test pyramid

**Resources:**
- Martin Fowler: "Test Pyramid" article

**Practice:**
- For an e-commerce app, list 3 tests at each level (Unit/Integration/E2E)

**Self-Check:**
1. Q: What's at the top of the test pyramid? → A: E2E (fewer, slower)
2. Q: Name 3 non-functional test types → A: Performance, Security, Usability

---

## Day 4 — Test Cases: Writing Good Ones

**Topic:** Test case structure and best practices.

**Learning Objectives:**
- Write professional test cases
- Include: ID, Title, Preconditions, Steps, Expected Result, Priority

**Practice:**
- Write 5 test cases for SauceDemo login (valid, invalid password, empty fields, locked user, remember me)

**Self-Check:**
1. Q: What makes a good test case title? → A: Clear, action-oriented, describes expected behavior
2. Q: Should test cases be independent? → A: Yes

---

## Day 5 — Bug Reports: Writing Quality Bugs

**Topic:** Bug report structure; severity vs priority.

**Learning Objectives:**
- Write a complete bug report
- Distinguish severity from priority

**Practice:**
- File 3 bugs on SauceDemo with screenshots (find real or create scenarios)
- Use template: Title, Environment, Steps to Reproduce, Expected, Actual, Severity, Priority, Attachments

**Self-Check:**
1. Q: High severity, low priority example? → A: Typo on rarely-used admin page
2. Q: What's the most important part of a bug report? → A: Clear repro steps

---

## Day 6 — Agile/Scrum Testing

**Topic:** Testing in Agile; sprint testing; definition of done.

**Learning Objectives:**
- Understand how testing fits in sprints
- Know definition of done (DoD) for a story

**Practice:**
- Write a DoD checklist for a "User Login" story (5 items)

**Self-Check:**
1. Q: When does testing happen in Agile? → A: Throughout the sprint (shift-left)
2. Q: What is "shift-left"? → A: Testing earlier in the lifecycle

---

## Day 7 — Exploratory Testing

**Topic:** Session-based exploratory testing; charters.

**Learning Objectives:**
- Run a 30-min exploratory session
- Write a charter: "Explore X to discover Y"

**Practice:**
- 30-min exploratory session on SauceDemo; log findings in a table (Area | Observation | Bug?)

**Self-Check:**
1. Q: Difference between scripted and exploratory? → A: Scripted = predefined steps; exploratory = simultaneous design & execution

---

## Day 8 — Test Planning & Strategy

**Topic:** Test plan document; risk-based testing.

**Learning Objectives:**
- Create a basic test plan
- Prioritize tests by risk

**Practice:**
- Write a 1-page test plan for SauceDemo (scope, approach, risks, schedule)

**Self-Check:**
1. Q: What's risk-based testing? → A: Prioritize tests by likelihood × impact of failure

---

## Day 9 — Regression Testing Strategy

**Topic:** What to include in regression; smoke vs sanity.

**Learning Objectives:**
- Differentiate smoke, sanity, regression
- Build a regression suite checklist

**Practice:**
- List 10 tests for a regression suite of an e-commerce app

**Self-Check:**
1. Q: Smoke vs Sanity? → A: Smoke = broad shallow (build verification); Sanity = narrow deep (specific fix)

---

## Day 10 — Test Data Management Basics

**Topic:** Test data concepts; positive/negative/boundary values.

**Learning Objectives:**
- Apply boundary value analysis (BVA)
- Apply equivalence partitioning (EP)

**Practice:**
- For "age field (18–60)": list BVA test values and EP classes

**Self-Check:**
1. Q: BVA values for range 1–10? → A: 0,1,2,9,10,11

---

## Day 11 — Test Metrics & Reporting

**Topic:** Key QA metrics; dashboards.

**Learning Objectives:**
- Define: pass rate, defect density, defect leakage, test coverage

**Practice:**
- Calculate: 100 tests, 85 pass, 15 fail, 3 escaped to prod → pass rate? defect leakage?

**Self-Check:**
1. Q: Defect leakage formula? → A: Defects found in prod / Total defects

---

## Day 12 — QA Tools Landscape

**Topic:** Overview of modern QA tools (2026).

**Learning Objectives:**
- Know tools by category: UI, API, Mobile, Perf, Security, Reporting

**Practice:**
- Create a comparison table: Tool | Category | Language | Cost

**Self-Check:**
1. Q: Name 2 UI automation tools → A: Playwright, Selenium
2. Q: Name 2 API tools → A: Postman, RestAssured/requests

---

## Day 13 — Review & Mini Project

**Topic:** Consolidate Phase 0.

**Practice:**
- Create a test plan + 15 test cases + 5 bug reports for SauceDemo
- Present to a peer or record a 5-min walkthrough

**Self-Check:** Can you answer all previous self-check questions without notes?

---

## Day 14 — Phase 0 Assessment

**Topic:** Self-assessment quiz (20 questions).

**Practice:**
- Take a self-quiz covering Days 1–13
- Score yourself; revisit weak areas

**Milestone:** ✅ You can write professional test cases and bug reports, and explain shift-left testing.

---

## 📌 Phase 0 Key Takeaways
- QA = prevent defects; QC = detect defects
- STLC: Requirement Analysis → Planning → Design → Environment Setup → Execution → Closure
- Test pyramid: many unit, some integration, few E2E
- Good test cases are independent, clear, and reproducible
- Good bug reports have clear repro steps + expected vs actual

---
*Next: [Phase 1 — Programming Refresher](phase-1-programming.md)*
