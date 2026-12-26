# Phase 6 AI Prompts (Days 169–196)

Each prompt is copy-paste ready. Replace `<placeholders>`.

---

## Day 169 — Test Data Management Fundamentals

```
You are a QA data manager mentoring a manual QA engineer with basic Java/C# who is learning automation with Python.

Explain test data management concepts in ~200 words: coverage, isolation, reproducibility, privacy, and lifecycle (setup/use/teardown). Give a small table: Approach (static/dynamic/managed) | Pros | Cons | When to use. Then give me a concrete exercise: create a 10-row users.csv (include 2 invalid emails and boundary ages) and a Python script that reads it and prints total, valid emails, and age range. Provide the expected output, but not the full script.
```

## Day 170 — Synthetic Data with Faker

```
You are a QA automation tutor. I know basic Java/C# and some manual QA; I'm learning Python and test data generation.

Explain Faker in ~200 words: what it generates, why seeding matters for reproducibility, and 3 pitfalls (duplicates, unrealistic values, locale differences). Include a short Python example that generates 20 users with unique emails. Then give me a hands-on exercise: generate 20 users to CSV with Faker, run twice with the same seed, and verify the files are identical. Tell me exactly what to check and what a failure looks like.
```

## Day 171 — Boundary & Equivalence Data Generation

```
You are a QA testing coach. I know basic Java/C# and some manual QA, and I'm learning Python automation.

Explain how to automate equivalence partitioning and boundary value analysis with code, in ~200 words. Include a short Python example that generates rows: field, value, category (valid/invalid/boundary_min/boundary_max). Then give me an exercise: write a script generating boundary data for quantity (1–10), age (18–60), and amount (>0) into a CSV with categories. Give the expected row count and categories, but not the full implementation.
```

## Day 172 — LLM-Generated Test Data

```
You are a QA data engineer. I know basic Java/C# and some manual QA, learning Python automation with AI.

Explain when to use an LLM to generate test data vs when to use Faker/seeded code, in ~200 words. Include a table: Use case | LLM or Faker | Why. Then give me an exercise: generate 10 realistic user records, including (a) a name >50 chars, (b) special characters, (c) an emoji, (d) a long but valid email local part. Specify required fields and validation rules. Provide validation logic in pseudocode, not a full script.
```

## Day 173 — PII Masking & Data Privacy

```
You are a data privacy coach for QA. I know basic Java/C# and some manual QA.

Explain PII masking in ~200 words: what PII is, common masking techniques (masking, tokenization, hashing, pseudonymization), and when each is appropriate. Include a table: Technique | What it does | Reversible? | Use case. Then give me an exercise: write a Python function that masks emails, phones (keep last 4), and names (initials) in a CSV. Specify the input/output format and validation checks. Do not write the full implementation.
```

## Day 174 — Test Data Factories

```
You are a Python testing tutor. I know basic Java/C# and some manual QA.

Explain test data factories in ~200 words: benefits, design rules (valid defaults, overrides, unique IDs, explicit required fields), and how they map to Java/C# builder/factory patterns. Then give me an exercise: write a make_user(**overrides) factory returning a dict with defaults (name, unique email, age 30, country US) and show 3 usage examples (default, invalid age, duplicate email). Include a short pytest snippet structure, not the full suite.
```

## Day 175 — Test Data Lifecycle (Setup & Teardown)

```
You are a pytest coach. I know basic Java/C# and some manual QA.

Explain test data lifecycle (setup/use/teardown) in ~200 words, with a table: Approach (per-test/per-suite/API-based) | Isolation | Speed | Risk. Then give me an exercise: write a pytest fixture that creates a test user, yields it, and deletes/resets it in teardown, including behavior when the test fails. Describe what to verify when running the test twice and once with an intentional failure. Provide a fixture skeleton, not the full implementation.
```

## Day 176 — Review

```
You are a QA code reviewer. Review my test data project (users.csv, factories.py, gen_boundary.py, mask.py, README) for: correctness, reproducibility, PII/privacy, maintainability, and test isolation. Give a table: Issue | Severity | Why it matters | Fix. Then give me 6 quiz questions on test data fundamentals with answers.
```

## Day 177 — Environment Configuration

