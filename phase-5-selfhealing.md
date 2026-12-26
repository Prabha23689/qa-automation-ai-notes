# Phase 5 — Self-Healing & Smart Tests (Days 141–168)

> **Goal:** Build tests that adapt when UI changes.  
> **Time:** ~1.5 hrs/day weekdays, 3 hrs/day weekends.

---

## DAYS 141–147 — Why Tests Break

### Day 141 — Common Failure Causes
- Locator changes, timing issues, data changes, environment differences
- Practice: intentionally break 5 locators; observe failures

### Day 142 — Flaky Tests: Detection & Causes
- Race conditions, network, animation, test order dependency
- Practice: identify flaky tests in a sample suite

### Day 143 — Retry Strategies
- pytest-rerunfailures, Playwright retries
- Practice: configure retries; track flaky rate

### Day 144 — Wait Strategies Deep Dive
- Auto-wait, explicit waits, networkidle
- Practice: fix timing issues in 3 tests

### Day 145 — Test Isolation & Independence
- Shared state problems; cleanup strategies

### Day 146 — Test Data Reset Strategies
### Day 147 — Review

---

## DAYS 148–154 — Self-Healing Concepts

### Day 148 — What is Self-Healing?
- Fallback locators, AI-based element matching
- Tools overview: Healenium, Testim, Mabl, Functionize

### Day 149 — Building Fallback Locators
```python
locators = ["#login", "button:has-text('Login')", "[data-testid='login']"]
for loc in locators:
    try:
        page.locator(loc).click()
        break
    except:
        continue
```

### Day 150 — AI-Based Element Matching
- Use LLM to find element by description when locator fails

### Day 151 — Implementing a Simple Healer
- Wrap Playwright actions with try/except + AI fallback

### Day 152 — Healenium Setup (Java)
- Overview; when to use vs custom

### Day 153 — Visual Regression Testing
- Percy, Applitools, BackstopJS overview
- Practice: set up Percy on 3 pages

### Day 154 — Review

---

## DAYS 155–161 — Flaky Analysis & Root Cause

### Day 155 — Flaky Test Reporting
### Day 156 — Root Cause Analysis Techniques
### Day 157 — Quarantine Strategy
### Day 158 — AI for Flaky Detection
- Use LLM to analyze failure logs
### Day 159 — Building a Flaky Dashboard
### Day 160 — Practice: Analyze 10 flaky tests
### Day 161 — Review

---

## DAYS 162–168 — Mini Project & Assessment

### Day 162–165 — Self-Healing Framework
- Build: fallback locators + AI matching + reporting

### Day 166–167 — Visual Regression Pipeline
### Day 168 — Phase 5 Assessment

**Milestone:** ✅ You can diagnose flaky tests and implement basic self-healing.

---

## 📌 Phase 5 Key Takeaways
- Tests break; design for resilience
- Self-healing = fallback + AI matching + human review
- Visual regression catches UI regressions screenshots miss
- Track flaky rate as a key metric

---
*Next: [Phase 6 — Test Data](phase-6-testdata.md)*
