# Phase 6 — AI for Test Data & Environments (Days 169–196)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web/API/mobile.
> **Daily time:** ~1.5 hrs weekdays, 3 hrs weekends.
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.

---

# 📅 DAY 169 — Test Data Management Fundamentals

## 📖 Learn

Test data management (TDM) = creating, storing, refreshing, and deleting data so tests are repeatable and isolated.

Key ideas:
- **Coverage** — test data must cover normal, boundary, error, and special cases.
- **Isolation** — each test should not depend on leftover data from another test.
- **Reproducibility** — same data → same result (seeded/fixed where possible).
- **Privacy** — real production data contains PII; avoid or mask it.
- **Lifecycle** — create (setup) → use (run) → clean up (teardown).

Common approaches:
- Static: hardcoded/fixed data files (CSV/JSON)
- Dynamic: generated at runtime (Faker, scripts, APIs)
- Managed: dedicated test DB/environment with reset snapshots

## 🧪 Hands-on

1. Create a CSV `users.csv` with 10 users (id, name, email, age, country) — include 2 invalid emails, 1 age=17, 1 age=60.
2. Write a Python script `load_users.py` that reads the CSV and prints: total users, valid emails, age range.
3. Note 3 risks of using real customer data in your local machine.

**Correct result:** script runs, prints counts, and you can explain why 2 rows are invalid.

## 🤖 AI Prompt

```
You are a QA data manager mentoring a manual QA engineer with basic Java/C# who is learning automation with Python.

Explain test data management concepts in ~200 words: coverage, isolation, reproducibility, privacy, and lifecycle (setup/use/teardown). Give a small table: Approach (static/dynamic/managed) | Pros | Cons | When to use.
Then give me a concrete exercise: create a 10-row users.csv (include 2 invalid emails and boundary ages) and a Python script that reads it and prints total, valid emails, and age range. Provide the expected output, but not the full script.
```

## ✅ Self-check