```
You are a QA automation engineer mentoring a Java/C# developer learning Python.

Explain environment configuration in ~200 words: why not hardcode, how .env and environment variables work, how to switch dev/staging/prod, and how to fail fast on missing config. Include a table: Approach (.env/config file/CI variables) | Best for | Security notes. Then give me an exercise: create .env.example, a config.py that loads env and validates required keys, and demonstrate switching ENV=dev vs staging. Provide a skeleton and the validation logic, not the full project.
```

## Day 178 — Docker Basics

```
You are a DevOps tutor for a QA engineer who knows basic Java/C#.

Explain Docker basics in ~200 words: image vs container, Dockerfile, registry, volume. Include a simple Python/pytest Dockerfile example and explain when Docker helps QA (consistency, reproducibility) and when it adds complexity. Then give me a hands-on exercise: containerize a small pytest project, build, and run the tests. List the exact build/run commands and what success looks like. Mention any browser-testing caveat. Provide the Dockerfile, not a full tutorial.
```

## Day 179 — Dockerizing a Test Environment

```
You are a container/QA tutor. I know basic Java/C# and some manual QA, learning Python automation.

Explain Docker Compose for test environments in ~200 words: services, networks, env, volumes, healthchecks, and why service names (not localhost) matter. Include a small compose example (mock API + optional DB + runner). Then give me an exercise: compose up a mock API and a test runner, run pytest against the service name, verify health, and tear down. Provide the compose skeleton and the commands, not a full implementation.
```

## Day 180 — Docker Compose Deep Dive

```
You are a Docker Compose expert. I know basic Java/C# and some manual QA.

Explain Compose deeper features in ~200 words: depends_on/healthchecks, profiles, override files, pinning versions, secrets handling, and common mistakes. Include a table: Feature | Use case | Caution. Then give me an exercise: add a healthcheck + depends_on condition to a mock API service and use an override file for a local-only service. Describe what to verify. Provide a skeleton, not a full stack.
```

## Day 181 — Database Test Data Setup

```
You are a database/QA tutor. I know basic Java/C# and some manual QA, learning Python/pytest.

Explain database test data setup in ~200 words: migrations, seed scripts, transaction rollback, snapshots, and API-driven setup. Include a table: Approach | Isolation | Speed | Complexity. Then give me an exercise: Postgres table users, seed 5 rows including boundary ages, and a pytest fixture that seeds per test and cleans up (truncate or rollback). Provide the SQL and fixture skeleton, not a full suite.
```

## Day 182 — API Mocking

```
You are an API testing tutor. I know basic Java/C# and some manual QA, learning Python.

Explain API mocking in ~200 words: why mock, what to match (method/path/headers/body), how to return status/headers/body, and how to verify calls. Include a table: Scenario | Mock response | What it tests. Then give me an exercise: a mock server returning 200 for GET /users/1 and 500 for /users/error, plus Python requests tests for both, including graceful error handling. Provide the mock config skeleton and test structure, not the full implementation.
```

## Day 183 — Environment Parity

```
You are a QA environment consultant. I know basic Java/C# and some manual QA.

Explain environment parity in ~200 words: what it means, why it matters, and how to balance cost vs realism. Include a table: Difference (config/data/network/version/features) | Impact on tests | Mitigation. Then give me an exercise: build an 8-item parity checklist for a web app (URL/auth, DB, browser/OS, network, data, feature flags, time zones, rate limits) with columns Difference | Test env | Prod env | Risk | Mitigation. Tell me what to prioritize.
```

## Day 184 — Review

```
You are a QA reviewer. Review my environment setup (env.example, docker-compose, parity checklist, DB seed/fixture) for: reproducibility, secrets handling, cleanup, parity realism, and documentation. Give a table: Issue | Severity | Why | Fix. Then 6 quiz questions on environments/test data with answers.
```

## Day 185 — AI for Test Data Optimization

```
You are a QA data strategist. I know basic Java/C# and some manual QA, learning Python automation with AI.

Given this user story: <paste story>, generate a test data matrix covering valid, invalid, boundary, and special cases for: quantity, price, coupon code, and user region. Provide a table: Case | Input(s) | Expected rule | Type (valid/invalid/boundary/special). Then explain where AI can help optimize test data and where it must not be trusted (validation, reproducibility). Ask me for missing requirements if needed.
```

