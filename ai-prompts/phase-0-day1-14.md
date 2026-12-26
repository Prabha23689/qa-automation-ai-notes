# Phase 0 AI Prompts (Days 1–14)

Copy the prompt for the day you're studying. Replace `<placeholders>`.

---

## Day 1 — QA vs QC vs Testing

```
You are a senior QA coach. I have basic Java and C# background and some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Explain QA vs QC vs Testing using an analogy from software engineering that I'll understand because I know Java/C#. Use a table with: Concept | Focus (process vs product) | Example in a login feature | Analogy from programming. Then give me 5 quiz questions with answers at the end. Keep it under 400 words. Be concrete, no fluff.
```

**Follow-up:** `Now give me a real-world example of a defect that QA process prevented vs a defect that testing found. Explain how my Java/C# OOP knowledge helps me write better test cases (classes = page objects, interfaces = interfaces).`

---

## Day 2 — STLC

```
You are a QA lead mentoring a manual QA engineer with Java/C# background.

Create a table for STLC for an e-commerce "user login" feature. Columns: Phase | Entry Criteria | Activities | Exit Criteria | Deliverables. Include 7 phases. Be specific and realistic. Then list 3 common mistakes teams make in STLC and how to avoid them. Format as markdown table.
```

---

## Day 3 — Types of Testing

```
You are a QA architect. For an e-commerce app (users browse, add to cart, checkout with payment), list 3 test examples at each level: Unit, Integration, System, Acceptance. For each, say why that level is the right choice and what would go wrong if you only tested at another level. Then explain the test pyramid and test trophy in simple terms with a small diagram (ASCII or mermaid).
```

---

## Day 4 — Test Cases

```
You are a senior QA engineer mentoring a beginner.

Here is a login feature: username/password, locked user, empty fields, password toggle. Write 5 test cases in a markdown table with columns: ID | Title | Preconditions | Steps | Test Data | Expected Result | Priority. Make them independent and atomic. Then give me a checklist of "what makes a bad test case" with examples of each.
```

---

## Day 5 — Bug Reports

```
You are a QA lead. Here is a bug I found in a demo e-commerce app: <describe it>.
Help me write a professional bug report with: Title | Environment | Steps to Reproduce | Expected | Actual | Severity | Priority | Suggested Fix. Then explain severity vs priority with 5 real examples (including one where severity is high but priority is low, and one where severity is low but priority is high).
```

---

## Day 6 — Agile/Scrum Testing

```
You are an Agile QA coach. I have basic Java/C# and some manual QA experience.

Write a Definition of Done checklist for a user login story. Make it practical (8 items), split into "developer", "QA", and "team" responsibilities. Then explain how testing is distributed across a 2-week sprint (day-by-day rough plan) for a team of 1 dev + 1 QA.
```

---

## Day 7 — Exploratory Testing

```
You are a QA mentor. Teach me session-based exploratory testing in 200 words. Give me 3 example charters for an e-commerce site (checkout, search, login) and the SFDPOT heuristics as a checklist I can use during a 30-min session. Then suggest a session note template I can fill during testing.
```

---

## Day 8 — Test Planning & Risk-Based Testing

```
You are a QA manager. Create a concise test plan template for a small e-commerce web app (login, catalog, cart, checkout). Include: Scope (in/out), Test approach, Environments, Test data needs, Risks with likelihood/impact/mitigation, Schedule (2-week), Entry/Exit criteria. Then show how to prioritize 8 features by risk (list likelihood, impact, risk score, priority).
```

---

## Day 9 — Smoke / Sanity / Regression

```
You are a QA lead. For an e-commerce app, give 10 regression test cases (title + what it verifies) and clearly mark which 3–4 would be part of a smoke suite and why. Then explain smoke vs sanity vs retest vs regression with a simple example scenario (a bug fix is deployed).
```

---

## Day 10 — EP & BVA

```
You are a QA testing coach. Explain equivalence partitioning and boundary value analysis with 2 examples (one numeric range, one business rule). Then give me a practice exercise: a "quantity 1–10" field and a "discount 10% >100, 20% >500" rule. Provide the answers separately at the end (so I can try first).
```

---

## Day 11 — Metrics

```
You are a QA metrics expert. Explain pass rate, defect density, defect leakage, coverage, and flaky rate with formulas and a small example. Then give me a scenario: 100 tests, 85 pass, 15 fail, 3 escaped; total defects 20. Ask me to compute and then tell me what I should report to a manager in 3 bullets.
```

---

## Day 12 — Tools Landscape

```
You are a QA tooling consultant. I have basic Java/C# and some manual QA experience; I want to learn QA automation with AI across web, API, and mobile. Build a comparison table of tools in these categories: UI web automation, API testing, mobile automation, performance, security, visual regression, reporting, CI. Columns: Tool | Category | Language | Cost | Best for | Learning curve (1-5). Then recommend a stack for me and explain why, with a 4-week learning order.
```

---

## Day 13 — Review & Mini Project

```
You are a QA reviewer. Review my phase 0 project artifacts (test plan, 15 test cases, 5 bug reports, exploratory notes, EP/BVA exercise). For each, give: what's good, what's missing (using standard QA checklists), and 3 concrete improvements. Then ask me 10 quiz questions about Phase 0 and wait for my answers before giving the key.
```

---

## Day 14 — Assessment

```
You are a Phase 0 examiner. Ask me 20 multiple-choice or short-answer questions one at a time about software testing fundamentals (QA/QC, STLC, test types, test cases, bug reports, Agile, exploratory, risk, smoke/sanity/regression, EP/BVA, metrics, tools). After each answer, give brief feedback. At the end, give a score and a personalized study list of weak areas. Start with question 1 now.
```

---

## Universal follow-up prompts

- `Explain that again more simply, with a Java/C# code analogy.`
- `Give me 3 more examples of the same concept.`
- `What are common mistakes beginners make here?`
- `Give me a 5-question quiz on just this topic.`
- `Now turn this into a one-page cheat sheet I can print.`
- `Act as a strict reviewer: what's wrong or weak in this answer?`

---
*Updated: December 2026*