1. Why is test data isolation important? *(One test's data must not affect another)*
2. What is the TDM lifecycle? *(create → use → clean up)*
3. Why avoid real PII locally? *(privacy/compliance risk)*

## 📝 Notes to write

- My users.csv + script output:
- 3 risks of real data:
- One improvement:

---

# 📅 DAY 170 — Synthetic Data with Faker

## 📖 Learn

Faker generates realistic fake data (names, emails, addresses, dates, IPs). It's deterministic if you seed it (`Faker.seed(42)`), which helps reproducibility.

Typical QA uses:
- Users/accounts: name, email, phone, address
- Products: name, price, category
- Orders: dates, quantities, statuses

Caution: Faker can generate duplicate emails if you don't enforce uniqueness; and "realistic" doesn't always mean "edge case".

## 🧪 Hands-on

1. `pip install faker`
2. Generate 20 users with unique emails (use a counter or uuid suffix).
3. Print a table; save to `users_fake.csv`.
4. Run twice with the same seed → compare files (should be identical).

**Correct result:** 20 unique rows; same seed → same output.

## 🤖 AI Prompt

```
You are a QA automation tutor. I know basic Java/C# and some manual QA; I'm learning Python and test data generation.

Explain Faker in ~200 words: what it generates, why seeding matters for reproducibility, and 3 pitfalls (duplicates, unrealistic values, locale differences). Include a short Python example that generates 20 users with unique emails.
Then give me a hands-on exercise: generate 20 users to CSV with Faker, run twice with the same seed, and verify the files are identical. Tell me exactly what to check and what a failure looks like.
```

## ✅ Self-check

1. Why seed Faker? *(Reproducibility)*
2. How to avoid duplicate emails? *(Counter/UUID/custom unique generator)*
3. One Faker pitfall? *(Unrealistic/edge-case coverage)*

## 📝 Notes to write

- My generator code + output:
- Seed test result:
- Pitfalls I observed:

---

# 📅 DAY 171 — Boundary & Equivalence Data Generation

## 📖 Learn

You already learned EP/BVA in Phase 0. Now automate generating data for them.

- EP: pick one representative per equivalence class
- BVA: test values around boundaries (min-1, min, min+1, max-1, max+1)
- Combine: generate boundary + invalid + valid samples programmatically
- For business rules (e.g. discount tiers), generate cases per rule and at rule edges

## 🧪 Hands-on

Write `gen_boundary.py` that generates test data for:
- quantity: integer 1–10
- age: integer 18–60
- amount: float > 0

Output CSV: field, value, category (boundary_min, boundary_max, invalid_low, invalid_high, valid).

**Correct result:** 10–15 rows, all categories present, sorted logically.

## 🤖 AI Prompt

```
You are a QA testing coach. I know basic Java/C# and some manual QA, and I'm learning Python automation.

Explain how to automate equivalence partitioning and boundary value analysis with code, in ~200 words. Include a short Python example that generates rows: field, value, category (valid/invalid/boundary_min/boundary_max).
Then give me an exercise: write a script generating boundary data for quantity (1–10), age (18–60), and amount (>0) into a CSV with categories. Give the expected row count and categories, but not the full implementation.
```

## ✅ Self-check

1. Why generate data programmatically? *(Coverage + speed + reproducibility)*
2. Name the 6 boundary values for 1–10. *(0,1,2,9,10,11)*
3. What is "valid" vs "invalid" data? *(Passes business rules vs fails)*

## 📝 Notes to write

- My generator + CSV preview:
- Coverage check:
- One insight:

---

# 📅 DAY 172 — LLM-Generated Test Data

## 📖 Learn

LLMs can create realistic, scenario-specific data (descriptions, addresses, names, edge-case narratives). Use them for *content* and *variation*, then validate.

Good uses:
- Realistic product descriptions, comments, addresses
- Edge-case narratives (e.g. "very long name", "special characters")
- Generating scenarios for exploratory/security-ish tests (with care)

Bad/safe practices:
- Don't use LLMs to generate credentials/PII for production-like systems without policy
- Always validate format, uniqueness, and business rules
- Prefer deterministic generation (Faker/seeded) for reproducibility

## 🧪 Hands-on

1. Ask an LLM (or Copilot chat) to generate 10 realistic user records with a long name (>50 chars), one with special characters, one with an emoji, and one with a very long email local part (keep it syntactically valid).
2. Save to JSON; validate with a small script (types, email format, length limits).
3. Note 2 risks of LLM data (plausible but invalid, duplicates).

**Correct result:** 10 valid records after your validator, or a clear list of fixes.

## 🤖 AI Prompt

```
You are a QA data engineer. I know basic Java/C# and some manual QA, learning Python automation with AI.

Explain when to use an LLM to generate test data vs when to use Faker/seeded code, in ~200 words. Include a table: Use case | LLM or Faker | Why. Then give me an exercise: generate 10 realistic user records, including (a) a name >50 chars, (b) special characters, (c) an emoji, (d) a long but valid email local part. Specify required fields and validation rules. Provide validation logic in pseudocode, not a full script.
```

## ✅ Self-check

1. Why validate LLM-generated data? *(Plausible ≠ valid/unique)*
2. One LLM data risk? *(Duplicates/format violations/unsafe content)*
3. When is seeded Faker better? *(Reproducible bulk data)*

## 📝 Notes to write

- My JSON records + validator output:
- Fixes applied:
- Risks noted:

---

# 📅 DAY 173 — PII Masking & Data Privacy

## 📖 Learn

PII = names, emails, phones, addresses, IDs, payment data (some are sensitive). Practices:
- Use synthetic data in test environments
- Mask/migrate prod data only with approval and tooling (tokenization, hashing where appropriate)
- Minimize: don't collect what you don't need
- Access control and audit
- Know your region's rules (e.g. GDPR-style principles)

Test-specific: don't commit `.env`, don't upload prod dumps to public repos/AI tools.

## 🧪 Hands-on

1. Write `mask.py` that masks emails (`a***@domain.com`), phones (keep last 4), and names (initials) in a CSV.
2. Run on a sample CSV with 5 rows; print masked output.
3. Add a `--dry-run` note in comments explaining when you would use real data (with approval).

**Correct result:** PII obscured; non-PII fields preserved.

## 🤖 AI Prompt

```
You are a data privacy coach for QA. I know basic Java/C# and some manual QA.

Explain PII masking in ~200 words: what PII is, common masking techniques (masking, tokenization, hashing, pseudonymization), and when each is appropriate. Include a table: Technique | What it does | Reversible? | Use case.
Then give me an exercise: write a Python function that masks emails, phones (keep last 4), and names (initials) in a CSV. Specify the input/output format and the validation checks. Do not write the full implementation.
```

## ✅ Self-check

1. Why is hashing not always "masking"? *(Often one-way; not reversible)*
2. One test-data privacy rule? *(No real PII in local/public repos/AI tools)*
3. Name 2 PII fields. *(email, phone, name, address)*

## 📝 Notes to write

- My masker output sample:
- Fields I chose to mask:
- Policy note I'd add:

---

# 📅 DAY 174 — Test Data Factories

## 📖 Learn

A test data factory is a reusable function/class that builds test objects/rows with sensible defaults and overrides.

Benefits: DRY, consistent data, easy to create edge cases via overrides, less duplication.

Design tips:
- Defaults valid; overrides for edge cases
- IDs unique/consistent
- Explicit about required fields
- Optional hooks for hooks/timestamps

(Factory patterns exist in Java/C# too; in Python, functions or `@dataclass` factories work well.)

## 🧪 Hands-on

Create `factories.py` with `make_user(**overrides)` returning a dict (or dataclass) with defaults (name, email unique, age 30, country "US").
Write 3 tests using it:
1. default user
2. user with age=17 (invalid)
3. user with duplicate email (if your system requires unique)

**Correct result:** 3 tests pass (or fail for the intended reason, if you're testing validation).

## 🤖 AI Prompt

```
You are a Python testing tutor. I know basic Java/C# and some manual QA.

Explain test data factories in ~200 words: benefits, design rules (valid defaults, overrides, unique IDs, explicit required fields), and how they map to Java/C# builder/factory patterns.
Then give me an exercise: write a `make_user(**overrides)` factory returning a dict with defaults (name, unique email, age 30, country US) and show 3 usage examples (default, invalid age, duplicate email). Include a short pytest snippet structure, not the full suite.
```

## ✅ Self-check

1. Main benefit of factories? *(Less duplication, consistent/overridable data)*
2. Why keep defaults valid? *(Tests focus on the thing under test)*
3. One design rule? *(Uniqueness/explicitness)*

## 📝 Notes to write

- My factory code + 3 examples:
- Defaults I chose:
- Improvement:

---

# 📅 DAY 175 — Test Data Lifecycle (Setup & Teardown)

## 📖 Learn

Setup = create prerequisites; teardown = clean up. Fixtures in pytest can do both (yield). Good lifecycle:
- Create known data
- Run test
- Delete/reset (even on failure — use try/finally or fixture teardown)

Patterns:
- Per-test data (isolation)
- Per-suite snapshot/restore (faster but risk leakage)
- API-based setup/teardown (create user via API, delete via API)

## 🧪 Hands-on

1. Write a pytest fixture `user` that creates a user via a fake API/JSONPlaceholder-like endpoint or an in-memory dict, yields it, and deletes/resets in teardown.
2. Add a test that uses it; run twice to confirm isolation (second run still passes).
3. Intentionally fail a test and confirm teardown still runs.

**Correct result:** isolation verified; teardown runs even on failure.

## 🤖 AI Prompt

```
You are a pytest coach. I know basic Java/C# and some manual QA.

Explain test data lifecycle (setup/use/teardown) in ~200 words, with a table: Approach (per-test/per-suite/API-based) | Isolation | Speed | Risk. Then give me an exercise: write a pytest fixture that creates a test user, yields it, and deletes/resets it in teardown, including behavior when the test fails. Describe what to verify when running the test twice and once with an intentional failure. Provide a fixture skeleton, not the full implementation.
```

## ✅ Self-check

1. Why teardown even on failure? *(Cleanup/isolation; avoid leaks)*
2. Fixture pattern for setup+teardown? *(yield between setup and teardown)*
3. Trade-off: per-test vs per-suite? *(Isolation vs speed)*

## 📝 Notes to write

- My fixture code:
- Isolation/teardown verification:
- Trade-off noted:

---

# 📅 DAY 176 — Review

## 🧪 Hands-on

Consolidate:
- Re-read Days 169–175
- Build a `testdata/` folder with: `users.csv`, `factories.py`, `gen_boundary.py`, `mask.py`
- Write a short README explaining how to run each and why each matters
- Do a self-review: any hardcoded secrets? any real PII? any duplicate keys?

## 🤖 AI Prompt

```
You are a QA code reviewer. Review my test data project (users.csv, factories.py, gen_boundary.py, mask.py, README) for: correctness, reproducibility, PII/privacy, maintainability, and test isolation. Give a table: Issue | Severity | Why it matters | Fix. Then give me 6 quiz questions on test data fundamentals with answers.
```

## ✅ Self-check

Can you explain when to use Faker vs LLM data vs factories?

## 📝 Notes to write

- Review findings + fixes:
- 3 key takeaways:

---

# 📅 DAY 177 — Environment Configuration (dev/staging/prod)

## 📖 Learn

Environments differ in URL, credentials, data, features. Never hardcode. Use config:
- `.env` for local secrets (never commit)
- Config files or environment variables in CI
- Explicit environment selection (`--env staging`)
- Validate config at startup (fail fast if missing)

Also: know what differs (base URL, auth, data seeding, feature flags).

## 🧪 Hands-on

1. Create `.env.example` with `BASE_URL`, `API_TOKEN` (dummy), `ENV=dev`.
2. Use `python-dotenv` to load; write `config.py` that reads env with defaults and validates `BASE_URL` exists.
3. Run with `ENV=staging` (fake) and show it changes behavior/log.

**Correct result:** no secrets in repo; missing config fails clearly.

## 🤖 AI Prompt

```
You are a QA automation engineer mentoring a Java/C# developer learning Python.

Explain environment configuration in ~200 words: why not hardcode, how .env and environment variables work, how to switch dev/staging/prod, and how to fail fast on missing config. Include a table: Approach (.env/config file/CI variables) | Best for | Security notes.
Then give me an exercise: create `.env.example`, a `config.py` that loads env and validates required keys, and demonstrate switching ENV=dev vs staging. Provide a skeleton and the validation logic, not the full project.
```

## ✅ Self-check

1. Why `.env.example`? *(Documents required vars without secrets)*
2. How to fail fast? *(Validate required config at startup)*
3. Should secrets be in CI logs? *(No)*

## 📝 Notes to write

- My config code:
- Validation behavior:
- Secret handling note:

---

# 📅 DAY 178 — Docker Basics

## 📖 Learn

Docker packages an app + dependencies into an image (immutable), run as container. Concepts: image, container, Dockerfile, registry, volume.

Why QA: consistent environments, reproducible runs, isolate dependencies.

Basic Dockerfile (Python):
```
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["pytest", "-q"]
```

## 🧪 Hands-on

1. Create a tiny Python project with a test and `requirements.txt`.
2. Write a Dockerfile; build `docker build -t qa-tests .`; run `docker run --rm qa-tests`.
3. If possible, run Playwright browser containers per docs (note: browser dependencies need special images).

**Correct result:** test passes inside container.

## 🤖 AI Prompt

```
You are a DevOps tutor for a QA engineer who knows basic Java/C#.

Explain Docker basics in ~200 words: image vs container, Dockerfile, registry, volume. Include a simple Python/pytest Dockerfile example and explain when Docker helps QA (consistency, reproducibility) and when it adds complexity.
Then give me a hands-on exercise: containerize a small pytest project, build, and run the tests. List the exact build/run commands and what success looks like. Mention any browser-testing caveat. Provide the Dockerfile, not a full tutorial.
```

## ✅ Self-check

1. Image vs container? *(Template vs running instance)*
2. Why Docker for QA? *(Consistent reproducible environment)*
3. One caveat? *(Browser/OS dependencies may need special setup)*

## 📝 Notes to write

- My Dockerfile + run output:
- What stayed consistent:
- Caveat:

---

# 📅 DAY 179 — Dockerizing a Test Environment

## 📖 Learn

"Test environment" can mean: app under test + DB + services. Docker Compose can orchestrate multiple containers (app, DB, mock API) with networks and volumes.

Key points:
- Compose defines services, ports, dependencies, env
- Seed data via init scripts or setup jobs
- Healthchecks ensure services are ready
- Don't rely on localhost inside containers; use service names

## 🧪 Hands-on

1. Create `docker-compose.yml` with: a mock API (e.g. a simple HTTP service), a Postgres (optional), and your test runner service (optional).
2. `docker compose up -d`; check health; run tests against service name; `docker compose down`.
3. Document the startup order/healthcheck approach.

**Correct result:** tests pass against the compose network; teardown clean.

## 🤖 AI Prompt

```
You are a container/QA tutor. I know basic Java/C# and some manual QA, learning Python automation.

Explain Docker Compose for test environments in ~200 words: services, networks, env, volumes, healthchecks, and why service names (not localhost) matter. Include a small compose example (mock API + optional DB + runner).
Then give me an exercise: compose up a mock API and a test runner, run pytest against the service name, verify health, and tear down. Provide the compose skeleton and the commands, not a full implementation.
```

## ✅ Self-check

1. Why service names? *(Container DNS on compose network)*
2. What do healthchecks solve? *(Startup race conditions)*
3. One cleanup step? *(down/remove volumes as appropriate)*

## 📝 Notes to write

- My compose file + commands:
- Healthcheck approach:
- Cleanup note:

---

# 📅 DAY 180 — Docker Compose Deep Dive

## 📖 Learn

Compose features: profiles, depends_on (with condition), environment/.env, networks (aliases), volumes (persistence), restart policies, override files (compose.override.yml), CI usage.

Best practices:
- Keep dev/prod differences explicit
- Don't bake secrets into images
- Pin image versions for reproducibility
- Use one-off commands for setup (`run --rm`)

## 🧪 Hands-on

1. Add a healthcheck to the mock API service and `depends_on: condition: service_healthy`.
2. Add an override file for a local-only service or profile.
3. Run a single test container command against the stack.

**Correct result:** tests start only after mock API is healthy; override works.

## 🤖 AI Prompt

```
You are a Docker Compose expert. I know basic Java/C# and some manual QA.

Explain Compose deeper features in ~200 words: depends_on/healthchecks, profiles, override files, pinning versions, secrets handling, and common mistakes. Include a table: Feature | Use case | Caution.
Then give me an exercise: add a healthcheck + depends_on condition to a mock API service and use an override file for a local-only service. Describe what to verify. Provide a skeleton, not a full stack.
```

## ✅ Self-check

1. Why pin image versions? *(Reproducibility)*
2. What does depends_on + healthcheck fix? *(Startup order/readiness)*
3. Where do secrets go? *(Not in images; use env/secret managers)*

## 📝 Notes to write

- My changes + verification:
- One caution I noted:
- Improvement:

---

# 📅 DAY 181 — Database Test Data Setup

## 📖 Learn

DB setup options:
- Schema migrations (versioned)
- Seed scripts (fixtures)
- Transaction rollback per test (if supported)
- Reset to snapshot (fast, but coordination)
- API-driven setup (preferred when app has API)

Key: tests should not depend on leftover rows; use unique keys or clean tables per test/suite; beware foreign keys and constraints.

## 🧪 Hands-on

1. Start Postgres (Docker optional); create table `users(id, email, age)`.
2. Write `seed.sql` with 5 rows (including boundary ages 17/18/60/61).
3. Write a pytest fixture that seeds before each test and truncates after (or uses transaction rollback).
4. Run tests twice; verify counts stable.

**Correct result:** stable counts; no leftover data.

## 🤖 AI Prompt

```
You are a database/QA tutor. I know basic Java/C# and some manual QA, learning Python/pytest.

Explain database test data setup in ~200 words: migrations, seed scripts, transaction rollback, snapshots, and API-driven setup. Include a table: Approach | Isolation | Speed | Complexity. Then give me an exercise: Postgres table users, seed 5 rows including boundary ages, and a pytest fixture that seeds per test and cleans up (truncate or rollback). Provide the SQL and fixture skeleton, not a full suite.
```

## ✅ Self-check

1. Why unique keys per test? *(Avoid collisions/isolation)*
2. Trade-off: truncate vs rollback? *(Simple vs transactional constraints)*
3. One gotcha? *(Foreign keys/order of deletes)*

## 📝 Notes to write

- My seed + fixture:
- Stability check (2 runs):
- Gotcha noted:

---

# 📅 DAY 182 — API Mocking (WireMock / MockServer / equivalent)

## 📖 Learn

Mocking external services lets you test your app's behavior without real dependencies: slow services, third-party limits, error cases (500/timeout), edge responses.

Tools: WireMock (Java), MockServer, MSW (JS), `responses`/`requests-mock` (Python), or custom HTTP servers.

Key: mock at the boundary; define request matching (method/path/headers/body) and responses (status, headers, body); verify requests were made.

## 🧪 Hands-on

1. Start a mock server that returns 200 for GET /users/1 and 500 for /users/error.
2. Write a Python test using `requests` against the mock; assert status/body.
3. Add a test that simulates timeout (if supported) and handle gracefully.

**Correct result:** 2 tests pass; error path handled.

## 🤖 AI Prompt

```
You are an API testing tutor. I know basic Java/C# and some manual QA, learning Python.

Explain API mocking in ~200 words: why mock, what to match (method/path/headers/body), how to return status/headers/body, and how to verify calls. Include a table: Scenario | Mock response | What it tests.
Then give me an exercise: a mock server returning 200 for GET /users/1 and 500 for /users/error, plus Python requests tests for both, including graceful error handling. Provide the mock config skeleton and test structure, not the full implementation.
```

## ✅ Self-check

1. Why mock? *(Independence, speed, edge cases)*
2. What to match? *(Method/path/headers/body as needed)*
3. How to verify a call was made? *(Request log/verification API)*

## 📝 Notes to write

- My mock + tests:
- Error path handling:
- Verification approach:

---

# 📅 DAY 183 — Environment Parity

## 📖 Learn

Parity = test env resembles prod closely enough to be meaningful. Differences to manage: config, data volume, network/latency, dependencies, feature flags, versions.

Too much parity = expensive; too little = false confidence. Prioritize by risk (payment/auth vs cosmetic).

Practices: version pinning, config parity checks, latency awareness, realistic data (masked), documented deviations.

## 🧪 Hands-on

1. Create a `parity-checklist.md`: item | test env | prod env | difference | risk | mitigation.
2. Include 8 items (URL/auth, DB version, browser/OS, network, data, feature flags, time zones, rate limits).
3. Pick top 3 differences and propose mitigations.

**Correct result:** checklist filled; top-3 mitigations concrete.

## 🤖 AI Prompt

```
You are a QA environment consultant. I know basic Java/C# and some manual QA.

Explain environment parity in ~200 words: what it means, why it matters, and how to balance cost vs realism. Include a table: Difference (config/data/network/version/features) | Impact on tests | Mitigation.
Then give me an exercise: build an 8-item parity checklist for a web app (URL/auth, DB, browser/OS, network, data, feature flags, time zones, rate limits) with columns Difference | Test env | Prod env | Risk | Mitigation. Tell me what to prioritize.
```

## ✅ Self-check

1. Why not perfect parity? *(Cost/complexity; prioritize risk)*
2. Name 2 parity risks. *(Data volume, network latency)*
3. Mitigation example? *(Masked prod-like data, rate-limit config)*

## 📝 Notes to write

- My checklist:
- Top 3 risks + mitigations:
- Trade-off note:

---

# 📅 DAY 184 — Review

## 🧪 Hands-on

Consolidate `environments/` with: `.env.example`, `docker-compose.yml` (if used), `parity-checklist.md`, DB seed/fixture notes.
Run the full local flow: start env → seed → run tests → teardown.
Review for secrets, reproducibility, cleanup.

## 🤖 AI Prompt

```
You are a QA reviewer. Review my environment setup (env.example, docker-compose, parity checklist, DB seed/fixture) for: reproducibility, secrets handling, cleanup, parity realism, and documentation. Give a table: Issue | Severity | Why | Fix. Then 6 quiz questions on environments/test data with answers.
```

## ✅ Self-check

Can you explain how to run your env end-to-end and tear it down safely?

## 📝 Notes to write

- End-to-end run result:
- Fixes applied:
- 3 takeaways:

---

# 📅 DAY 185 — AI for Test Data Optimization

## 📖 Learn

AI can help with:
- Suggesting data categories/edge cases from requirements
- Generating realistic variations (descriptions, addresses)
- Reviewing generated data for rule violations
- Summarizing coverage gaps (what data types are untested)

Caution: AI proposes; you validate and control. Keep deterministic seeds for repeatable runs.

## 🧪 Hands-on

1. Give an LLM a user story (e.g. "apply coupon, get discount, min order 50") and ask for a data matrix: valid/invalid/boundary combos.
2. Compare with your EP/BVA list; identify gaps.
3. Add the missing cases to your generator.

**Correct result:** gap list + added cases.

## 🤖 AI Prompt

```
You are a QA data strategist. I know basic Java/C# and some manual QA, learning Python automation with AI.

Given this user story: <paste story>, generate a test data matrix covering valid, invalid, boundary, and special cases for: quantity, price, coupon code, and user region. Provide a table: Case | Input(s) | Expected rule | Type (valid/invalid/boundary/special). Then explain where AI can help optimize test data and where it must not be trusted (validation, reproducibility). Ask me for missing requirements if needed.
```

## ✅ Self-check

1. Why still validate AI-suggested data? *(Rules/edge cases can be wrong)*
2. Name one AI use in data optimization. *(Gap analysis/suggestion)*
3. Keep reproducibility how? *(Seeded/deterministic generation)*

## 📝 Notes to write

- My data matrix + gaps:
- Added cases:
- Validation checks:

---

# 📅 DAY 186 — AI for Environment Issue Diagnosis

## 📖 Learn

AI can help read logs/error messages and suggest likely causes (not certainties). Provide context: environment, steps, timestamps, error text, recent changes. Ask for hypotheses + what to check next. Always verify.

Good prompts: "Given these logs and this test failure, list 5 likely causes with confidence and how to confirm each."

## 🧪 Hands-on

1. Cause a test failure (e.g. wrong base URL/timeout). Capture logs/errors.
2. Ask an LLM to diagnose with 5 hypotheses and confirmation steps.
3. Verify each hypothesis; document the real cause and prevention.

**Correct result:** root cause identified + prevention note.

## 🤖 AI Prompt

```
You are a debugging coach. I know basic Java/C# and some manual QA, learning Python/Playwright.

Here is a test failure: <paste error/logs + steps + env>. List 5 likely causes ranked by likelihood, with the exact check/command to confirm each. Then tell me what information you still need. Be explicit that you are hypothesizing, not certain. Keep it practical for a web API/UI test.
```

## ✅ Self-check

1. Why treat AI diagnosis as hypotheses? *(Can be wrong; verify)*
2. What context helps diagnosis? *(Logs, steps, env, recent changes)*
3. One prevention practice? *(Better logs/artifacts, retries with care)*

## 📝 Notes to write

- My failure + hypotheses:
- Confirmed root cause:
- Prevention:

---

# 📅 DAY 187 — Building a Test Data Generator with AI

## 📖 Learn

Architecture: requirements → generator code (Faker/LLM for content) → validation → output (CSV/JSON) → tests consume it.
AI roles: drafting generator code, suggesting edge cases, writing validators, explaining errors.
Human roles: schema decisions, rules, privacy, reproducibility, review.

## 🧪 Hands-on

1. Design `generate_data.py` with `--count`, `--seed`, `--out`, `--rules`.
2. Implement with Faker (seeded) + optional LLM for a text field.
3. Add validator (emails, lengths, uniqueness, business rules).
4. Generate 100 rows; run validator; fix issues.

**Correct result:** 100 rows pass validation; same seed → same output.

## 🤖 AI Prompt

```
You are a senior Python QA engineer mentoring a Java/C# developer.

Design a test data generator CLI: `generate_data.py --count 100 --seed 42 --out users.csv --rules rules.json`. Requirements: seeded Faker for reproducibility, optional LLM for a description field (with fallback), validation for email/length/uniqueness/business rules, and clear error messages. Give me: the CLI spec, the validation rules table, and a code skeleton (functions, not a complete implementation). Also list 3 pitfalls and how to avoid them.
```

## ✅ Self-check

1. Why `--seed`? *(Reproducibility)*
2. Why validator? *(Catch bad data early)*
3. One pitfall? *(LLM nondeterminism/duplicates)*

## 📝 Notes to write

- My CLI spec:
- Validation rules:
- Pitfalls/fixes:

---

# 📅 DAY 188 — Validating AI-Generated Data

## 📖 Learn

Validation layers:
- Schema/types (required fields, types)
- Format (email, phone, date)
- Business rules (ranges, uniqueness, combinations)
- Domain constraints (country codes, currency)
- Semantic sanity (LLM output: length, allowed characters)
- Cross-field logic (start<end, discount rules)

Fail fast and report row numbers/errors.

## 🧪 Hands-on

1. Write `validate_data.py` that reports: total rows, invalid rows with reasons, duplicates, and summary counts.
2. Run on good and intentionally bad data.
3. Add exit codes (0 pass, 1 fail) for CI.

**Correct result:** bad data produces clear errors and non-zero exit.

## 🤖 AI Prompt

```
You are a data QA engineer. I know basic Java/C# and some manual QA.

Explain data validation layers in ~200 words: schema, format, business rules, domain constraints, cross-field logic, and semantic sanity. Include a table: Check | Example | Failure message style.
Then give me an exercise: write a validator that reports invalid rows with reasons, duplicates, and a summary, with exit codes for CI. Describe the checks for users.csv (email format, age 18–60, unique email, name length). Provide a skeleton, not the full implementation.
```

## ✅ Self-check

1. Why row numbers in errors? *(Faster fixes)*
2. Why exit codes? *(CI automation)*
3. One cross-field rule example? *(start<end)*

## 📝 Notes to write

- My validator output (good/bad):
- Exit code behavior:
- Checks list:

---

# 📅 DAY 189 — Test Data Privacy with AI

## 📖 Learn

When using AI tools (copilots/LLM APIs) with data:
- Assume data may leave your control depending on tool/plan
- Follow company policy; use approved tools/enterprise settings
- Don't paste real PII/production dumps
- Anonymize/mask before pasting when possible
- Be careful with screenshots containing PII
- Know retention/training settings

## 🧪 Hands-on

1. Write a `check_before_paste.md` checklist: is it synthetic? masked? approved tool? no secrets? no customer IDs?
2. Review your recent AI prompts for accidental PII/secrets; rewrite any unsafe ones.
3. Document your team/org rule (if unknown, state assumption and ask).

**Correct result:** checklist; no unsafe prompts remain.

## 🤖 AI Prompt

```
You are an AI/data privacy coach. I know basic Java/C# and some manual QA.

Explain safe practices for using AI tools with test data in ~200 words. Include a checklist: Is data synthetic/masked? Is the tool approved? Are there secrets? Is PII present? Are screenshots safe? What are retention/training implications? Then give me a 10-item pre-paste checklist I can reuse.
```

## ✅ Self-check

1. Why assume data may leave control? *(Depends on tool/plan/config)*
2. One pre-paste checklist item? *(No real PII/secrets)*
3. What about screenshots? *(Check for PII/redact)*

## 📝 Notes to write

- My checklist:
- Unsafe prompts I fixed:
- Org-rule assumption:

---

# 📅 DAY 190 — Practice: Data Factory + Generator

## 🧪 Hands-on

Build a small package:
```
testdata/
  factories.py      # make_user, make_order
  generator.py      # CLI: count/seed/out
  validator.py      # checks + exit codes
  data/             # generated CSVs (gitignored if large)
  README.md         # how to run
```
Generate 50 users, validate, use 3 in pytest tests (valid/invalid/boundary).

## 🤖 AI Prompt

```
You are a code reviewer/tutor. I know basic Java/C# and some manual QA.

Review my testdata package (factories.py, generator.py, validator.py, README) for: reproducibility (seed), validation completeness, CLI usability, privacy (no secrets/PII), and testability. Give a table: Issue | Severity | Why | Fix. Then suggest 3 improvements and give 5 quiz questions with answers.
```

## ✅ Self-check

Can you generate 50 rows deterministically, validate them, and use them in tests?

## 📝 Notes to write

- Package structure + commands:
- Issues found/fixed:
- 3 improvements:

---

# 📅 DAY 191 — Practice: Environments + Data Together

## 🧪 Hands-on

1. Start your compose/mock environment (or .env config).
2. Seed data (DB or API) using your generator.
3. Run a small test suite that uses generated data and mocks.
4. Teardown; re-run to prove isolation/reproducibility.

**Correct result:** clean run from scratch, twice, same results.

## 🤖 AI Prompt

```
You are a QA lead. I know basic Java/C# and some manual QA.

Review my end-to-end local flow: start env → seed generated data → run tests → teardown, run twice. Identify risks (leftover data, flaky setup, secrets, reproducibility) and give a checklist with severity and fixes. Then give me 6 quiz questions on combining environments and test data with answers.
```

## ✅ Self-check

Can you reproduce a clean run from scratch twice?

## 📝 Notes to write

- Run log (2 runs):
- Risks/fixes:
- Final checklist:

---

# 📅 DAY 192 — Review

## 🧪 Hands-on

Review your Phase 6 artifacts for: determinism, validation, privacy, cleanup, documentation. Fix top issues. Write a one-page "Test Data & Environments Playbook".

## 🤖 AI Prompt

```
You are a QA manager. I know basic Java/C# and some manual QA.

Review my Phase 6 test data/environment work (factories, generator, validator, env config, compose/parity notes) and produce: (1) a one-page playbook summary, (2) a list of gaps with severity and fixes, (3) a 10-question self-assessment with answers. Be concise and practical.
```

## ✅ Self-check

Can you explain your playbook in 2 minutes?

## 📝 Notes to write

- Playbook:
- Gaps/fixes:
- Self-assessment score:

---

# 📅 DAY 193–195 — Mini Project: Test Data Platform

## 🧪 Hands-on (3 days)

Build a small "test data platform":
1. Factories for User/Order/Product
2. Generator CLI (seeded, LLM optional for content)
3. Validator with exit codes
4. Environment config + compose/mock integration
5. pytest suite using the data (valid/invalid/boundary)
6. README with run/teardown steps and privacy notes

Milestones:
- D1: design + factories + generator
- D2: validator + env integration
- D3: test suite + README + reproducibility check (2 runs)

## 🤖 AI Prompt

```
You are my QA project coach. I know basic Java/C# and some manual QA, learning Python/pytest.

Help me build a small test data platform in 3 days. Day 1: design + factories + seeded generator CLI. Day 2: validator with exit codes + environment integration (.env/compose/mock). Day 3: pytest suite using generated data + README + two-run reproducibility check.
For each day give: deliverables, acceptance criteria, common pitfalls, and a prompt I can use to get code review. Do not write the full code; give structure and checks.
```

## ✅ Self-check

Do all deliverables meet acceptance criteria? Is it reproducible twice? Any PII/secrets?

## 📝 Notes to write

- Deliverables + evidence (run logs):
- Issues fixed:
- Time saved vs manual:

---

# 📅 DAY 196 — Phase 6 Assessment

## 🧪 Hands-on

Self-assessment (15–20 questions) covering: TDM concepts, Faker/LLM data, EP/BVA automation, factories, lifecycle, config, Docker/compose, DB seeding, mocking, parity, validation, privacy.
Score: <70% revisit weak days; 70–85% proceed; >85% solid.

## 🤖 AI Prompt

```
You are a Phase 6 examiner. Ask me 20 questions one at a time on test data and environments: TDM, Faker/LLM data, EP/BVA automation, factories, lifecycle, env config, Docker/compose, DB seeding, mocking, parity, validation, privacy. Give brief feedback after each, then a score and a personalized review list. Start with question 1.
```

## ✅ Milestone

✅ You can generate and manage test data for any scenario.

---

## 📌 Phase 6 Key Takeaways

- Test data must be covered, isolated, reproducible, and private
- Faker/seeded generation for repeatability; LLM for content with validation
- Factories reduce duplication; valid defaults + overrides
- Lifecycle: setup → use → teardown, even on failure
- Config via env/files; fail fast; no secrets in repo
- Docker/compose for reproducible envs; healthchecks; service names
- DB: migrations/seed/rollback/snapshot/API setup; beware FKs
- Mock external boundaries; test error/timeout paths
- Parity: balance cost vs realism; prioritize risk
- Validate data at multiple layers with clear errors/exit codes
- AI proposes; you decide/validate/protect PII

---
*Next: [Phase 7 — Advanced AI Testing](../phase-7-advanced.md)*