## Day 186 — AI for Environment Issue Diagnosis

```
You are a debugging coach. I know basic Java/C# and some manual QA, learning Python/Playwright.

Here is a test failure: <paste error/logs + steps + env>. List 5 likely causes ranked by likelihood, with the exact check/command to confirm each. Then tell me what information you still need. Be explicit that you are hypothesizing, not certain. Keep it practical for a web API/UI test.
```

## Day 187 — Building a Test Data Generator with AI

```
You are a senior Python QA engineer mentoring a Java/C# developer.

Design a test data generator CLI: generate_data.py --count 100 --seed 42 --out users.csv --rules rules.json. Requirements: seeded Faker for reproducibility, optional LLM for a description field (with fallback), validation for email/length/uniqueness/business rules, and clear error messages. Give me: the CLI spec, the validation rules table, and a code skeleton (functions, not a complete implementation). Also list 3 pitfalls and how to avoid them.
```

## Day 188 — Validating AI-Generated Data

```
You are a data QA engineer. I know basic Java/C# and some manual QA.

Explain data validation layers in ~200 words: schema, format, business rules, domain constraints, cross-field logic, and semantic sanity. Include a table: Check | Example | Failure message style. Then give me an exercise: write a validator that reports invalid rows with reasons, duplicates, and a summary, with exit codes for CI. Describe the checks for users.csv (email format, age 18–60, unique email, name length). Provide a skeleton, not the full implementation.
```

## Day 189 — Test Data Privacy with AI

```
You are an AI/data privacy coach. I know basic Java/C# and some manual QA.

Explain safe practices for using AI tools with test data in ~200 words. Include a checklist: Is data synthetic/masked? Is the tool approved? Are there secrets? Is PII present? Are screenshots safe? What are retention/training implications? Then give me a 10-item pre-paste checklist I can reuse.
```

## Day 190 — Practice: Data Factory + Generator

```
You are a code reviewer/tutor. I know basic Java/C# and some manual QA.

Review my testdata package (factories.py, generator.py, validator.py, README) for: reproducibility (seed), validation completeness, CLI usability, privacy (no secrets/PII), and testability. Give a table: Issue | Severity | Why | Fix. Then suggest 3 improvements and give 5 quiz questions with answers.
```

## Day 191 — Practice: Environments + Data Together

```
You are a QA lead. I know basic Java/C# and some manual QA.

Review my end-to-end local flow: start env → seed generated data → run tests → teardown, run twice. Identify risks (leftover data, flaky setup, secrets, reproducibility) and give a checklist with severity and fixes. Then give me 6 quiz questions on combining environments and test data with answers.
```

## Day 192 — Review

```
You are a QA manager. I know basic Java/C# and some manual QA.

Review my Phase 6 test data/environment work (factories, generator, validator, env config, compose/parity notes) and produce: (1) a one-page playbook summary, (2) a list of gaps with severity and fixes, (3) a 10-question self-assessment with answers. Be concise and practical.
```

## Days 193–195 — Mini Project

```
You are my QA project coach. I know basic Java/C# and some manual QA, learning Python/pytest.

Help me build a small test data platform in 3 days. Day 1: design + factories + seeded generator CLI. Day 2: validator with exit codes + environment integration (.env/compose/mock). Day 3: pytest suite using generated data + README + two-run reproducibility check.
For each day give: deliverables, acceptance criteria, common pitfalls, and a prompt I can use to get code review. Do not write the full code; give structure and checks.
```

## Day 196 — Assessment

```
You are a Phase 6 examiner. Ask me 20 questions one at a time on test data and environments: TDM, Faker/LLM data, EP/BVA automation, factories, lifecycle, env config, Docker/compose, DB seeding, mocking, parity, validation, privacy. Give brief feedback after each, then a score and a personalized review list. Start with question 1.
```

---

## Universal follow-ups

- `Explain that again more simply, with a Java/C# analogy.`
- `Give 3 more examples of the same concept.`
- `What are common mistakes beginners make here?`
- `Turn this into a one-page cheat sheet.`
- `Act as a strict reviewer: what is weak or wrong in this answer?`

---
*Updated: December 2026*
