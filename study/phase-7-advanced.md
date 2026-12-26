# Phase 7 — Advanced AI Testing (Days 197–238)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web/API/mobile.
> **Daily time:** ~2 hrs weekdays, 3 hrs weekends.
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.

---

# 📅 DAY 197 — Contract Testing (Pact) Overview

## 📖 Learn

Contract testing verifies that a consumer and provider agree on the shape/behavior of an interaction (e.g. API request/response). Pact is a common tool: the consumer writes a contract test (expectation), and the provider verifies it against its real implementation.

Benefits: catch breaking API changes before deploy; faster feedback; focused on interfaces rather than full E2E.

Concepts: consumer, provider, pact file, broker, provider states, verification.

## 🧪 Hands-on

1. Read the Pact overview (consumer/provider/broker).
2. Write a simple consumer expectation for `GET /users/1` → `{id, name, email}`.
3. Explain in 5 bullets how you would verify it against a provider (without a full setup).

**Correct result:** you can describe the flow: consumer test → pact file → broker → provider verification → result.

## 🤖 AI Prompt

```
You are a microservices testing mentor. I know basic Java and C# and some manual QA; I'm learning Python/Playwright/pytest.

Explain contract testing with Pact in ~250 words: consumer vs provider, pact file, broker, provider states, and how it differs from E2E API testing. Include a simple flow diagram (ASCII/mermaid). Then give me a small exercise: write a consumer expectation for GET /users/1 returning {id, name, email} and describe how you would verify it against a provider. Give the JSON structure skeleton, not a full implementation.
```

## ✅ Self-check

1. Contract vs E2E? *(Interface agreement vs full system flow)*
2. What is a provider state? *(Setup needed on the provider to satisfy a contract)*
3. Why use a broker? *(Store/share contracts and verification results)*

## 📝 Notes to write

- My contract expectation skeleton:
- Flow summary:
- When I'd use Pact vs not:

---

# 📅 DAY 198 — AI for Contract Analysis

## 📖 Learn

AI can help: summarize contracts/schemas, detect breaking changes (field removed/renamed/type changed), suggest consumer impact, draft contract tests, and review provider verification failures.

Limits: AI can miss subtle compatibility rules (date formats, enums, optional fields) and versioning semantics. Validate against schema tooling and real diffs.

## 🧪 Hands-on

1. Take two versions of a JSON schema (v1/v2) and ask an LLM to list breaking changes and consumer impact.
2. Compare with a manual diff (`jq`, diff, or a schema diff tool).
3. Note any false positives/negatives and how you'd verify.

**Correct result:** breaking changes identified + verification plan.

## 🤖 AI Prompt

```
You are an API contract reviewer. I know basic Java and C# and some manual QA.

Here are two JSON schemas (v1 and v2) for a user API: <paste both>. List all breaking and non-breaking changes, explain consumer impact for each, and suggest a migration/compatibility plan. Then flag anything that schema diff tools might miss and how to verify. Be precise about type changes, optional/required, enums, formats, and versioning.
```

## ✅ Self-check

1. Name 3 breaking changes. *(Removed field, type change, required field added)*
2. Why verify AI analysis? *(Subtle semantics/versioning)*
3. One non-breaking change? *(Adding an optional field)*

## 📝 Notes to write

- My v1/v2 diff:
- Breaking changes:
- Verification plan:

---

# 📅 DAY 199 — Performance Testing Basics (k6 / JMeter)

## 📖 Learn

Performance testing checks behavior under load: throughput, latency, error rate, resource usage.

Key metrics: response time (avg/p95/p99), throughput (RPS), error rate, concurrency, CPU/memory.

Tools: k6 (JS scripts, CLI/cloud), JMeter (GUI/CLI, plans), Gatling (Scala/JS).

Basic concepts: load model (virtual users, arrival rate), stages/ramp-up, thresholds (pass/fail criteria), warm-up, steady state, spike.

## 🧪 Hands-on

1. Install/use k6 (or JMeter if easier).
2. Write a simple k6 script: GET a URL, check status, set thresholds (p95 < 500ms, error rate < 1%).
3. Run a 30s test with 10 VUs; record results.

**Correct result:** summary with latency/throughput/errors; compare against thresholds.

## 🤖 AI Prompt

```
You are a performance testing tutor. I know basic Java and C# and some manual QA; I'm learning QA automation with AI.

Explain performance testing basics in ~250 words: key metrics (p95/p99, throughput, error rate), load models, stages, thresholds, and why warm-up matters. Compare k6 vs JMeter in a small table. Then give me an exercise: write a k6 script for GET /items with 10 VUs for 30s and thresholds p95<500ms and error rate<1%. Provide the script skeleton and how to run it, not a full tutorial.
```

## ✅ Self-check

1. What does p95 mean? *(95% of requests are faster than this)*
2. Why thresholds? *(Objective pass/fail)*
3. Why warm-up? *(Avoid cold-start distortion)*

## 📝 Notes to write

- My k6 script + run summary:
- Threshold results:
- One insight:

---

# 📅 DAY 200 — Load Test Design

## 📖 Learn

Design load tests around user journeys and business goals: what to load (read vs write), how many users, for how long, and what counts as failure.

Consider: data volume, think time, dependencies, rate limits, data cleanup, observability (server metrics), test environment parity.

Avoid testing only a single endpoint; test realistic flows (login → list → detail → checkout) where possible.

## 🧪 Hands-on

1. Write a load test plan for an e-commerce checkout flow: scenario, VUs, duration, ramp-up, think time, success criteria.
2. Identify 3 risks (payment sandbox, data cleanup, rate limits) and mitigations.

**Correct result:** plan with explicit assumptions and success criteria.

## 🤖 AI Prompt

```
You are a performance QA engineer. I know basic Java and C# and some manual QA.

Design a load test plan for an e-commerce checkout flow (login → browse → add to cart → checkout). Include: scenario steps, virtual users, duration, ramp-up, think time, data needs, success criteria (latency/errors/throughput), and 3 risks with mitigations. Also list what you would NOT test and why. Be practical for a web app.
```

## ✅ Self-check

1. Why test a flow, not one endpoint? *(Realistic dependencies/behavior)*
2. What is think time? *(Pause between user actions)*
3. One success criterion? *(p95 < X, error rate < Y)*

## 📝 Notes to write

- My load plan:
- Assumptions:
- Risks/mitigations:

---

# 📅 DAY 201 — AI for Performance Analysis

## 📖 Learn

AI can help interpret k6/JMeter results: identify likely bottlenecks from metrics/time series (DB, CPU, external API), propose experiments, and draft summaries for stakeholders. It cannot replace dashboards/metrics; verify with data.

Good prompts: "Given this k6 summary and server metrics, list 5 likely bottlenecks with evidence and how to confirm."

## 🧪 Hands-on

1. Run a load test; capture summary + a few server metrics (CPU/DB connections if available).
2. Ask an LLM to analyze: top 3 bottlenecks, evidence, confirmation steps.
3. Verify one hypothesis (e.g. DB lock) and document.

**Correct result:** hypotheses + verification + conclusion.

## 🤖 AI Prompt

```
You are a performance analysis coach. I know basic Java and C# and some manual QA.

Here is a k6 summary: <paste summary>. Here are server metrics: <paste CPU/memory/DB metrics if available>. List the top 3 likely bottlenecks, cite the evidence, and give a concrete confirmation step for each. Then propose 2 follow-up experiments. Be explicit about uncertainty and what data would change your conclusion.
```

## ✅ Self-check

1. Why verify AI analysis? *(Correlation ≠ cause; missing data)*
2. Name one bottleneck signal. *(High CPU, DB wait, error spike)*
3. One follow-up experiment? *(Reduce VUs / add index)*

## 📝 Notes to write

- My analysis:
- Confirmed cause:
- Follow-up:

---

# 📅 DAY 202 — Interpreting Load Test Results

## 📖 Learn

Read results holistically: latency distribution (not just avg), throughput vs concurrency, error rate, resource saturation, stability over time. Watch for: coordinated omission, warm-up effects, data growth, rate limits, environment bottlenecks.

Compare runs with the same conditions; record assumptions. A "pass" means thresholds met AND the system is stable (not just fast).

## 🧪 Hands-on

1. Take your previous results and write a 1-page interpretation: what happened, why (hypothesis), what to change, next run.
2. Identify one misleading metric and explain why (e.g. avg latency hiding p99).

**Correct result:** interpretation with evidence and next actions.

## 🤖 AI Prompt

```
You are a performance QA reviewer. I know basic Java and C# and some manual QA.

Here is a load test result: <paste k6 summary / key metrics>. Write a concise interpretation: what the data shows, 3 likely causes, what is misleading (e.g. avg vs p95), and 2 next actions with success criteria. Then ask me 3 clarifying questions about the environment before concluding.
```

## ✅ Self-check

1. Why avoid averages alone? *(Hides tail latency)*
2. What indicates instability? *(Errors/latency rise with load)*
3. One confound? *(Warm-up/data growth)*

## 📝 Notes to write

- My interpretation:
- Misleading metric:
- Next actions:

---

# 📅 DAY 203 — OWASP Top 10 Overview

## 📖 Learn

OWASP Top 10 is an awareness list (not exhaustive) of common web risks: broken access control, cryptographic failures, injection, insecure design, security misconfiguration, vulnerable components, authentication failures, data integrity failures, logging/monitoring failures, SSRF (depending on year).

Focus for QA: understand risks, how tests can reveal them, and when to involve security specialists.

Note: the exact list changes; use the current OWASP version.

## 🧪 Hands-on

1. Read the current OWASP Top 10 summary; list 10 risks with one-line descriptions.
2. For 3 risks, write a basic check you could perform in QA (e.g. access control: user A cannot access user B's resource).
3. Note which require security expertise.

**Correct result:** 10 risks + 3 basic checks + expertise flags.

## 🤖 AI Prompt

```
You are a security awareness coach for QA. I know basic Java and C# and some manual QA; I'm not a security specialist.

Summarize the current OWASP Top 10 in ~250 words: one line per risk. Then give a table: Risk | Basic QA check (non-destructive) | Why it needs security expertise. Include 3 safe, non-destructive checks a QA engineer can do (e.g. access control between two test users). Emphasize authorization and get approval before testing anything outside your scope.
```

## ✅ Self-check

1. Why get approval before security testing? *(Legal/policy; avoid harm)*
2. Name a basic access control check. *(User A cannot read user B's data)*
3. One risk often missed in QA? *(Broken access control / misconfiguration)*

## 📝 Notes to write

- My 10 risks:
- 3 QA checks:
- Expertise flags:

---

# 📅 DAY 204 — Basic Security Testing (Safe & Authorized)

## 📖 Learn

Safe basics (with authorization): authentication checks (locked out, rate limiting), authorization (roles/permissions), input handling (avoid crashing), session/logout behavior, error leakage (stack traces), TLS/headers (basic).

Do NOT run aggressive scans/payloads without approval. Use test accounts and non-production data.

Concepts: least privilege, fail closed, secure defaults, defense in depth.

## 🧪 Hands-on

1. With approval/test accounts: verify logout invalidates session (old token rejected).
2. Verify a standard user cannot access an admin endpoint (expect 403/401).
3. Check that an error response doesn't expose stack traces/paths (inspect response body/status).

**Correct result:** findings documented with evidence; no exploitation beyond checks.

## 🤖 AI Prompt

```
You are a secure QA coach. I know basic Java and C# and some manual QA; I am not a security specialist.

List 6 safe, non-destructive security checks a QA engineer can do in a test/staging environment with authorization (session invalidation on logout, role-based access, no stack traces in errors, basic rate limiting, secure headers, TLS/redirect). For each: how to check, what to record, and what NOT to do. Emphasize scope/approval and avoiding real attacks.
```

## ✅ Self-check

1. Why avoid aggressive payloads? *(Harm/out of scope)*
2. What to record in a security finding? *(Evidence, impact, repro, severity)*
3. One principle? *(Least privilege/fail closed)*

## 📝 Notes to write

- My checks + results:
- Evidence captured:
- Boundaries respected:

---

# 📅 DAY 205 — AI-Assisted Security Scanning

## 📖 Learn

AI can help interpret scanner output, prioritize findings (impact/likelihood), draft remediation guidance, and reduce false positives via context. It cannot substitute for proper tooling/scope/approval.

Use scanners in CI for known patterns (SAST/dependency/secret scanning) with policies; triage findings; track remediation.

## 🧪 Hands-on

1. Run a basic scanner available to you (e.g. dependency/secret scan or a static analyzer) on a small project, if permitted.
2. Paste sanitized findings into an LLM: ask to categorize by severity, explain impact, and suggest fixes.
3. Compare with your own triage; note false positives.

**Correct result:** prioritized findings + remediation + false-positive notes.

## 🤖 AI Prompt

```
You are a security triage assistant. I know basic Java and C# and some manual QA; I am not a security specialist.

Here are sanitized scanner findings: <paste findings, no secrets>. For each: categorize (SAST/dependency/secret/config), severity rationale, impact, and a concrete remediation. Then identify likely false positives and what context would confirm them. Include a prioritized fix order and note that I will verify each finding and follow organizational policy.
```

## ✅ Self-check

1. Why sanitize findings? *(May contain secrets/PII)*
2. Why triage with context? *(False positives/severity depends on exposure)*
3. One follow-up? *(Verify fix in test)*

## 📝 Notes to write

- My sanitized findings:
- Prioritized fixes:
- False positives/verification:

---

# 📅 DAY 206 — Review

## 🧪 Hands-on

Consolidate: contract notes, performance plan/results/analysis, security checks/scan triage. Write a short "Advanced Testing Playbook" with when-to-use guidance and boundaries (approval/scope).

## 🤖 AI Prompt

```
You are a QA review lead. I know basic Java and C# and some manual QA.

Review my notes on: contract testing (Pact), performance testing (design/analysis/interpretation), and security basics (safe checks + AI-assisted triage). Produce: (1) a one-page playbook with when to use each, (2) gaps/incorrect assumptions, and (3) 8 quiz questions with answers. Keep it practical and emphasize scope/approval and verifying AI output.
```

## ✅ Self-check

Can you explain when you'd use contract vs E2E vs performance vs security testing?

## 📝 Notes to write

- Playbook:
- Gaps/fixes:
- Self-assessment:

---

# 📅 DAY 207 — Accessibility Testing (axe-core)

## 📖 Learn

Accessibility (a11y) = usable by people with disabilities. Automated tools (axe-core, Lighthouse) detect some issues (contrast, labels, headings, ARIA). Automated checks catch a subset; manual testing (keyboard, screen reader) is essential.

Key WCAG ideas: perceivable, operable, understandable, robust (POUR). Common issues: missing alt, form labels, keyboard traps, low contrast, invalid ARIA.

## 🧪 Hands-on

1. Install/use axe-core (browser extension or `@axe-core/playwright` if using Playwright).
2. Run an accessibility scan on 3 pages; list violations (rule, impact, nodes).
3. Fix or document 2 issues (or note why not fixable).

**Correct result:** violation list with impact and guidance.

## 🤖 AI Prompt

```
You are an accessibility (a11y) QA coach. I know basic Java and C# and some manual QA.

Explain accessibility testing in ~250 words: what automated tools (axe-core/Lighthouse) catch vs what they miss, WCAG POUR basics, and common issues. Include a table: Issue | Automated detection | Manual check needed. Then give me an exercise: run an axe scan on 3 pages, record violations (rule/impact/nodes), and fix or justify 2. Provide a scan checklist and how to interpret severity.
```

## ✅ Self-check

1. Why manual a11y testing? *(Automated checks are partial)*
2. Name 3 common issues. *(Missing labels, contrast, keyboard)*
3. What is POUR? *(Perceivable/Operable/Understandable/Robust)*

## 📝 Notes to write

- My scan results (3 pages):
- Fixes/justifications:
- Manual checks I'd add:

---

# 📅 DAY 208 — Lighthouse & Accessibility Audits

## 📖 Learn

Lighthouse runs audits (performance, accessibility, best practices, SEO) and gives scores/opportunities. Scores are heuristics; use them as signals, not goals. Accessibility audits include some axe-based checks.

Best practice: run consistently (same conditions), inspect details/evidence, and prioritize impactful issues. Performance is separate but related (perceived quality).

## 🧪 Hands-on

1. Run Lighthouse (Chrome DevTools or CLI) on 2 pages; capture accessibility + performance scores and top opportunities.
2. For 2 accessibility issues, reproduce manually (keyboard/screen reader if possible).
3. Document: score, issues, evidence, action.

**Correct result:** audit report with issues and manual verification for a couple.

## 🤖 AI Prompt

```
You are a web quality coach. I know basic Java and C# and some manual QA.

Explain Lighthouse audits in ~200 words: categories, what scores mean, and why scores are heuristics. Include a table: Category | What it checks | Limitations. Then give me an exercise: run Lighthouse on 2 pages, record accessibility/performance scores and top issues, manually verify 2 accessibility issues, and document evidence + actions. Provide a reporting template, not the full run.
```

## ✅ Self-check

1. Why treat scores as signals? *(Heuristics/conditions)*
2. One limitation? *(Lab data vs real user behavior)*
3. One manual a11y check? *(Keyboard navigation)*

## 📝 Notes to write

- My audit summary:
- Manual verification:
- Actions:

---

# 📅 DAY 209 — AI for Accessibility & UX Issues

## 📖 Learn

AI can help: describe screenshots/accessibility issues, suggest fixes (labels, ARIA, contrast), draft manual test scripts, and summarize audit results. It can hallucinate specifics (DOM/ARIA correctness) — verify in browser/DevTools and with assistive tech.

Use AI to accelerate triage and remediation guidance; you validate.

## 🧪 Hands-on

1. Provide sanitized screenshots/DOM snippets (no PII) to an LLM: ask for likely a11y issues, suggested fixes, and a keyboard test plan.
2. Verify each suggestion in DevTools/axe; note false positives.
3. Update your a11y checklist.

**Correct result:** validated suggestions + updated checklist.

## 🤖 AI Prompt

```
You are an accessibility assistant. I know basic Java and C# and some manual QA.

Here are sanitized screenshots/DOM snippets (no PII): <paste/describe>. List likely accessibility issues with WCAG references, suggest concrete fixes (HTML/ARIA/CSS), and give a keyboard/screen-reader test plan for the affected flows. Be clear about uncertainty and tell me what to verify in DevTools/axe. Do not invent DOM details.
```

## ✅ Self-check

1. Why verify AI suggestions? *(Hallucination/DOM mismatch)*
2. One fix example? *(Label for input, alt text, contrast)*
3. One manual check? *(Keyboard-only navigation)*

## 📝 Notes to write

- My issues/fixes:
- Verified vs not:
- Checklist updates:

---

# 📅 DAY 210 — Accessibility & UX Practice (1 of 3): Automated Scans

## 🧪 Hands-on

1. Run axe-core (or the Playwright integration) on 5 pages of your target app.
2. Compile findings: page, rule, impact, element/selector, suggested fix.
3. Rank by impact (critical/serious/moderate/minor) and note which need manual confirmation.

**Deliverable:** `a11y-findings.csv` or table with columns: Page | Rule | Impact | Element | Suggested fix | Needs manual check.

## 🤖 AI Prompt

```
You are an accessibility QA coach. I know basic Java and C# and some manual QA.

Here are my axe scan results (sanitized): <paste>. For each: explain the WCAG criterion, why it matters to users, a concrete fix (HTML/ARIA/CSS), and whether manual confirmation is needed. Then suggest a ranking by impact and a quick way to batch-fix the top issues. Do not invent DOM details; work only from what I provide.
```

## ✅ Self-check

1. Why rank by impact? *(Fix what affects most users first)*
2. Which violations need manual checks? *(Keyboard/focus/screen reader behavior)*
3. One a11y rule you can check automatically? *(Form labels, contrast, alt text)*

## 📝 Notes to write

- My findings count by impact:
- Top 5 fixes:
- Manual checks needed:

---

# 📅 DAY 211 — Accessibility & UX Practice (2 of 3): Manual Checks

## 🧪 Hands-on

Manual checks (no tools required beyond a keyboard/browser):
1. Keyboard-only flow: tab through a form/page; check focus visibility and logical order.
2. Forms: every input has a label; error messages are associated and announced.
3. Zoom/resize: 200% zoom and narrow viewport; check no content loss.
4. If available: screen reader pass on one flow (labels/roles/errors).

**Deliverable:** `manual-checks.md` with steps, results, evidence (notes/screenshots), and severity.

## 🤖 AI Prompt

```
You are an accessibility testing assistant. I know basic Java and C# and some manual QA.

Create a manual accessibility test checklist for a web app (keyboard-only navigation, form labels/errors, focus visibility, zoom/resize, screen reader basics). Include: step, expected result, how to record evidence, and severity guidance. Then give me 3 tricky cases where automated tools miss issues and how to detect them manually.
```

## ✅ Self-check

1. Why keyboard testing? *(Many users cannot use a mouse)*
2. What makes an error message accessible? *(Associated with field, announced, actionable)*
3. One zoom/resize check? *(Content not lost at 200%)*

## 📝 Notes to write

- Manual results (pass/fail per check):
- Issues found:
- Evidence locations:

---

# 📅 DAY 212 — Accessibility & UX Practice (3 of 3): AI Triage + Report

## 🧪 Hands-on

1. Triage findings (automated + manual): prioritize by user impact/effort.
2. Use an LLM to draft remediation guidance for the top 10 (verify each).
3. Produce `a11y-report.md`: scope, method, findings, manual evidence, priorities, actions, owners/dates.

**Deliverable:** report + updated checklist + a repeatable a11y checklist for the team.

## 🤖 AI Prompt

```
You are an accessibility QA reviewer. I know basic Java and C# and some manual QA.

Here is my a11y findings list (sanitized): <paste>. For each: severity/impact, suggested fix, and a quick manual verification step. Then propose a prioritized plan (top 5) and a repeatable a11y checklist for a web app (automated + manual). Flag anything that looks like a false positive or needs manual confirmation.
```

## ✅ Self-check

1. Why separate automated and manual findings? *(Different reliability/actions)*
2. What makes a report actionable? *(Owner, priority, evidence, next step)*
3. One follow-up after fixes? *(Re-scan + re-run manual checks)*

## 📝 Notes to write

- Top 5 priorities + owners:
- Report link:
- Follow-up plan:

---

# 📅 DAY 213 — Review (Contract/Performance/Security/A11y) + Decision Guide

## 🧪 Hands-on

Re-read Days 197–212; fix gaps. Build a one-page "Advanced Testing Decision Guide": contract vs E2E vs performance vs security vs accessibility — when to use, who owns it, what evidence you need.

## 🤖 AI Prompt

```
You are a QA lead. I know basic Java and C# and some manual QA.

Review my notes on contract, performance, security, and accessibility testing. Produce: (1) a one-page decision guide (when to use each, owner, evidence), (2) gaps/incorrect assumptions, and (3) 6 quiz questions with answers. Emphasize scope/approval for security and verifying AI output.
```

## ✅ Self-check

1. When would you choose contract testing over E2E? *(Fast interface feedback, many consumers)*
2. One security boundary? *(Authorized, non-destructive, test data)*
3. One a11y boundary? *(Automated + manual; scores are signals)*

## 📝 Notes to write

- Decision guide:
- Gaps/fixes:
- Self-assessment:

---

# 📅 DAY 214 — Practice / Deepen Weak Areas (Days 197–212)

## 🧪 Hands-on

1. Pick your 3 weakest topics from Days 197–212.
2. Do a 45–60 min exercise on each (e.g. draft a pact expectation; write a k6 script + thresholds; design 3 safe security checks; run axe on one page).
3. Write a short "what I learned / what I'd do differently" note per topic.

## 🤖 AI Prompt

```
You are a QA tutor. I know basic Java and C# and some manual QA.

My weak areas are: <list 3 topics from 197–212>. For each: give a 30–45 minute hands-on exercise with acceptance criteria, a common mistake to avoid, and 3 check questions with answers. Keep exercises practical and safe (no destructive security testing; use test/staging data).
```

## ✅ Self-check

Can you now explain each weak topic without notes?

## 📝 Notes to write

- Exercises done + results:
- Improvements:
- Remaining gaps:

---

# 📅 DAY 215 — Assessment (Part 1): Contract, Performance, Security

## 🧪 Hands-on

Self-quiz (10–12 questions) covering Days 197–205: Pact flow, breaking changes, k6 metrics/thresholds, load design, AI analysis limits, OWASP Top 10, safe security checks, scanner triage.
Score: <70% revisit; 70–85% okay; >85% solid.

## 🤖 AI Prompt

```
You are an examiner for contract/performance/security testing. Ask me 12 questions one at a time (mix of multiple-choice and short answer) on Pact basics, breaking schema changes, k6 metrics/thresholds, load test design, AI analysis limits, OWASP Top 10, safe authorized security checks, and AI-assisted scanner triage. Give brief feedback after each; at the end give a score and a focused review list. Start with question 1.
```

## ✅ Self-check

Which questions did you miss, and why?

## 📝 Notes to write

- Score + missed topics:
- Review actions:
- Confidence (1–5):

---

# 📅 DAY 216 — Assessment (Part 1) Completion + Gap Remediation Plan

## 🧪 Hands-on

1. Re-study missed topics using official docs.
2. Write a one-page "gap remediation plan": topic | what I don't get | exercise | due date.
3. Re-test 2 of the missed topics later in the week.

## 🤖 AI Prompt

```
You are a QA study coach. I know basic Java and C# and some manual QA.

Here are the questions I missed on contract/performance/security: <paste questions/answers>. For each: explain the core idea simply (with a Java/C# analogy where helpful), give a 20-minute exercise, and a check question. Then produce a 3-day remediation plan (what to do each day) and a 5-question re-test with answers at the end.
```

## ✅ Self-check

Can you explain each missed concept in one sentence?

## 📝 Notes to write

- Remediation plan:
- Re-test results:
- Confidence change:

---

# 📅 DAY 217 — Advanced Mobile Testing

## 📖 Learn

Advanced mobile: device/orientation/calendar/locale/network conditions, interrupts (calls/notifications), updates/upgrades, offline/poor network, gesture complexities, app lifecycle (background/foreground), deep links, permissions.

Focus on risk-based coverage; don't try to cover everything manually.

## 🧪 Hands-on

1. List 10 advanced mobile test scenarios for a sample app (offline, low network, orientation, locale, notification, background/foreground, upgrade, deep link, permission denial, multi-device).
2. Pick 5; write test case outlines.

## 🤖 AI Prompt

```
You are a mobile QA coach. I know basic Java and C# and some manual QA; I'm learning Appium.

List 10 advanced mobile test scenarios for a typical e-commerce app (offline/poor network, orientation, locale, notifications, background/foreground, app upgrade, deep link, permission denial, time zone, device rotation). Include a table: Scenario | What to verify | Risk/Why it matters. Then pick 5 and outline test cases. Keep it practical.
```

## ✅ Self-check

1. Name 2 advanced mobile scenarios. *(Offline, background/foreground)*
2. Why risk-based? *(Device/OS matrix is huge)*
3. One interrupt test? *(Notification during checkout)*

## 📝 Notes to write

- My 10 scenarios:
- 5 outlines:
- Risk notes:

---

# 📅 DAY 218 — Device Farm CI Integration

## 📖 Learn

Device farms (BrowserStack/Sauce Labs/Firebase Test Lab) run tests on real/remote devices. CI integration: configure capabilities/URL, secrets for auth, parallel runs, artifacts (logs/videos/screenshots), and selective suites to control cost.

Key: consistent test data, stable waits (avoid sleeps), and filtering for smoke vs full regression.

## 🧪 Hands-on

1. Sign up for a free trial/tier if available; configure one test to run on a real device/emulator.
2. Run via CLI/CI (or manually) and capture artifacts.
3. Document config and cost/time considerations.

**Correct result:** one test runs on a remote device with artifacts.

## 🤖 AI Prompt

```
You are a mobile DevOps coach. I know basic Java and C# and some manual QA.

Explain integrating Appium tests with a device farm in ~250 words: capabilities/secrets, selecting devices, parallel runs, artifacts, and cost control. Include a table: Consideration | Why it matters | Best practice. Then give me an exercise: run one Appium test on a device farm via CI/CLI, capture logs/video/screenshots, and document how to filter to smoke tests only. Provide config skeleton and commands, not a full setup.
```

## ✅ Self-check

1. Why filter suites on device farms? *(Cost/time)*
2. What artifacts matter? *(Logs/video/screenshots)*
3. One flakiness precaution? *(Avoid fixed sleeps)*

## 📝 Notes to write

- My run + artifacts:
- Config notes:
- Cost controls:

---

# 📅 DAY 219 — Mobile Review

## 🧪 Hands-on

Review mobile notes; update your mobile test plan; list gaps (iOS coverage, device matrix, data setup). Identify what you'd automate first in a real project.

## 🤖 AI Prompt

```
You are a mobile QA lead. I know basic Java and C# and some manual QA.

Review my mobile notes (advanced scenarios, device farm integration) for coverage gaps, flakiness risks, data setup issues, and CI cost concerns. Give a table: Gap | Risk | Recommended action. Then give 6 quiz questions on mobile testing with answers.
```

## ✅ Self-check

Can you describe a device-farm run and its artifacts end-to-end?

## 📝 Notes to write

- Gaps/fixes:
- Updated plan:
- Score:

---

# 📅 DAY 220 — What is an AI Agent?

## 📖 Learn

An AI agent = LLM + goals + tools + loops (plan/act/observe). It can call APIs/tools, use memory/state, and iterate. In QA, agents can explore apps, generate test ideas, analyze failures, or orchestrate runs.

Key risks: non-determinism, cost, security (tool permissions), and the need for guardrails/limits. Agents propose; humans approve high-impact actions.

## 🧪 Hands-on

1. Write a one-page agent design: goal, tools (e.g. Playwright, browser, logs), inputs/outputs, stop conditions, human approval points.
2. List 3 risks and mitigations (scope limits, read-only tools, rate limits, logging).

## 🤖 AI Prompt

```
You are an AI/QA architect. I know basic Java and C# and some manual QA; I'm learning QA automation with AI.

Explain what an AI agent is in ~200 words: LLM + goal + tools + loop. Include a simple diagram (ASCII/mermaid). Then design a QA exploration agent for a web app: goal, allowed tools, inputs/outputs, stop conditions, human approval points, and 3 risks with mitigations. Emphasize read-only tools and guardrails.
```

## ✅ Self-check

1. What 4 components make an agent? *(LLM, goal, tools, loop/state)*
2. Why guardrails? *(Safety/cost/security)*
3. One approval point? *(Destructive actions)*

## 📝 Notes to write

- My agent design:
- Risks/mitigations:
- Guardrails:

---

# 📅 DAY 221 — Planning, Tool Use, Loops

## 📖 Learn

Patterns: ReAct (Reason + Act + Observe), planning (decompose goal), reflection (review results). Tool use: define clear schemas, validate results, handle errors, limit steps/iterations. Loops need termination and budget limits.

## 🧪 Hands-on

1. Write pseudo-code for "explore 3 pages and record issues": plan → act (navigate/extract) → observe (collect) → decide → stop condition.
2. List failure handling (timeout, missing element, rate limit) and max steps.

## 🤖 AI Prompt

```
You are an AI agent designer for QA. I know basic Java and C# and some manual QA.

Explain ReAct/planning/reflection in ~200 words. Then give pseudocode for a QA exploration agent that visits 3 pages, records issues, and stops after N steps or when done. Include error handling (timeout/missing element/rate limit), max-step budget, and a structured output format (JSON) for findings. Do not write production code.
```

## ✅ Self-check

1. What does ReAct stand for/do? *(Reason+Act+Observe loop)*
2. Why max steps? *(Cost/termination)*
3. Output format why JSON? *(Parseable/consistent)*

## 📝 Notes to write

- My pseudocode:
- Error handling:
- Output schema:

---

# 📅 DAY 222 — Build a Test Exploration Agent (LLM + Playwright)

## 📖 Learn

Minimal architecture: LLM plans next action; Playwright executes; results/observations returned to LLM; loop collects issues. Start narrow: 1 app, read-only, limited pages, no form submissions that mutate data.

Safety: allowlist URLs, read-only, timeouts, sanitized screenshots, no credentials in prompts.

## 🧪 Hands-on

1. Create a script that takes a URL, uses Playwright to load a page, extracts text/links, and asks an LLM to suggest "what to check next" (or a simple heuristic if no API key).
2. Log findings (structured JSON) with page/element/issue suggestion.
3. Run on a demo site; cap steps (e.g. 5).

**Correct result:** JSON findings; no destructive actions; capped steps.

## 🤖 AI Prompt

```
You are a coding mentor for an AI QA agent. I know basic Java and C# and some manual QA; I'm learning Python/Playwright.

Design a read-only exploration agent: LLM suggests next checks, Playwright executes, observations feed back, max 5 steps, allowlisted URL, no mutations. Provide: the architecture diagram (mermaid), the state/loop pseudocode, the JSON output schema for findings, and a code skeleton for the Playwright step (not the full implementation). Include safety rules and error handling.
```

## ✅ Self-check

1. Why read-only first? *(Safety/data integrity)*
2. Why cap steps? *(Cost/termination)*
3. What to log? *(Page/action/observation/finding)*

## 📝 Notes to write

- My architecture:
- Skeleton code:
- Safety rules:

---

# 📅 DAY 223 — Agent Architectures (ReAct)

## 📖 Learn

ReAct: Thought → Action (tool call) → Observation, repeat. Variants: plan-then-execute, tool-calling with function schemas, reflection. Trade-offs: more steps = more cost/latency; simpler flows = easier debugging.

## 🧪 Hands-on

1. Sketch a ReAct trace for one exploration: Thought/Action/Observation lines.
2. Identify where errors could derail the loop and how to recover.

## 🤖 AI Prompt

```
You are an AI agent architect. I know basic Java and C# and some manual QA.

Explain ReAct and a plan-then-execute alternative in ~200 words, with a table: Pattern | Pros | Cons | Best for. Then show a sample ReAct trace for a QA exploration (Thought/Action/Observation) and list 3 failure modes with recovery strategies. Keep it conceptual, no code.
```

## ✅ Self-check

1. Why can loops get expensive? *(Many LLM/tool calls)*
2. One failure mode? *(Loop/invalid action)*
3. Recovery idea? *(Constraint/stop condition/fallback)*

## 📝 Notes to write

- My comparison:
- Sample trace:
- Failure modes:

---

# 📅 DAY 224 — LangChain Basics

## 📖 Learn

LangChain provides abstractions for LLM apps: models, prompts, chains, memory, retrievers, tool integration. Concepts vary by version; check current docs. Focus on ideas: compose steps, manage prompts, connect tools.

## 🧪 Hands-on

1. Install/langchain (if permitted) or use docs; write a minimal chain: prompt → model → parse output.
2. Replace one step with a tool/Playwright call conceptually; document.

**Correct result:** a minimal working example or a clear design if not installing.

## 🤖 AI Prompt

```
You are an LLM framework tutor. I know basic Java and C# and some manual QA; I'm learning AI automation with Python.

Explain LangChain concepts in ~200 words: models, prompts, chains, memory, retrieval, tools. Include a table: Concept | Purpose | When to use. Then give me a minimal example design: prompt → model → structured output, plus where a Playwright tool could fit. Provide a skeleton (imports/steps) and note version differences.
```

## ✅ Self-check

1. What is a chain? *(Composed sequence of steps)*
2. Why tools? *(Action beyond text)*
3. Why be version-aware? *(APIs change)*

## 📝 Notes to write

- My minimal design:
- Tool placement:
- Version note:

---

# 📅 DAY 225 — LangGraph Basics

## 📖 Learn

LangGraph: graph-based orchestration (nodes/states/edges) for multi-step/agent workflows. Useful for explicit state, branching, cycles, persistence. Concepts: state, nodes, edges, checkpoints (varies).

## 🧪 Hands-on

1. Sketch a graph for exploration: navigate → extract → decide → record → (loop/exit).
2. Identify state fields and exit conditions.

## 🤖 AI Prompt

```
You are an AI workflow tutor. I know basic Java and C# and some manual QA.

Explain LangGraph-style graph orchestration in ~200 words: state, nodes, edges, cycles, and why it helps complex QA flows. Include a simple mermaid diagram for an exploration workflow. Then define the state schema and nodes/edges for "explore up to 5 pages and record issues", including exit conditions and error handling. No full code.
```

## ✅ Self-check

1. Why graphs for complex flows? *(Explicit state/control)*
2. What is state? *(Shared data across steps)*
3. One exit condition? *(Max steps/no new links)*

## 📝 Notes to write

- My mermaid:
- State schema:
- Exit conditions:

---

# 📅 DAY 226 — CrewAI Multi-Agent

## 📖 Learn

Multi-agent: multiple specialized agents (e.g. planner, tester, reviewer) collaborate via messages/tasks. Benefits: role separation/parallelism; risks: coordination cost, inconsistent outputs, hard debugging.

## 🧪 Hands-on

1. Design a 3-agent QA workflow: Planner (test ideas), Executor (run/check), Reviewer (validate findings).
2. Define inputs/outputs and handoffs; note where human review is needed.

## 🤖 AI Prompt

```
You are a multi-agent systems coach. I know basic Java and C# and some manual QA.

Explain multi-agent QA workflows in ~200 words: roles, handoffs, coordination. Include a table: Agent | Role | Input | Output | Human checkpoint. Then design a 3-agent workflow (planner/executor/reviewer) for web app exploration, with stop conditions and where a human must approve. No code.
```

## ✅ Self-check

1. Why multi-agent? *(Specialization/coordination)*
2. One risk? *(Cost/inconsistency)*
3. Human checkpoint example? *(Accepting findings)*

## 📝 Notes to write

- My agent roles:
- Handoffs:
- Human checkpoints:

---

# 📅 DAY 227 — MCP (Model Context Protocol) Concept

## 📖 Learn

MCP is a protocol/standard for connecting AI apps to tools/data providers (conceptually like a standardized interface). It enables tools/resources to be exposed and consumed by assistants. Focus on the idea: standardized tool discovery/calls, permissions, and integrations.

## 🧪 Hands-on

1. Read/overview MCP concepts (client/server, tools/resources/prompts if available).
2. Map your QA tools (Playwright, API runner, test runner) to potential MCP tools: name, inputs, outputs, permissions.

## 🤖 AI Prompt

```
You are an AI integration tutor. I know basic Java and C# and some manual QA.

Explain MCP (Model Context Protocol) conceptually in ~200 words: client/server, tools/resources, and why standardization helps. Include a table: QA tool | Potential MCP tool | Inputs | Outputs | Permissions/security. Then list 3 risks to manage (scope/permissions/data exposure) and best practices. No code.
```

## ✅ Self-check

1. What problem does MCP solve? *(Standard AI-tool integration)*
2. One permission concern? *(Tool scope/side effects)*
3. Why map QA tools? *(Design safe integrations)*

## 📝 Notes to write

- My MCP mapping:
- Risks:
- Best practices:

---

# 📅 DAY 228 — Build the Agent (1 of 4): Design + Guardrails

## 🧪 Hands-on

1. Finalize the agent design: scope (app/URL allowlist), goal, tools (Playwright read-only), state, output schema.
2. Define guardrails: max steps, max pages, no mutations, no credentials in prompts, sanitized artifacts, timeouts.
3. Write a README draft with stop conditions and human approval points.

**Deliverable:** `agent-design.md` with scope/tools/guardrails/output schema.

## 🤖 AI Prompt

```
You are an AI agent architect reviewing a design. I know basic Java and C# and some manual QA; I'm learning Python/Playwright.

Here is my read-only exploration agent design draft: <paste>. Check it for: scope creep, missing guardrails (max steps, allowlist, no mutations, timeouts), output schema clarity, failure handling, and safety (no credentials in prompts). Give a table: Issue | Risk | Fix. Then list what a reviewer would ask before I start coding.
```

## ✅ Self-check

1. Why an allowlist? *(Prevent access to unintended systems)*
2. Why no credentials in prompts? *(Exposure risk in logs/history)*
3. One stop condition? *(Max steps/no new links)*

## 📝 Notes to write

- Design decisions:
- Guardrails implemented:
- Open questions:

---

# 📅 DAY 229 — Build the Agent (2 of 4): Implement Tools + Loop

## 🧪 Hands-on

1. Implement the loop: fetch page → extract links/text → choose next action → repeat until max steps or exit.
2. Return JSON findings (page, action, observation, suggested issue, confidence).
3. Handle errors (timeout, missing element, navigation failure) without crashing.

**Deliverable:** working script with `--max-steps` and JSON output.

## 🤖 AI Prompt

```
You are a coding mentor for a read-only QA exploration agent. I know basic Java and C# and some manual QA; I'm learning Python/Playwright.

Here is my design: <paste design summary>. Help me implement the core loop and tool call (Playwright) with: structured JSON output, max-steps enforcement, error handling (timeout/missing element/nav failure), and logging. Provide a code skeleton with function signatures and the JSON schema; do not write the full production code. Include safety checks (allowlist, no mutations).
```

## ✅ Self-check

1. Where can the loop hang? *(Slow pages/infinite links)*
2. Why structured output? *(Parseable/easy to review)*
3. One safety check in code? *(URL allowlist before navigation)*

## 📝 Notes to write

- What works:
- Errors handled:
- Next gaps:

---

# 📅 DAY 230 — Build the Agent (3 of 4): Logging, Artifacts, Reliability

## 🧪 Hands-on

1. Add structured logs (steps, actions, observations, timings) and sanitized artifacts (screenshots without PII if possible).
2. Add a retry/backoff for transient failures; cap retries.
3. Add a summary (findings count, steps used, errors) and exit codes for CI.

**Deliverable:** updated script + sample log/summary + notes on reliability.

## 🤖 AI Prompt

```
You are a reliability reviewer for an AI QA agent. I know basic Java and C# and some manual QA; I'm learning Python/Playwright.

Here is my agent implementation status: <paste details/logs>. Suggest improvements for: logging, sanitized artifacts, retries/backoff, transient failure handling, summary/exit codes, and cost control (model choice/token limits). Give a table: Issue | Risk | Recommended change. Then list 5 test cases to prove reliability (timeout, dead link, rate limit, max steps, navigation failure).
```

## ✅ Self-check

1. Why cap retries? *(Avoid amplifying load/cost)*
2. Why sanitized artifacts? *(PII/secrets exposure)*
3. Why exit codes? *(CI automation)*

## 📝 Notes to write

- Reliability changes:
- Test cases run:
- Remaining risks:

---

# 📅 DAY 231 — Build the Agent (4 of 4): Test, Evaluate, Document

## 🧪 Hands-on

1. Run on a demo site with a fixed scenario; capture findings.
2. Evaluate: usefulness (were findings actionable?), correctness (false positives), cost/time (tokens/steps), stability (run twice).
3. Document limitations and next improvements; update README.

**Deliverable:** evaluation note + updated README + example output.

## 🤖 AI Prompt

```
You are an evaluation coach for an AI QA agent. I know basic Java and C# and some manual QA; I'm learning Python/Playwright.

Here is my agent run summary: <paste findings/steps/timings/errors>. Help me evaluate: usefulness, correctness (false positives), cost/time, stability across runs. Propose a simple scoring rubric and 3 concrete improvements. Then suggest what to document in a README (limitations, guardrails, how to run) and what NOT to claim (e.g. "finds all bugs").
```

## ✅ Self-check

1. Why run twice? *(Stability/reproducibility)*
2. Why avoid overclaiming? *(Agents find suggestions, not guaranteed bugs)*
3. One metric? *(Findings per run / false positive rate)*

## 📝 Notes to write

- Evaluation scores:
- Improvements:
- README updates:

---

# 📅 DAY 232 — Agent Review + Agent QA Playbook

## 🧪 Hands-on

Review the agent: safety, guardrails, cost/latency, output quality, reproducibility. Write a one-page "Agent QA Playbook": use cases, guardrails, evaluation metrics, when NOT to use an agent vs scripted tests.

## 🤖 AI Prompt

```
You are a QA/AI review lead. I know basic Java and C# and some manual QA; I'm learning AI automation with AI.

Review my read-only exploration agent (design, implementation status, logs, evaluation) for safety, guardrails, cost/latency, output quality, and reproducibility. Give a table: Issue | Severity | Why | Fix. Then produce a one-page Agent QA Playbook (use cases, guardrails, metrics, limits) and 6 quiz questions with answers.
```

## ✅ Self-check

1. When is an agent worth it vs scripted tests? *(Exploratory/unknown territory vs stable known flows)*
2. One metric to track? *(False positive rate/cost per run)*
3. One hard limit? *(Max steps/no mutations)*

## 📝 Notes to write

- Playbook:
- Issues/fixes:
- Scripted vs agent guidance:

---

# 📅 DAY 233 — Computer Vision for Visual Testing

## 📖 Learn

CV/visual testing compares screenshots/regions to detect visual changes. Approaches: pixel diff, structural similarity (SSIM), perceptual hashing, AI-assisted semantic comparison. Challenges: anti-aliasing, fonts, animations, dynamic content, device differences.

## 🧪 Hands-on

1. Take 2 screenshots of the same page (stable conditions) and a slightly changed page; compare with a tool/approach (or manual diff).
2. Note false positives/negatives and how you'd stabilize (freeze animations, deterministic data, wait for load).

## 🤖 AI Prompt

```
You are a visual testing coach. I know basic Java and C# and some manual QA; I'm learning Playwright.

Explain visual testing and computer-vision approaches in ~250 words: pixel diff, SSIM/perceptual metrics, AI-assisted comparison. Include a table: Approach | Strengths | Weaknesses. Then give me an exercise: compare two screenshots (same vs slightly changed page) and document false positives/negatives and stabilization techniques. Provide a checklist for stable visual tests, not full code.
```

## ✅ Self-check

1. Why do visual tests flake? *(Dynamic content/animation/fonts)*
2. One stabilization technique? *(Freeze animations/static data)*
3. What is a false positive? *(Change detected but not meaningful)*

## 📝 Notes to write

- My comparison:
- False positives/negatives:
- Stabilization checklist:

---

# 📅 DAY 234 — Visual Diffing with AI

## 📖 Learn

AI can help triage diffs: classify changes (text/layout/color), ignore noise, highlight regions, suggest severity. It needs context (intended changes) and should not override pixel-level facts. Use as a triage layer, not the sole judge.

## 🧪 Hands-on

1. Provide a visual diff description/screenshots (sanitized) to an LLM: ask for likely cause, regions, severity, and what to verify.
2. Verify with tools/manual; update baseline policy.

## 🤖 AI Prompt

```
You are a visual testing triage assistant. I know basic Java and C# and some manual QA.

Here is a visual diff description (or sanitized screenshots): <paste/describe>. Classify likely change types (text/layout/color/content), suggest probable causes, severity, and exactly what a human should verify. Then propose a baseline update policy (when to update vs investigate). Be explicit that you are hypothesizing and that pixel evidence is authoritative.
```

## ✅ Self-check

1. Why not auto-accept AI visual fixes? *(Can miss intent/accessibility)*
2. One triage output? *(Region/cause/severity)*
3. Baseline policy idea? *(Update only with approval/context)*

## 📝 Notes to write

- My triage:
- Verification:
- Baseline policy:

---

# 📅 DAY 235 — Cross-Browser/Visual AI Analysis

## 📖 Learn

Cross-browser/device visual differences stem from engines, fonts, zoom, DPI, OS. AI can help compare results across runs/environments and highlight consistent vs environment-specific issues.

## 🧪 Hands-on

1. Run a small visual check on 2 browsers (if available) for the same page; note differences.
2. Ask an LLM to help classify differences (engine/font/layout) and suggest checks.

## 🤖 AI Prompt

```
You are a visual QA analyst. I know basic Java and C# and some manual QA.

Here are visual results from 2 browsers/environments for the same page: <paste differences/describe>. Help classify likely causes (engine/fonts/zoom/DPI/layout) and propose a matrix of what to test and how to stabilize. Then suggest how to distinguish environment-specific issues from real bugs. Be explicit about uncertainty.
```

## ✅ Self-check

1. Why cross-browser visual differences? *(Rendering/fonts/OS)*
2. How to isolate environment issues? *(Same data/stability, compare baselines)*
3. One stabilization step? *(Fixed viewport/zoom)*

## 📝 Notes to write

- My cross-browser notes:
- Classification:
- Stabilization:

---

# 📅 DAY 236 — Visual Regression Workflow Build

## 🧪 Hands-on

Build a small workflow: stable captures (fixed viewport/theme/data, wait for network idle) → diff → triage output → baseline update policy (manual approval). Document steps and failure handling.

**Deliverable:** `visual-workflow.md` + sample diff/triage output.

## 🤖 AI Prompt

```
You are a visual testing lead. I know basic Java and C# and some manual QA; I'm learning Playwright.

Help me design a small visual regression workflow: stable capture rules, diff/triage, baseline update policy (manual approval), and CI integration considerations. Include a mermaid flowchart and a table: Step | Purpose | Failure handling. Then list 5 common flaky causes and how to prevent them. No full code.
```

## ✅ Self-check

1. Why stable captures? *(Noise reduction)*
2. Who approves baselines? *(Human, with context)*
3. One flaky cause? *(Animations/dynamic content)*

## 📝 Notes to write

- Workflow steps:
- Failure handling:
- Baseline policy:

---

# 📅 DAY 237 — AI Triage Prompt + Baseline Update Policy

## 🧪 Hands-on

1. Write a reusable AI triage prompt (diff description + context → classification/cause/severity/verify steps).
2. Define a baseline update policy: when to update (approved change) vs investigate (unexpected).
3. Test the prompt on 2 diffs (one intended, one unintended).

## 🤖 AI Prompt

```
You are a visual QA triage assistant. I know basic Java and C# and some manual QA.

Create a reusable AI triage prompt template for visual diffs: inputs (diff description/screenshots, intended-change context), outputs (change type, likely cause, region, severity, human verify steps), and constraints (be explicit about uncertainty; pixel evidence is authoritative). Then propose a baseline update policy (approve/update vs investigate) with examples for intended vs unintended changes.
```

## ✅ Self-check

1. Why include "intended change" context? *(Avoid false alarms)*
2. Why human approval for baselines? *(Intent/accessibility/UX)*
3. One triage field? *(Region/cause/severity/verify)*

## 📝 Notes to write

- Prompt template:
- Policy:
- Test results:

---

# 📅 DAY 238 — Visual Review + Limitations + Phase 7 Wrap-Up

## 🧪 Hands-on

1. Review your visual work: stability, false positives/negatives, cost/effort, triage quality.
2. Write a short "Visual Testing Limitations & When Not To Use It" note.
3. Phase 7 wrap-up: list what you built across Days 197–238 (contract, performance, security, a11y, mobile, agents, visual), evidence, and lessons learned.

**Deliverable:** `phase7-wrapup.md` with portfolio summary + limitations + next steps.

## 🤖 AI Prompt

```
You are a QA review lead. I know basic Java and C# and some manual QA; I'm learning QA automation with AI.

Review my visual testing work (workflow, triage prompt, baseline policy, run notes) for stability, false positives/negatives, cost/effort, and clear ownership. Then: (1) summarize what I built across Days 197–238 (contract/performance/security/a11y/mobile/agents/visual) with evidence and lessons, (2) list limitations and when not to use visual/agent automation, and (3) suggest 3 next steps for Phase 8. Be concise and practical.
```

## ✅ Self-check

1. One visual limitation? *(Dynamic content/animation)*
2. One agent limitation? *(Cost/non-determinism)*
3. One next step? *(CI integration/portfolio)*

## 📝 Notes to write

- Wrap-up summary:
- Limitations:
- Next steps:

---

## 📌 Phase 7 Key Takeaways

- Contract testing catches interface changes early; verify with tools/diffs
- Performance: design realistic flows, use thresholds, interpret holistically (p95/p99, not just avg)
- Security: safe/non-destructive checks with approval; triage with context; verify fixes
- Accessibility: automated + manual; scores are signals
- Mobile: risk-based matrix; device farms cost/time; avoid flakes
- Agents: LLM+tools+loop; guardrails, budgets, human approval; evaluate usefulness/cost
- MCP: standardized AI-tool integration; manage permissions/data exposure
- Visual/CV: stabilize, triage with AI, human acceptance; baseline policy

---
*Next: [Phase 8 — CI/CD & Scaling](../phase-8-cicd.md)*
