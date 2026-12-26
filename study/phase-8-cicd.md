# Phase 8 — CI/CD & Scaling (Days 239–266)

> **Learner:** basic Java/C# + some manual QA, learning QA automation with AI for web/API/mobile.
> **Daily time:** ~2 hrs weekdays, 3 hrs weekends (a full CI project spans the phase).
> **Format per day:** 📖 Learn → 🧪 Hands-on → 🤖 AI Prompt → ✅ Self-check → 📝 Notes to write.
> **Stack assumption:** Python + pytest (+ Playwright for web/API, Appium for mobile), GitHub Actions, Allure, JUnit XML, Docker.

**Phase goal:** tests run automatically on every change, fast enough to trust; reports reach the people who need them; flaky tests are contained, not ignored; and you can explain and tune every minute of CI cost.

---

## Day 239 — CI/CD Fundamentals and Pipeline Anatomy

### 📖 Learn
CI = every push/PR builds and tests automatically; CD = repeatable delivery/deploy. A pipeline is a directed graph of stages: commit → build → unit/integration tests → package artifact → deploy to environment → smoke/acceptance → notify. Principles: fast feedback (PR feedback ideally <10–15 min), trustworthy (a red build must mean something), reproducible (same commit → same result), isolated (no shared mutable state), observable (logs, timings, artifacts). CI proves; CD delivers — a green pipeline still needs risk-based deploy decisions. A **runner** is the machine/agent executing jobs; an **artifact** is a file bundle (build output, report) shared between jobs or downloaded later. Java/C# mapping: Maven/Gradle lifecycle and `dotnet test`/NuGet feed vs a CI server (Jenkins, Azure DevOps, GitHub Actions) triggered by SCM events; a pipeline stage ≈ a build phase/step; a step ≈ one CLI invocation. Manual QA lesson: your charters become smoke/regression suites on every change — but exploratory testing still needs a human.

**Deliverable:** a one-page pipeline diagram for your project: stages, owner, target duration, and what "passed" means for each.

### 🧪 Hands-on
1. Create (or use) a tiny Python app with pytest tests. `git init`, commit, push to GitHub.
2. Add `.github/workflows/ci.yml` (below), push, open the **Actions** tab.
3. Read one run: job log, total duration, and the exact command that failed/passed.

Correct result: job queued → in progress → success, logs showing install and test output.

Safety: no real secrets in the repo — use `secrets.*` or placeholders like `YOUR_TOKEN_HERE`.

```yaml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest -q
```

Action major versions change (`checkout@v4`, `setup-python@v5` are the era's majors); verify current versions in the marketplace/docs before pinning.

### 🤖 AI Prompt
```
You are a CI/CD coach for a QA automation learner. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain CI/CD and pipeline anatomy (stages, runners, artifacts, fast feedback, trust) in ~250 words, plus a table: Stage | Purpose | Typical tools | What "pass" means. Then give a minimal GitHub Actions YAML that runs pytest on push/PR and annotate each key line. Finally give a hands-on exercise: tiny Python+pytest repo, workflow, push, and describe what a successful run looks like and the first-run failures to expect. Ask me clarifying questions first if ambiguous. Tell me how to verify action versions rather than inventing them.
```

### ✅ Self-check
1. CI vs CD? *(CI = automated build/test on change; CD = repeatable delivery. CI does not make a deploy safe by itself.)*
2. Why must a red build be trustworthy? *(People stop trusting signals, then bypass or ignore the pipeline.)*
3. Artifact vs log? *(Artifact = durable output bundle for later use; log = execution transcript, often retained only briefly.)*

### 📝 Notes to write
- My pipeline diagram with target durations
- PR-fast target vs nightly-full target
- Definition of "passed" per stage

---

## Day 240 — GitHub Actions Workflow Structure and YAML Anatomy

### 📖 Learn
A workflow = a YAML file under `.github/workflows/`, triggered by an event, containing one or more **jobs**. Each job runs on one runner and has **steps** (sequential) or parallel branches. Key keys: `name`, `on` (triggers), `permissions` (token scope, least privilege), `env`/`jobs.<id>.env` (non-secret variables), `runs-on`, `timeout-minutes`, `steps[]`. A step is either `uses:` a marketplace action (a packaged action, often a Docker/JS action) or `run:` a shell command. `needs:` orders jobs; `if:` conditionally skips; `with:` passes inputs to an action; `shell` can change the default. Expressions use `${{ }}`; contexts include `github`, `env`, `secrets`, `runner`, `matrix`. YAML gotchas: indentation is significant, `on` can be parsed as boolean by some linters (quote it if a tool complains), and `${{ }}` is evaluated before the shell runs — never interpolate untrusted input into `run:` (script injection). Java/C# mapping: a workflow ≈ a pipeline definition in Jenkins/ADO; a job ≈ a stage agent; a step ≈ a task/PS script; `uses:` ≈ a marketplace/tool task; `needs:` ≈ dependency ordering.

**Deliverable:** a commented `ci.yml` where every key is explained in your own words.

### 🧪 Hands-on
Write this, then deliberately break it (wrong indentation, unknown key) and observe the validation error:

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Install
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Test
        run: pytest -q
```

Then add a second job `reports` with `needs: test` and an `if: always()` step that uploads a file — observe it runs even when the test job fails (that's why reports need `if: always()`).

### 🤖 AI Prompt
```
You are a GitHub Actions teacher. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain workflow vs job vs step vs action vs runner, and the YAML keys above, in ~250 words with a Java/C# analogy. Then annotate the sample YAML line by line, including permissions, timeout-minutes, and why reports need if: always(). Finally give me an exercise: create the YAML, run it, then break indentation and an unknown key and report the exact errors you see. Ask me clarifying questions first if ambiguous. Note that action versions change and tell me how to check them.
```

### ✅ Self-check
1. Difference between `uses` and `run`? *(Uses a packaged action; run executes a shell command.)*
2. Why least-privilege `permissions`? *(Limits blast radius if a workflow or dependency is compromised.)*
3. Why is interpolating PR text into `run:` dangerous? *(Script injection — untrusted input becomes code.)*

### 📝 Notes to write
- My annotated YAML glossary
- Injection example I now avoid
- Where `needs`/`if` change execution order

---

## Day 241 — Triggers, Event Filters, and Concurrency

### 📖 Learn
`on:` defines when a workflow runs: `push` (branches/tags/paths), `pull_request` (opened/synchronize/reopened; defaults), `schedule` (cron, UTC; can be delayed/disabled after inactivity on some plans), `workflow_dispatch` (manual with inputs), plus `workflow_call`, `repository_dispatch`, `issues`. Filters: `branches`/`branches-ignore`, `paths`/`paths-ignore`, and type filters (`types: [opened, ready_for_review]`). `pull_request` vs `pull_request_target` matters: the latter runs in the base-repo context with secrets and a write-capable token — only safe if you do NOT check out and execute untrusted PR code. `concurrency` cancels superseded runs for the same group (e.g., same PR), saving minutes and reducing confusion; `cancel-in-progress: true` is good for docs-only pushes, risky for long deploys. `workflow_dispatch` inputs let you choose suite/environment manually. Practical rule: cheap triggers often (push to main, every PR), expensive ones rarely (nightly full suite, schedule), and path filters to skip docs-only changes. Java/C# mapping: triggers ≈ build-server hooks/commit triggers; concurrency ≈ a mutex/serialized job queue.

**Deliverable:** a trigger matrix for your repo: event | branches/paths | what runs | why.

### 🧪 Hands-on
1. Add `paths-ignore: ["**.md", "docs/**"]` to the PR trigger and push a docs-only change — confirm no/short run.
2. Add `workflow_dispatch` with an input `suite: [smoke, full]`, and a job step that echoes it via `github.event.inputs.suite` (or `inputs.suite` in reusable workflows).
3. Add `concurrency: {group: "${{ github.workflow }}-${{ github.ref }}", cancel-in-progress: true}` and push twice quickly to one PR; observe cancellation.

Correct result: docs-only push shows skipped/no workflow; the rapid second run cancels the first; manual run exposes the input.

Safety: keep `pull_request_target` out of your learning repo unless you understand the trust boundary; never run untrusted PR code with secrets.

### 🤖 AI Prompt
```
You are a CI triggers consultant. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain GitHub Actions triggers and filters (push, pull_request, pull_request_target, schedule, workflow_dispatch, paths/branches/types) and concurrency in ~250 words, including the security difference between pull_request and pull_request_target. Give a table: Trigger | Use case | Caution. Then give a hands-on exercise: add path filters, a manual dispatch input, and concurrency cancellation; describe what to observe. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why is `pull_request_target` risky? *(Runs with base-repo secrets/token; executing PR code there can leak them.)*
2. What does concurrency cancellation buy? *(Fewer wasted minutes and less queue confusion.)*
3. Why path-filter docs changes? *(Cheap feedback without burning minutes on non-code edits.)*

### 📝 Notes to write
- My trigger matrix
- One security rule I'll follow
- When I'd cancel vs queue

---

## Day 242 — Jobs, Steps, Artifacts, Needs and Expressions

### 📖 Learn
Jobs run in parallel by default unless `needs:` creates a dependency; within a job, steps run sequentially and share the workspace/filesystem. `actions/upload-artifact@v4` packages files for later download; `actions/download-artifact@v4` fetches them (use `pattern`/`merge-multiple` when multiple jobs produce artifacts). Artifacts are not caches: they're for outputs/reports, have retention limits, and transfer between jobs has a cost/time. Expressions: `github.ref`, `github.event.action`, `github.run_id`, `runner.os`, `matrix.*`, `failure()`, `success()`, `always()`; `if:` supports status functions. `env` is job/step scoped and can be set from `github`/`vars`; `secrets` are only referenced, not printed. Matrix/needs outputs: a job can output values (`outputs:`) that dependents read via `needs.<job>.outputs.<name>` — useful for passing test counts or shard lists. Caution: artifact names in v4 must be unique per upload (one artifact name per job/artifact), and large artifacts slow pipelines.

**Deliverable:** a 2-job workflow (test → report) that passes a result summary via output and uploads a JUnit XML artifact even on failure.

### 🧪 Hands-on
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    outputs:
      summary: ${{ steps.sum.outputs.summary }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12", cache: pip}
      - run: pip install -r requirements.txt
      - id: sum
        if: always()
        run: |
          pytest --junitxml=report.xml -q || true
          echo "summary=$(grep -c '<testcase' report.xml || true)" >> "$GITHUB_OUTPUT"
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: junit
          path: report.xml
          if-no-files-found: warn
  report:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v4
        with: {name: junit}
      - run: ls -l && head -n 5 report.xml
```

Correct result: `report` runs even if tests fail and prints the artifact; the output shows the test count. (`grep -c` counts testcase elements; adjust to your JUnit format.)

### 🤖 AI Prompt
```
You are a CI workflow designer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain jobs vs steps, needs/ordering, artifacts vs caches, outputs between jobs, and common expression/if patterns in ~250 words with a Java/C# analogy (dependency graph vs build order). Then annotate the sample YAML above and point out what breaks if the test job fails. Finally give me an exercise: wire test→report with an output and an artifact uploaded on failure; tell me exactly what to check. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Do jobs in a workflow run in parallel by default? *(Yes, unless needs links them.)*
2. Artifact or cache for reports? *(Artifact for deliverables/reports; cache for speeding dependency restores.)*
3. Why upload reports with `if: always()`? *(You need evidence when tests fail.)*

### 📝 Notes to write
- My job graph diagram
- One artifact/cache decision and why
- Output I'd pass to another job

---

## Day 243 — Secrets, Environments, OIDC and CI Security

### 📖 Learn
Secrets live in GitHub (repo/org/environment secrets) or a secret manager, referenced as `${{ secrets.NAME }}`; they're masked in logs but masking is not a guarantee against derived values (use `::add-mask::` for computed values). Never echo them, put them in `run:` arguments that land in process lists, or commit `.env`. **Environments** add protection rules (required reviewers, deployment branches, wait timers) and environment-scoped secrets — useful for staging/prod gates. Prefer **OIDC** (`permissions: id-token: write`) so cloud workflows assume a short-lived role instead of storing long-lived cloud keys; configure the cloud trust policy to restrict repo/branch. Fork PRs get a read-only token and no secrets (for `pull_request`), which is why tests needing credentials need a different strategy (e.g., synthetic credentials, or maintainer-triggered workflows). Also: pin third-party actions to a commit/SHA for high-risk pipelines, review action updates, enable secret scanning, and keep `permissions: contents: read` by default. Java/C# mapping: secrets ≈ environment variables/user secrets/Key Vault; environment ≈ deployment slot with approval gate; OIDC ≈ managed identity/workload identity instead of a stored connection string.

**Deliverable:** a secrets/environment plan: which credential, where stored, who approves, and what breaks if it leaks.

### 🧪 Hands-on
1. Add a repo secret `DEMO_TOKEN` (fake value `dummy-token-123`) and a workflow step that writes `${{ secrets.DEMO_TOKEN }}` to `$GITHUB_OUTPUT`? No — instead print length only: `echo "token length: ${#DEMO_TOKEN}"` with `env: DEMO_TOKEN: ${{ secrets.DEMO_TOKEN }}`. Confirm it is masked.
2. Create an environment `staging` with a required reviewer; add a job `environment: staging` with `needs: test`; attempt the run and observe the approval wait.
3. Try the same secret in a fork PR and observe unavailability/limited permissions (document behavior, don't exploit).

Safety: use dummy values in learning repos; never paste real credentials into AI tools; rotate anything accidentally committed (and assume it is compromised).

### 🤖 AI Prompt
```
You are a CI security engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain secrets vs environments vs OIDC in ~250 words with a Java/C# analogy (env vars/Key Vault vs managed identity), plus a table: Control | Problem it solves | Limitation. Then give a hands-on exercise: create a dummy secret, an environment with required reviewer, and a job using OIDC-style id-token permission; describe what you'd observe and how to avoid logging secrets. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why OIDC over long-lived cloud keys? *(Short-lived, scoped credentials; no static secret to leak/rotate.)*
2. Why don't fork PRs get secrets? *(Protect maintainers from malicious PR exfiltration.)*
3. Is masking enough? *(No — derived/encoded values can bypass it; avoid printing secrets.)*

### 📝 Notes to write
- My credential inventory (what/where/owner)
- Environment approval gate I'd use
- One OIDC use case

---

## Day 244 — Caching Dependencies and Build Speed

### 📖 Learn
Caching stores a keyed snapshot of files (e.g., `~/.cache/pip`, `node_modules`, Playwright browser binaries) to avoid re-downloading/rebuilding. `actions/setup-python`'s `cache: pip` handles pip automatically with a dependency hash; `actions/cache` is generic. Good key: OS + package manager + hash of lockfile/requirements, e.g. `${{ runner.os }}-pip-${{ hashFiles('**/requirements*.txt') }}`, with `restore-keys` for partial hits. Accuracy vs speed: too coarse a key → stale/wrong artifacts (bad); too fine → always misses (slow). Browser binaries are large: caching them helps Playwright runs but must match the Playwright version (`playwright install` with the pinned version), and cache poison/cache-scoping rules matter. Caches are immutable once written (a new key creates a new cache); restore keys fall back. Don't cache anything secret or build output that must be reproducible; don't cache into a place that weakens integrity. Java/C# mapping: NuGet `~/.nuget/packages`, Maven `~/.m2/repository`, MSBuild/obj-bin — caches mirror local package folders; a lockfile hash ≈ `packages.lock.json`/`packages.lock` style determinism.

**Deliverable:** a before/after timing table: clean run vs cached run, with the key used.

### 🧪 Hands-on
1. Run the workflow twice on the same commit-ish changes; note "Cache restored from key" in the setup step and compare durations.
2. Change a dependency version and confirm the key changes (miss).
3. Add `actions/cache` manually for `~/.cache/pip` with the key pattern above and compare with `cache: pip` (choose one approach, don't double-cache).

Correct result: second run faster; dependency miss after lockfile change; no stale code mixed into tests.

Safety: never cache credentials or `.env`; be careful with caches on public repos (any branch can restore some scopes — understand default cache scope).

### 🤖 AI Prompt
```
You are a CI performance coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain caching in GitHub Actions (setup-python cache, actions/cache, keys, restore-keys, cache scope, browser binaries, what not to cache) in ~250 words with a Java/C# analogy (NuGet/Maven local folders) and a table: Cache | Path | Key basis | Caution. Then give a hands-on timing exercise (two runs, dependency change, optional manual cache) and what a correct result looks like. Ask me clarifying questions first if ambiguous. Note action/plugin versions change.
```

### ✅ Self-check
1. Why is a lockfile hash a good cache key? *(It captures actual dependency inputs, not just the file name.)*
2. Too coarse vs too fine key? *(Coarse risks stale/wrong restores; fine risks misses.)*
3. Should build output be cached? *(Usually no — artifacts are for outputs; caching derived build state can hide non-reproducibility.)*

### 📝 Notes to write
- My cache key pattern
- Measured before/after timings
- What I deliberately do not cache

---

## Day 245 — Matrix Builds Across Browsers/OS/Versions

### 📖 Learn
`strategy.matrix` expands one job definition into multiple jobs (e.g., chromium/firefox/webkit, ubuntu/windows/macos, Python 3.11/3.12). Each combination gets `matrix.<var>` context and a unique job name; use `include`/`exclude` to add or remove combinations. `fail-fast: false` lets all combinations finish so you see the full failure picture; `max-parallel` limits concurrency (cost/queue). Matrices are ideal for compatibility questions: "does it break on Firefox?" Not for everything — they multiply minutes (and cost) by the combination count, so keep the matrix to axes that matter and put heavy cross-product coverage in nightly/scheduled runs. For Playwright, the built-in `--project` config and browser binaries matter; for pytest, parametrize locally but run matrix jobs in CI for isolation. Java/C# mapping: matrix ≈ a build matrix in Azure Pipelines/`dotnet test` matrix or a Maven combination build; `include/exclude` ≈ conditional inclusions in a multi-target build.

**Deliverable:** a matrix plan: axes, values, combination count, where each runs (PR vs nightly), and expected cost.

### 🧪 Hands-on
1. Add a matrix over `browser: [chromium, firefox]` (only if Playwright projects exist) or over `python-version: ["3.11", "3.12"]` for a pure pytest repo.
2. Set `fail-fast: false` and `max-parallel: 2`.
3. Add an `include` entry that adds a tag like `experimental: true` for one combination, and print `${{ matrix.browser }}/${{ matrix.python-version }}`.

Correct result: N jobs appear; a failure in one doesn't cancel the others when `fail-fast: false`; logs show the exact combination.

Safety: don't let a matrix accidentally multiply to hundreds of jobs; check cost/limits; secrets are per-job (do not assume one job's secrets are shared unnecessarily).

### 🤖 AI Prompt
```
You are a CI test-matrix advisor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain GitHub Actions matrix builds (axes, include/exclude, fail-fast, max-parallel, cost) in ~250 words with a Java/C# build-matrix analogy, plus a table: Axis | When to use | When not to use. Then give a hands-on exercise: add a 2-axis matrix, observe job naming/fail behavior, and decide what belongs in PR vs nightly. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why `fail-fast: false` for test matrices? *(See all failures instead of stopping early.)*
2. Main risk of matrices? *(Cost/time explosion from combination count.)*
3. One include use case? *(Add metadata/tag to a specific combination without duplicating the job.)*

### 📝 Notes to write
- My matrix axes and combination count
- PR vs nightly split
- Cost estimate (jobs × minutes)

---

## Day 246 — Test Sharding, Parallelism, and Suite Tiering

### 📖 Learn
Parallelism runs tests simultaneously; **sharding** splits the suite across multiple jobs/machines, each running a disjoint slice (e.g., shard 1/4). Tools: pytest-xdist (`pytest -n auto`) parallelizes within one process/machine (workers share nothing important; watch shared DB/files/ports), while CI sharding runs separate jobs that can be on separate runners. Playwright has built-in `--shard=1/4` and worker control; pytest needs a plugin or manual partitioning (e.g., `pytest-shard` or split by file/node id via env/args) — verify the plugin's current behavior. Sharding requires that tests be independent and that you merge results afterwards (per-shard reports + aggregate). Tiering: smoke (minutes, PR), regression (30–60 min, merge/mergequeue), nightly/full (broad, cross-browser/OS, scheduled). Rule: parallelize where tests are isolated; don't "fix" shared-state flakiness with more workers. Speedup is not linear — startup, resource contention, and I/O dominate; too many shards can be slower and costlier. Java/C# mapping: xdist ≈ parallel test tasks/`dotnet test` parallelism; shard ≈ splitting a test suite across agents; test tiers ≈ smoke/regression suites in a build pipeline.

**Deliverable:** a tiering table: Suite | Target runtime | When it runs | Shard strategy | Report merge.

### 🧪 Hands-on
1. Time `pytest -q` then `pytest -q -n auto` (install `pytest-xdist`) on your repo; record wall time and note any flakiness/shared-state failures.
2. If using Playwright, run `--shard=1/4` and `--shard=2/4` locally (or in a matrix) and combine reports.
3. Create a `smoke` marker (`-m smoke`) and run only that on PR; full suite nightly.

Correct result: parallel/sharded runs show comparable total pass/fail sets; runtime drops or plateaus; any new failures are investigated as isolation issues, not "fixed" by disabling.

Safety: parallel runs against shared dev data cause collisions — use isolated schemas/users or mocks; never parallelize destructive migrations.

### 🤖 AI Prompt
```
You are a test scaling engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain parallelism vs sharding, pytest-xdist vs CI sharding, Playwright --shard, result merging, and suite tiering (smoke/regression/nightly) in ~250 words with a Java/C# analogy, plus a table: Approach | Scope | Best for | Risk. Then give a hands-on exercise: measure single vs parallel, add smoke marker and nightly full suite, and describe how to merge reports. Ask me clarifying questions first if ambiguous. Note plugin versions and syntax change.
```

### ✅ Self-check
1. Why can more workers slow things down? *(Resource contention, startup overhead, shared dependencies.)*
2. What must be true for safe sharding? *(Tests are independent; results can be merged; shared resources are isolated.)*
3. What belongs on every PR? *(Fast smoke/high-value tests, not the entire long suite.)*

### 📝 Notes to write
- My tiering table
- Measured speedup (or lack of it)
- Shared-state risks I must isolate
---

## Day 247 — Allure Reporting in CI

### 📖 Learn
Allure is a reporting layer: the test framework writes results (steps, attachments, durations, statuses, categories) into `allure-results`; a report generator renders them into a browsable site with overview, suites, trends, history, and environment info. With Python, `allure-pytest` integrates via pytest (`--allure-results-dir`, annotations like `@allure.step`, attachments). In CI you must: run tests with results enabled, upload `allure-results` as an artifact, then generate/publish the report (Allure CommandLine `allure generate`, or a pinned Action/container — verify current tooling; Allure has had version/tooling churn). Publish to a stable location (CI artifact, Pages, or a report server) so history/trends work; history typically needs shared storage/backend, not just a fresh artifact per run. Practical: attach screenshots/traces on failure, add environment info (branch, commit, browser, env), and use categories/trends to spot regressions. Caution: huge attachments bloat artifacts; retention vs audit needs a decision. Java/C# mapping: Allure ≈ a reporting plugin for xUnit/NUnit (Allure has .NET/Java integrations) — same idea: framework emits results, a renderer presents them.

**Deliverable:** a workflow that publishes an Allure report on every PR/main run and a one-paragraph "what to look at first" guide.

### 🧪 Hands-on
1. `pip install allure-pytest`; run `pytest --allure-results-dir=allure-results -q`; confirm the directory has JSON result files.
2. Generate a report locally with Allure CommandLine (`allure generate allure-results -o allure-report --clean`; install the CLI via the official release or your platform's package) and open it.
3. In CI, add a job/step that uploads `allure-results` as an artifact `allure-results` with `if: always()`, then a report step (CLI or a pinned Action) gated on test completion (`if: always()`), and link it from the run summary/summary page if available.

Correct result: report opens, shows your tests, failures include messages/attachments, and the artifact is downloadable. If history/trends are empty, that's expected without shared history storage — note it.

Safety: don't upload secrets; redact attachments (tokens in URLs, PII); set retention intentionally.

### 🤖 AI Prompt
```
You are a test reporting engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain Allure results vs report vs history/trends, how allure-pytest integrates, what to attach on failure, and how to publish in CI with artifacts/generation, in ~250 words with a Java/C# plugin analogy. Then give a hands-on exercise: enable Allure locally, run tests, upload results in CI, generate/publish, and describe what a correct report contains plus common failure modes (no results, empty history, secret leakage in attachments). Ask me clarifying questions first if ambiguous. Note tooling/action versions change.
```

### ✅ Self-check
1. Results vs report? *(Results = raw machine-readable data; report = rendered UI.)*
2. Why can history be empty? *(Each run's artifact is isolated; history needs shared storage/backend.)*
3. What must never be in attachments? *(Secrets, credentials, unnecessary PII.)*

### 📝 Notes to write
- My Allure setup and publish path
- What I attach on failure
- History strategy (or why none)

---

## Day 248 — JUnit XML and PR Comments

### 📖 Learn
JUnit XML is a universal test-result format; pytest emits it with `--junitxml=report.xml`. GitHub doesn't render XML natively, so CI uses an Action/step to parse it and create **check annotations** and/or a **PR comment** with totals, failures, and links. Popular report Actions (e.g., dorny/test-reporter, mikepenz/action-junit-report — verify current versions/behavior) need `permissions: checks: write` and/or `pull-requests: write`, and `if: always()` so reporting runs when tests fail. Design the comment to be useful: totals (passed/failed/skipped/flaky), top failures with file/line and short message, artifact links, and a link to the full log/report. Avoid dumping raw logs (noise, secrets). Fork PRs: write permissions may be limited — a comment may not post; use check annotations where possible or a maintainer-triggered flow. Cost/noise: many comments on every push are spammy; update one comment or post on state change. Java/C# mapping: JUnit XML ≈ NUnit/xUnit result files; a report Action ≈ a build-server plugin that publishes test results to the PR/board.

**Deliverable:** a PR-visible summary (counts + failures) generated by CI, with the full report attached.

### 🧪 Hands-on
1. Run `pytest --junitxml=report.xml -q` locally; open the XML and identify `<testcase>` entries, failure messages, and counts.
2. Add a report step with a JUnit Action (pin a major version you verify) after tests with `if: always()` and the required permissions; open a PR and confirm the check/comment appears.
3. Deliberately fail a test and confirm the report still posts and shows the failure; then fix it and confirm it updates/hides appropriately.

Correct result: PR shows pass/fail summary and failing test names; log/report link works. If nothing appears, check permissions, event type (fork PR), and whether the action ran with `if: always()`.

### 🤖 AI Prompt
```
You are a CI reporting specialist. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain JUnit XML, CI report Actions, PR comments vs check annotations, permissions, fork-PR limitations, and how to avoid comment spam in ~250 words with a Java/C# (NUnit/xUnit) analogy. Then give a hands-on exercise: produce JUnit XML, publish a summary with if: always(), fail a test on purpose, and verify what the PR shows. Ask me clarifying questions first if ambiguous. Tell me how to verify action versions and permissions.
```

### ✅ Self-check
1. Why `if: always()` on reporting? *(Reporting must run even when tests fail, or failures go unseen.)*
2. Why can fork PRs not comment? *(Token permissions/secrets are restricted for security.)*
3. One spam-avoidance technique? *(One updated comment / post only on change or nightly.)*

### 📝 Notes to write
- My PR summary format
- Permissions I granted and why
- Fork-PR fallback plan

---

## Day 249 — Flaky Test Quarantine in CI

### 📖 Learn
A flaky test passes/fails without code changes. Detect: rerun failed tests (`--reruns` via pytest-rerunfailures is a retry, not a fix), compare repeated runs, track fail rates per test, and inspect logs/traces for timing/shared state/network. Quarantine: move the test out of the blocking suite (marker/`@pytest.mark.quarantine`, separate job, or a tracked list) so it stops blocking merges, while keeping it visible and owned. Retries in CI (`nick-fields/retry`, shell loop, or plugin) can keep a team moving but **hide** flakiness; limit retries to known-tolerant cases and always report retries as a metric. GitHub Actions has no built-in per-step retry key — use an action or explicit loop. Process: owner, issue link, quarantine date, re-entry criteria (fixed, stable across N runs), and a scheduled job that reports quarantined tests. Don't delete tests silently; don't quarantine everything (that's no suite). Java/C# mapping: flaky ≈ intermittent test/CI issue; quarantine ≈ excluding a test from the critical build with a ticket; retry ≈ build-retry policy in Jenkins/ADO (must be audited).

**Deliverable:** a quarantine registry: test, reason, owner, ticket, date, re-entry criteria; plus a CI job/report that lists quarantined tests.

### 🧪 Hands-on
1. Introduce/choose a timing-dependent test (e.g., fixed `sleep` or shared port) and reproduce intermittent failure with repeated local runs.
2. Add a marker `@pytest.mark.quarantine` (or a `quarantine.txt` list) and configure the PR job to exclude it (`-m "not quarantine"`) while a separate nightly job runs it and reports.
3. Add a retry only for a narrowly scoped case (or none), and print/report retry counts. Open an issue with the log; set a review date.

Correct result: PR stays green without hiding the problem; quarantined test is reported separately with owner/date; no silent deletion.

Safety: retries must not mask security/robustness failures; quarantine is temporary and tracked, not permanent.

### 🤖 AI Prompt
```
You are a flaky-test engineering coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain detecting flakiness, retries vs fixes, quarantine design, ownership/re-entry criteria, and CI reporting in ~250 words with a Java/C#/build-pipeline analogy, plus a table: Approach | Hides problems? | When acceptable. Then give a hands-on exercise: reproduce a timing flake, mark/exclude it from PR, run it separately nightly, and set up tracking. Ask me clarifying questions first if ambiguous. Note that CI retry mechanisms vary and GitHub Actions lacks a built-in retry key.
```

### ✅ Self-check
1. Why can retries be harmful? *(They hide real intermittency and can mask product defects.)*
2. What makes quarantine safe? *(Visible, owned, dated, measured, with re-entry criteria.)*
3. First thing to check in a flake? *(Timing/order/shared state/network — reproduce with logs/traces.)*

### 📝 Notes to write
- My quarantine entry (test/reason/owner/date)
- Retry policy (or none) and why
- Flake metric I'll track

---

## Day 250 — Docker-Based Test Runners

### 📖 Learn
Docker gives a reproducible test environment: an image with OS, runtimes, browsers, and dependencies; a container is an isolated instance from that image. Benefits: parity between dev/CI, consistent browsers/tools, easy clean teardown, and packaging the toolchain. Costs/complexity: image build time, size, caching, platform/arch differences, network/DB services, and browser sandboxing/privilege requirements. In CI you can (a) use a prebuilt image (`mcr.microsoft.com/playwright` images for Playwright browsers — pin the tag to your Playwright version), (b) build your own test image from a Dockerfile, or (c) run jobs inside a container (`container:` in Actions) with service containers for DB/mocks. For mobile, Android emulators/devices are heavier; device clouds are a separate cost/complexity decision. Practical pattern: Dockerfile installs deps and copies tests (or mount them), run pytest with `--junitxml`/Allure, write outputs to a mounted volume or artifact. Java/C# mapping: Docker image ≈ a build/runtime image (like a CI agent image), container ≈ a task instance; compose ≈ multi-service local/CI topology.

**Deliverable:** a working `Dockerfile` + run command that executes your pytest suite and produces JUnit/Allure output outside the container.

### 🧪 Hands-on
1. Write a minimal Dockerfile: base Python image, install requirements, copy tests (or keep code mounted), `CMD ["pytest","-q"]`.
2. Build: `docker build -t qa-tests:local .`; run: `docker run --rm -v "$PWD/out:/out" qa-tests:local` (adjust output paths to `/out`).
3. Try Playwright: use the official Playwright image tag matching your Playwright version and run a small browser test; confirm browsers are present.

Correct result: tests run identically in container and locally (or differences are explained); report files appear in `out/`.

Safety: don't mount the Docker socket into untrusted builds; don't bake secrets into images (use runtime secrets/env); pin base/image versions; keep images lean; be aware mobile/emulator needs are different.

### 🤖 AI Prompt
```
You are a container/QA tutor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain Docker for test runners (image vs container, prebuilt vs built images, services, outputs/volumes, secrets, version pinning) in ~250 words with a Java/C# build/runtime analogy, plus a table: Approach | Reproducibility | Complexity | Best for. Then give a hands-on exercise: Dockerfile + build/run for pytest with JUnit output, and a Playwright browser-image check; describe success and common pitfalls (versions, permissions, secrets). Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why pin image/tag versions? *(Reproducibility; unpinned tags change under you.)*
2. Where should secrets come from at runtime? *(Runtime env/secret manager, not image layers.)*
3. One Docker downside in CI? *(Build/caching complexity and size, or platform/emulator constraints.)*

### 📝 Notes to write
- My Dockerfile approach (prebuilt vs custom)
- How outputs leave the container
- Secrets/version rules I'll follow

---

## Day 251 — Monitoring, Alerting, and Pipeline Observability

### 📖 Learn
CI observability answers: is the pipeline healthy, is it getting slower, are failures real, and are we being alerted at the right time? Metrics: run success rate, duration (p50/p95), queue/wait time, flake rate, retry counts, cost per run, test counts, and coverage (if used). Sources: CI API/CLI (`gh run list`/`gh run view` patterns), job logs, test reports, artifact metadata; external dashboards can ingest these. Alerting: route by severity and owner — build breaker (main red), repeated flakes, duration regression, credential/action failures, cost spikes. Use webhook integrations (e.g., Slack) with a secret URL and a small script step that posts only on thresholds/events; avoid alert storms (aggregation, dedup, quiet hours). Distinguish CI problems (runner/action/secrets) from product failures (tests/red builds) and from environment issues. Runbooks: what to check first, how to re-run, how to cancel, who to notify. Java/C# mapping: CI monitoring ≈ build-server dashboards/alerts; alert rules ≈ health checks/monitors; runbook ≈ incident playbook.

**Deliverable:** a metrics table with thresholds + an alert route (who/what/when) for your repo.

### 🧪 Hands-on
1. Collect baseline metrics for ~10 runs: success rate, median/p95 duration, retries. (Use the Actions UI/API or `gh` if available.)
2. Add a notification step on failure (or on duration > threshold) that posts a short message with run link and top failure, using a webhook secret; verify it fires and does not leak secrets.
3. Write a 5-step runbook: "PR red → check → re-run only failed → if flake → quarantine; if real → fix."

Correct result: alert arrives with actionable context; false alarms are tunable; runbook is usable by someone else.

Safety: webhook URLs are secrets; don't commit them; test with a dummy channel/mention; avoid posting full logs.

### 🤖 AI Prompt
```
You are a DevOps/QA monitoring advisor. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain CI observability and alerting (metrics, thresholds, severity, dedup, runbooks, distinguishing CI vs product failures) in ~250 words with a Java/C# ops analogy, plus a table: Signal | Threshold idea | Action | Owner. Then give a hands-on exercise: baseline metrics, one failure notification, and a runbook; describe correct behavior and alert-noise risks. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why p95 rather than only average duration? *(Tail latency affects most people's wait; averages hide slow runs.)*
2. How do you tell a CI outage from a product regression? *(Reproduce/rerun, check runner/action/logs, compare scope.)*
3. Alert storm prevention? *(Aggregation/dedup, thresholds, ownership, scheduled digests.)*

### 📝 Notes to write
- My metrics and thresholds
- My alert route and owner
- My runbook (5 steps)

---

## Day 252 — Cost Optimization in CI

### 📖 Learn
CI cost is driven by machine-minutes (and sometimes storage/artifacts), multiplied by runner cost multipliers (e.g., macOS/Windows typically cost more than Linux on hosted plans — check current pricing/plan limits; public repos often have different free usage). Levers: fewer unnecessary runs (path filters, concurrency cancellation), smaller/faster suites (smoke on PR, full nightly), caching, matrix minimization, `timeout-minutes` to cap waste, artifact retention tuning, reusing workflows, and choosing runner sizes (larger/self-hosted only when they save total time/cost — self-hosted adds maintenance/security). Also: avoid re-running everything when only a subset changed; don't upload huge artifacts; combine jobs when startup dominates; use `npm ci`/`pip` caching and lockfiles. Cost per useful signal matters: a fast suite with high signal beats a cheap suite nobody reads. Estimate: cost ≈ runs × minutes × runner rate (+ storage), so reducing 10-minute runs by 40% can be as impactful as halving the number of runs. Java/C# mapping: CI minutes ≈ build agent hours/licensing; caching ≈ incremental build/obj-bin; self-hosted ≈ on-premise agents with upkeep.

**Deliverable:** a cost model for your pipeline: runs/week, minutes/run, assumed rate (placeholder), monthly estimate, and top 3 optimizations with expected savings.

### 🧪 Hands-on
1. Estimate current cost with placeholder numbers (e.g., 40 PR runs × 6 min + nightly 2 × 30 min) and state assumptions; verify your plan/limits rather than trusting a blog.
2. Apply two optimizations (concurrency cancel + path filters, or smoke-on-PR + nightly-full) and measure run counts/minutes over a few days.
3. Compare before/after and document the tradeoff (less coverage on PR vs speed/cost).

Correct result: a defensible estimate, measurable reduction, and an explicit coverage/cost tradeoff. If you can't measure yet, say so and define what you'd measure.

Safety: cost controls can accidentally skip required tests; never disable security scans or required checks to save minutes.

### 🤖 AI Prompt
```
You are a CI cost consultant. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain CI cost drivers (runner minutes/multipliers, storage, matrix, retries, artifacts) and optimizations (triggers, concurrency, tiering, caching, timeouts, retention, self-hosted trade-offs) in ~250 words with a Java/C# build-agent analogy, plus a simple cost formula and a table: Optimization | Expected saving | Coverage risk. Then give a hands-on exercise: build a cost model with placeholders, apply two optimizations, and measure/estimate the change. Ask me clarifying questions first if ambiguous. Tell me to verify current pricing/limits.
```

### ✅ Self-check
1. Why can fewer/slower runs cost more? *(Coverage/quality loss; sometimes reruns and delayed feedback cost more.)*
2. Best first optimization for most repos? *(Avoid duplicate runs: concurrency + path filters + tiering.)*
3. Self-hosted always cheaper? *(No — maintenance, security, scaling, and idle cost can outweigh savings.)*

### 📝 Notes to write
- My cost formula and assumptions
- Two optimizations and measured/estimated impact
- Coverage risk I accept

---

## Day 253 — Mini Project: CI Pipeline Scaffold (Web + API + Mobile Smoke)

### 📖 Learn
You're building one repo that runs web, API, and mobile smoke tests on PRs, with reports. Design first: repo layout (`tests/web`, `tests/api`, `tests/mobile`, `scripts`, `pytest.ini`/`pyproject.toml`), test tiers (`smoke` marker), and a workflow with jobs per suite (or one job with steps if fast). Mobile smoke often needs an emulator/device; if unavailable in your environment, use a documented "not run here" path (e.g., a mocked/Appium-lite check or a scheduled device-cloud job) rather than pretending it passed. Decide: one job with parallel steps vs separate jobs (isolation, parallelism, clearer failure attribution). Reports: JUnit per job + Allure where supported; artifacts on failure. Secrets: placeholders/env; mobile cloud credentials via secrets if used. Keep the first version boring and correct: checkout → setup → install → run smoke → upload reports → summarize. Deliverable: a working PR check that runs smoke tests and produces readable results; known gaps documented.

### 🧪 Hands-on
1. Create the layout and a `pytest.ini` with `markers = smoke: quick high-value checks`.
2. Add `tests/api/test_smoke.py` (2 health/route checks) and `tests/web/test_smoke.py` (Playwright: load page, expect title — use a public demo site or a local server).
3. Add `tests/mobile/test_smoke_smoke_placeholder.py` that is skipped with a clear reason unless `RUN_MOBILE=1` (document emulator/cloud requirement).
4. Workflow: three jobs (`api`, `web`, `mobile`) or one job; run `pytest -m smoke`; upload JUnit artifacts `if: always()`.

Correct result: PR check runs, API/web pass (or legitimately fail with a clear bug), mobile shows skipped with a reason, artifacts exist. If your environment can't run mobile, the deliverable is a documented blocker + plan, not a fake pass.

Safety: no real secrets; use local/mock services or public test endpoints you're allowed to hit; don't hammer third-party sites.

### 🤖 AI Prompt
```
You are a CI project architect. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: design a minimal GitHub Actions pipeline that runs web/API/mobile smoke tests on PRs: repo layout, test tiers, job structure (one vs many), reporting/artifacts, secrets placeholders, and how to handle mobile when no emulator/device is available. Give a skeleton YAML and a checklist of what "working" means. Then give me a hands-on plan for Day 253 with acceptance criteria and common failures. Ask me clarifying questions first if ambiguous. Note action versions change.
```

### ✅ Self-check
1. Why mark smoke explicitly? *(Fast, high-value subset on PRs; full suite later.)*
2. What if mobile can't run in CI? *(Document and skip with reason; don't fake a pass; plan device/cloud.)*
3. One job vs many jobs? *(Many for isolation/parallelism/clear attribution; one for simplicity/startup cost.)*

### 📝 Notes to write
- My repo layout and tiers
- Job structure decision
- Known gaps (mobile) + plan

---

## Day 254 — Mini Project: Sharding, Matrix, Caching, and Reports Wired

### 📖 Learn
Extend Day 253: add caching (pip/browsers), a small matrix only where it matters (e.g., Python versions or browser), sharding for the regression/nightly tier, and report aggregation (JUnit per shard + Allure where possible). Key design: PR = smoke (fast, maybe one job), merge/nightly = regression sharded across jobs with `fail-fast: false`, results merged for a single summary. Sharding by file/node groups is simpler than dynamic splitting; ensure each shard's artifacts are uniquely named and merged/downloaded with `pattern`. Watch out: matrix × shard explosion; caps (`max-parallel`); flaky attribution (which shard/test); and report merging (Allure results can be combined by copying result directories before generation; JUnit aggregation needs a tool/script). Keep secrets consistent across shards. Add `timeout-minutes` per job and a summary job that needs all shards and runs `if: always()`.

**Deliverable:** a pipeline where PR smoke is fast and nightly regression is sharded, with a combined summary and artifacts.

### 🧪 Hands-on
1. Add pip cache (`setup-python cache: pip`) and (if Playwright) browser install/cache strategy; measure PR time.
2. Add a nightly job matrix over 2 shards (or 4 if suite is big), each running a disjoint subset (e.g., `--shard` if supported, or file paths via env/args), `fail-fast: false`, `max-parallel: 2`.
3. Add a `summary` job `needs: [nightly]` (or shard jobs) `if: always()` that downloads artifacts and prints/creates a combined summary; upload merged results.

Correct result: shards cover all tests without overlap/duplication (verify counts), summary shows combined totals, failures are attributable, runtime is reasonable. Verify sharding coverage explicitly (collect test lists or counts) — a common bug is shards that silently drop tests.

Safety: shard jobs must not share mutable state; don't shard a single test that must run atomically; keep artifact names unique.

### 🤖 AI Prompt
```
You are a CI scaling engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: design sharding + matrix + caching for a web/API/mobile suite, including PR vs nightly tiers, artifact naming, result merging, and summary job with if: always(). Explain how to verify shards cover all tests and how to avoid flaky attribution problems. Give a skeleton YAML and a verification checklist. Then give me a hands-on exercise for Day 254 with acceptance criteria. Ask me clarifying questions first if ambiguous. Note tool/action versions change.
```

### ✅ Self-check
1. How do you prove sharding covers everything? *(Compare collected test counts/IDs against the full suite; no gaps/overlaps.)*
2. Why unique artifact names per shard? *(Artifact tools often can't merge same-named uploads across jobs.)*
3. Why a summary job with `if: always()`? *(You need results even when shards fail.)*

### 📝 Notes to write
- My sharding scheme + coverage proof
- Artifact/report merge plan
- Runtime and cost after changes

---

## Day 255 — Mini Project: Secrets, Environments, Approvals, Failure Handling

### 📖 Learn
Wire governance into the pipeline: repo/environment secrets, an environment for staging-like deploys or nightly runs with required reviewers, least-privilege `permissions`, and OIDC if cloud access is needed. Define failure handling: which failures block merge (required checks), which notify, how to rerun failed jobs, and how to handle flaky retries/quarantine. Branch protection/rulesets require checks to be deterministic — a job that is skipped conditionally can block merges unexpectedly, so design "required" jobs that always report a status. Add `timeout-minutes`, `concurrency`, and clear job names for readable checks. For deploys (if any), use manual approval and environment gates; don't auto-deploy from PRs. Document the trust model: what runs on fork PRs, what needs maintainer approval, what secrets are available. Java/C# mapping: environments/approvals ≈ deployment slots/change management; required checks ≈ branch policy/build validation.

**Deliverable:** a pipeline with: least-privilege permissions, at least one environment gate (or a documented plan), a rerun/runbook path, and a written trust/approval model.

### 🧪 Hands-on
1. Set `permissions:` to the minimum (e.g., contents: read; checks/pull-requests: write only where needed).
2. Create an environment `nightly` (or `staging`) with a required reviewer; attach it to the nightly job (or a deploy-like job) and observe the approval requirement.
3. Add a "status" job that always runs and reports success/failure summary for required checks; test by failing a test and by skipping a conditional job to see required-check behavior.

Correct result: approvals are requested when required; failures are visible; conditional skips don't leave required checks "pending" in a way that blocks (adjust required checks accordingly); logs are free of secrets.

Safety: required reviewers must be real; never use `pull_request_target` to run untrusted code with secrets; rotate any exposed credential; document who can approve.

### 🤖 AI Prompt
```
You are a CI governance/security engineer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: explain secrets scopes, environment protection/approvals, least privilege, OIDC, required checks and conditional-skip pitfalls, and failure handling/rerun/runbooks in ~250 words with a Java/C# deployment/change-management analogy, plus a table: Control | Purpose | Risk if misconfigured. Then give a hands-on exercise: add an environment gate, a always-reporting status job, and a trust model doc; describe what to verify. Ask me clarifying questions first if ambiguous.
```

### ✅ Self-check
1. Why can a conditional skipped job break required checks? *(Required checks expect a status; skipped/pending can block or mislead.)*
2. What's the risk of `pull_request_target` with PR code? *(Executing untrusted code with base-repo secrets/token.)*
3. What should a runbook include? *(Signal → checks → rerun/quarantine → owner → escalation.)*

### 📝 Notes to write
- My permissions/environment/approval model
- Required-check design decision
- Runbook (short)

---

## Day 256 — Mini Project: Review, Metrics, Documentation, Hardening

### 📖 Learn
Finish the project with review and evidence: inspect the workflow for correctness (triggers, needs, ifs, artifacts, permissions, caching, timeouts), measure metrics (duration, success/flake, cost proxy), document the pipeline (what runs when, how to read results, how to add a test, how to quarantine), and harden (pin/verify actions, secrets hygiene, concurrency, artifact retention, runner/platform notes). Add a short ADR (architecture decision record) for key choices (job structure, sharding, tiers) and a runbook. Review with fresh eyes: can a new teammate reproduce a failure from the docs? Are reports discoverable? Is mobile's unavailability explicit? Do not optimize cost by removing necessary gates. Portfolio value: a working pipeline + metrics + decisions + runbook is more credible than a long YAML.

**Deliverable:** a repo README section ("CI in 1 page"), a metrics table, a runbook, and a self-review issue/notes with fixes applied.

### 🧪 Hands-on
1. Run a checklist: triggers/filters correct; jobs need/if correct; reports upload on failure; permissions minimal; cache keys correct; timeouts set; artifacts retention set; no secrets logged.
2. Record metrics for ~5–10 runs (duration p50/p95, success rate, retries) and note one regression/improvement.
3. Write README/runbook/ADR; simulate a new user: follow only the docs to reproduce a red run and fix a deliberately broken test.
4. Apply 2 fixes from your review; re-run and confirm behavior.

Correct result: documented, reproducible pipeline; metrics honest (including what you didn't measure); hardening items closed or explicitly accepted with risk notes.

Safety: review for secrets/PII in artifacts/logs; don't expose internal URLs; keep dummy data in examples.

### 🤖 AI Prompt
```
You are a CI reviewer and technical writer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: review my pipeline (YAML, jobs, artifacts, permissions, caching, reports) for correctness, security, cost, and usability; give a table Issue | Severity | Why | Fix. Then help me write a 1-page README, a runbook, and a short ADR, plus a metrics template. Finally give me a "new teammate" test: what should they be able to do using only the docs? Ask me clarifying questions first if ambiguous. Note action/tool versions change.
```

### ✅ Self-check
1. What makes documentation "reproducible"? *(A new person can follow it to the same result without guessing.)*
2. Why review metrics honestly? *(Invented numbers undermine trust and decisions.)*
3. One hardening item that isn't cost/savings? *(Least privilege/secrets/action pinning/artifact hygiene.)*

### 📝 Notes to write
- My review table and fixes
- My 1-page CI README outline
- Open risks/accepted trade-offs
---

## Day 257 — Day in the Life: A Full PR Pipeline Run, End to End

### 📖 Learn
Follow one pull request from "push" to "decision": the run is created by the `pull_request` trigger, matching workflows are selected, jobs start in parallel unless `needs:` chains them, and each job goes queued → running → completed with a conclusion (success / failure / cancelled / skipped). Steps inside a job run in order. What you actually observe: the run header (event, branch, commit SHA, actor, run id, timing), each job's duration and conclusion, per-step logs, annotations/warnings, artifacts (uploaded after the job, usually with `if: always()`), and the checks/summary surface.

Define **expected** for your project before you look: a PR should run lint + unit + a smoke/integration subset, ideally with p50 under ~5–8 min, upload reports even when tests fail, and make the failure reason visible within the first ~30 seconds of the failing job. Then compare **observed vs expected** and classify every gap into one of four buckets: (a) infrastructure (queue time, cold runner, image pull), (b) configuration (wrong trigger, missing cache, wrong env/secret), (c) code/test (real failure, flake, missing dependency), (d) reporting (report generated but upload path wrong). Trace one failure across all views: log → annotation → artifact → rerun. Remember a rerun changes the clock (rerun failed jobs vs all jobs) and can hide flakiness, so record which you did. Java/C# mapping: pipeline ≈ a Jenkins/Azure DevOps run; job ≈ a stage; artifact ≈ build output/Report.zip; duration ≈ phase time; "rerun failed jobs" ≈ retry with a filter. Manual QA lesson: a report you cannot reproduce is a story, not evidence.

**Deliverable:** a run timeline for one PR — trigger → queue → each job/step with durations → artifacts → total — with expected vs observed for each and one hypothesis for the biggest gap.

### 🧪 Hands-on
1. Open a PR in your repo (or a scratch repo) that changes a test or workflow. In Actions, capture: event, branch/SHA, queued time, each job duration, total duration, conclusions.
2. For each job record: step count, slowest step, failure point (if any), artifacts present, and whether reports uploaded.
3. Reproduce the same commit locally (same install command, same Python/dependency versions, same env vars) and compare results and rough timings. Note what CI has that local does not: clean runner, locked versions, no local cache, different network/OS.
4. Open one artifact (JUnit XML, Allure result, Playwright HTML report) and confirm it shows the failing test with message/stack and screenshot/trace if configured.
5. Build an observed-vs-expected table with a verdict per gap, then choose the smallest experiment to test your hypothesis (e.g. disable cache, rerun failed jobs only, run on a fresh runner).

Correct result: a timeline you can defend, one clear bottleneck or failure class, and a hypothesis + test plan — not a rewrite.

Safety: redact tokens, emails, and internal hostnames from logs/screenshots before sharing. No real secrets in the repo — use GitHub Secrets and placeholders like `YOUR_TOKEN_HERE`. Never upload private test data.

### 🤖 AI Prompt
```
You are a CI/CD observability coach for a QA automation learner. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me do a structured "day in the life" review of one GitHub Actions PR run. List exactly what to capture (trigger, commit, queue/job/step durations, artifacts, conclusions), how to separate infrastructure vs configuration vs real test failures vs reporting gaps, and how to compare a clean local run with CI honestly (what differs, what does not). Give an observed-vs-expected table template with example rows, a decision rule for "fix the pipeline" vs "fix the code" vs "fix the reporting", and a short rerun/retest caution (reruns change timing and can hide flakiness). Output: (1) a capture checklist, (2) the table template, (3) 5 questions to ask before changing anything, (4) a 10-line runbook for reading a red PR run. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets; use placeholders and GitHub Secrets; redact tokens, emails, and hostnames.
```

### ✅ Self-check
1. Why is "observed vs expected" more useful than "it failed"? *(It localizes the gap to infrastructure, configuration, code, or reporting, and points to the cheapest next experiment.)*
2. What does a rerun change? *(Timing and flakiness visibility; rerunning only failed jobs may not reproduce ordering or shared-state issues.)*
3. Name two artifacts and what each proves. *(JUnit XML/Allure = results and trends; trace/screenshot/HTML report = reproducible evidence of the failure.)*

### 📝 Notes to write
- My run timeline for one PR
- My observed-vs-expected table and verdicts
- The one change I'll test first, and why

---

## Day 258 — Debugging a Failing Pipeline (Caching, Secrets, Browser Install, Sharding, Flaky Steps)

### 📖 Learn
A failing pipeline is a diagnosis problem, not a rewriting problem. Use a loop: reproduce with CI-like conditions → read the first failing step with surrounding logs → form one hypothesis → change exactly one thing → re-run → record the result. Before changing anything, check what changed recently: workflow YAML diff, lockfile/dependency versions, runner image/OS, secret rotation, action version, test code, data, environment. Fast triage by symptom:

| Symptom | Likely cause | First check | Fix / verification |
|---|---|---|---|
| Job fails before install/test, "cache not found" or warnings | Cache key/path mismatch, wrong `restore-keys`, stale cache | Cache step logs (hit/miss), key definition | Fix key (OS/version/deps hash); remember a cache is a speed optimization — tests must pass with an empty cache |
| Auth/permission failure, 401/403 | Secret not defined, wrong scope (repo vs environment vs job), missing `env:` passthrough, fork PR has no secrets | Which secret name is referenced; where it is used; trigger type | Define at the right scope; pass explicitly; do not use secrets for untrusted fork PRs; check `GITHUB_TOKEN` permissions |
| Browser fails: "Executable doesn't exist", missing shared libs, timeout downloading | Playwright/browser build mismatch with pinned version, missing `--with-deps`, OS/container difference | Playwright version vs browser build; OS; install step output | Pin compatible versions; install browsers+deps in CI (`python -m playwright install --with-deps chromium`); verify with a trivial launch test |
| Tests pass locally, fail in CI only | Env vars, locale/timezone, line endings, paths/spaces, case sensitivity, missing deps, headless differences | Diff env and file paths; run same command in a clean container | Make config explicit; normalize paths; pin deps; document the exact command |
| One shard fails, others pass | Test distribution not deterministic, shared state, ordering dependency, data collision | Shard assignment (`--collect-only` or config), logs per shard | Make selection deterministic; shard by stable test IDs/files; isolate data/accounts; check whether the failure follows the test or the shard |
| Intermittent red/green, retries make it green | Timing, sleeps, shared DB/account, parallel contention, network, timezone, order | Rerun same commit several times; run failed test alone | Measure flake rate; fix root cause; quarantine with an owner and deadline; be careful with blanket retries |

Specifics worth knowing: **caching** keys should include OS, language/runtime version, and a dependency hash; a restore key can fall back to an older cache, which can mask broken deps — always verify with a cold run. **Secrets** are not printed by GitHub, but derived/encoded values can leak; `secrets` is not usable in some `if:` expressions, and environment secrets require the job/step to reference the environment. Fork PRs generally do not receive secrets — that is a safety feature, and `pull_request_target` must be treated carefully (never run untrusted code with secrets). **Browser install** happens in a setup step before tests; container images can preinstall browsers, but the tag must match your Playwright version. **Sharding** needs a deterministic split (stable file/test IDs), balanced shard sizes, coverage/report merging across shards, and awareness that a shard failure doesn't stop siblings unless you configure `fail-fast`. **Flaky steps**: prefer fixing isolation/ordering/timeouts over retries; retries at step level can hide real regressions — use `continue-on-error`/retry deliberately, measure, and quarantine with a ticket and expiry.

**Deliverable:** a triage worksheet for 2–3 real or simulated failures: symptom → evidence (log lines) → hypothesis → experiment → result → fix → prevention.

### 🧪 Hands-on
1. Pick one red run (real or simulated). Write the symptom in one sentence and locate the first failing step.
2. Run the same tests locally with CI-like conditions (clean venv, same versions, no local cache, headless). Compare.
3. Test your top hypothesis with one change (e.g. clear cache, install browsers with deps, unset a bad env var). Re-run and record the conclusion — including "hypothesis wrong".
4. If sharding is used, verify the split is stable: compare test counts/IDs per shard across two runs and check total coverage.
5. If a test is flaky, run it 5–10 times alone and in the full suite; record pass/fail pattern. Create a quarantine entry (test, evidence, owner, target date) and fix or accept with risk notes.

Correct result: root cause (or an explicitly narrowed set), a fix verified by a green/red run that matters, and a prevention note. A retry that makes it green without a cause is not a fix.

Safety: use a scratch repo/branch and dummy data; never paste real secrets into prompts or issues — use placeholders and GitHub Secrets. Don't run untrusted PR code with secrets.

### 🤖 AI Prompt
```
You are a senior CI debugging coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: teach me a repeatable pipeline debugging method for these symptoms: cache miss/stale cache, missing or mis-scoped secrets, Playwright browser install/deps failures, tests passing locally but failing in CI, sharding that sends one test to a failing shard, and intermittent flaky steps. For each give: the most likely causes, the exact logs/metrics to inspect, one variable to change at a time, and how to verify the fix. Include a triage table (Symptom | Likely cause | First check | Fix/verification), a rule for when retries are acceptable vs dangerous, and a quarantine process for flaky tests (fields, owner, expiry, how it is reported). Give a 6-step experiment protocol and a short list of things that change between local and CI. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets; use placeholders and GitHub Secrets; redact tokens/emails/hostnames; don't run untrusted code with secrets.
```

### ✅ Self-check
1. Why must a cache be treated as an optimization, not a dependency? *(Tests must pass on a cold cache; a stale/masked cache can hide broken or missing deps.)*
2. Why do fork PRs usually lack secrets? *(Security: untrusted code must not get credentials; design for that instead of bypassing it.)*
3. What makes a sharding scheme trustworthy? *(Deterministic, balanced, stable assignment with complete coverage and merged reports.)*

### 📝 Notes to write
- My triage worksheet (2–3 failures)
- My cold-cache and browser-install verification steps
- My flake/quarantine entry and root-cause fix

---

## Day 259 — Pipeline Metrics and Quality Gates (Duration, Flaky Rate, Pass Rate, Cost per Run)

### 📖 Learn
You cannot improve what you don't measure, and you cannot compare teams/commits without definitions. Core metrics:

- **Duration**: queue time, wall-clock per job, and total run; use p50/p95 over a window (e.g. 20 runs or 2 weeks) and segment by workflow/change type. Report median, not just average, because outliers matter.
- **Pass rate**: passed test-runs / total test-runs. State whether retries are included; otherwise pass rate is inflated.
- **Flaky rate**: a test that fails and later passes on the same commit (or across near-identical runs) without a code change. Define denominator explicitly (test-runs vs distinct tests) and collect evidence (rerun results, timestamps). A high flake rate erodes trust faster than a moderate bug count.
- **Retries/rework**: how often runs are rerun, how often failures disappear on retry, and how much time that consumes.
- **Cost per run**: sum(runner minutes × rate) + fixed/platform overhead, where runner minutes are billable compute (not your clock time). Then derive minutes per PR and per merged change; subtract wasted runs (abandoned PRs, duplicate triggers, concurrency cancellations).
- **Health signals**: cache hit rate, slowest steps/tests, artifact sizes/retention, time to first failure, coverage trends (with caveats), and new-failure count vs total failures.

Quality gates are policies, not just status colors: which checks are required on PRs, which run nightly/scheduled, how risk changes the gate (touching payments vs docs), what thresholds mean, and how a red is resolved (fix, rollback, quarantine with expiry, or explicit risk acceptance). Good gates are fast where feedback matters, thorough where risk matters, and honest about noise. Anti-gaming: retries alone, skipped tests without justification, weaker tests, or "required" checks that can be bypassed. Set thresholds from a baseline, then tighten; measure before optimizing. Java/C# mapping: build/test duration ≈ CI stage times; flake ≈ intermittent test results in a suite; quality gate ≈ build breaking/approval rules; cost ≈ CI minutes/agent time.

**Deliverable:** a metrics table for your project (metric | definition/formula | data source | current p50/target | action) plus a short gate policy (required checks, nightly scope, flake threshold and quarantine rule).

### 🧪 Hands-on
1. Collect 10–20 runs (or 2 weeks) for one workflow; record timestamp, trigger, duration, job durations, pass/fail, retries, and cache hits if visible.
2. Compute duration p50/p95, pass rate (state retry handling), and a flake estimate from reruns/rerun-failed-jobs data; note data gaps honestly.
3. Estimate cost per run using your plan's rates (or unit minutes if unknown) and minutes per PR; flag waste (duplicate triggers, long queue, huge artifacts).
4. Define 2–3 gates (e.g. PR: unit+smoke required and < X min; nightly: full suite; flake rate above Y% triggers quarantine review). Write the policy in one paragraph.
5. Run a small change and check whether the gate actually blocks or warns; document what a human sees.

Correct result: definitions you can defend, numbers with a stated window and method, and a gate policy that would change a real decision. No invented precision.

Safety: don't publish internal runner costs/URLs/secrets; use aggregates and placeholders. Costs/rates change — verify current pricing.

### 🤖 AI Prompt
```
You are a QA analytics and CI governance coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me define and use pipeline metrics for duration (queue/job/total, p50/p95), pass rate, flaky rate, retries/rework, cost per run, and minutes per PR. For each give a precise definition/formula, what data to collect, common mistakes (e.g. hidden retries, averaging outliers, denominator confusion), and how to segment by change type. Then give me a quality-gate policy template: required PR checks, nightly/full scope, flake threshold and quarantine rule, and how to set thresholds from a baseline. Include a metrics table template and a worked example with clearly labeled sample numbers. Explain the cost formula in runner-minutes and warn about pricing changes. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets or internal cost/URL data; use placeholders and aggregates.
```

### ✅ Self-check
1. Why report p50/p95 instead of only the average? *(Outliers and queue times distort the mean; percentiles describe the experience and tail risk.)*
2. What makes a flaky-rate number trustworthy? *(A defined denominator, repeated evidence on the same commit/change, and no hidden retries.)*
3. What is "cost per run" really measuring? *(Billable compute minutes × rate plus overhead — not wall-clock time of the person waiting.)*

### 📝 Notes to write
- My metrics table with definitions and a data window
- My gate policy (required vs nightly, flake threshold, quarantine rule)
- One metric I would not optimize and why

---

## Day 260 — Scale-Up: More Suites, Parallelism, and Environment Strategy

### 📖 Learn
Scale means more tests/requirements without proportional feedback time. Work in this order: **measure** (where time goes), **tier** (smoke/unit/integration/e2e/mobile/performance/security), **select** (changed-only or impact-based mapping where reliable), **parallelize** (within a job: pytest-xdist / workers; across jobs: matrix), **shard** (split the suite deterministically across jobs/machines), then **isolate environments**. Parallelism is not free: shared databases/accounts, rate limits, licensing, device capacity, and contention can create flakiness and hide real concurrency bugs; more jobs also multiply artifact/report merging and coordination cost. Matrix (e.g. OS × Python × browser) is excellent for compatibility but multiplies cost — choose dimensions that answer real questions, and use `fail-fast` deliberately (fail-fast can save minutes but can hide other failures). Sharding needs deterministic assignment, balanced shard sizes (or allow unevenness by design), stable test IDs, and merged coverage/reports; empty shards and huge shards are both problems. Reuse work where safe (build/install/cache/artifact) but never share mutable state between parallel tests unless you designed isolation. `concurrency` groups can cancel superseded runs (saving cost) but can also cancel useful work — set policy per branch/PR.

Environment strategy: **shared long-lived env** (fast, cheap, but shared data/state and drift) vs **ephemeral per-PR/preview env** (isolated, realistic, more provisioning cost/complexity). Options: Docker Compose/services, Testcontainers, cloud preview environments, seeded data factories, API-based setup/teardown, and cleanup on failure. Isolation covers data, accounts, URLs, ports, secrets, and network. Mobile adds device/emulator/farm capacity, boot time, and platform/OS matrices; Appium parallel workers must respect device/session limits. Promotion should usually deploy the same artifact/build across environments so what you tested is what ships; environment-specific config/secrets differ, the build should not. Java/C# mapping: parallel test classes/methods, test containers/Docker Compose, NuGet/Maven cache, build artifacts reused across stages; manual QA lesson: shared staging data is a classic source of "works for me, fails in CI" and flaky results.

**Deliverable:** a scale-up plan for your project: current runtime/test count → target tiers and selection rules → parallelization/sharding plan → environment choice (ephemeral vs shared, why) → cost/risk watch metrics → a rollout sequence with rollback/trigger conditions.

### 🧪 Hands-on
1. Measure: total test count, runtime distribution (fast/mid/slow), top 10 slowest tests, current parallel capability (workers/agents), and suite dependencies on shared state.
2. Define tiers and selection rules (what runs on PR vs nightly; how "changed" maps to tests, and the risk of missing coverage).
3. Run one experiment: add workers or split into shards (if supported) and compare wall-clock vs total compute and flake rate. Check per-shard counts sum to the full suite.
4. Try an ephemeral environment for one suite (compose/testcontainers/mock services) and compare stability/time/cost with the shared one; document cleanup behavior on failure.
5. Write the scale-up plan with a go/no-go metric (e.g. PR p50 target, flake ceiling, cost per PR ceiling) and a note on what you would not parallelize and why.

Correct result: a justified plan with measured before/after where possible, explicit isolation/cost risks, and a rollback/stop condition.

Safety: don't expose internal environment URLs or credentials; use placeholders/GitHub Secrets; use synthetic data and clean up ephemeral environments. Mobile device/CI capacity and pricing may apply.

### 🤖 AI Prompt
```
You are a test architecture and CI scaling coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me scale a QA suite responsibly. Cover: suite tiering, selection/impact analysis and its coverage risks, within-job parallelism (pytest-xdist/workers) vs cross-job matrix vs sharding (deterministic assignment, balance, merged reports/coverage, fail-fast policy), reuse of build/install/cache without shared mutable state, concurrency/cancel policy, and environment strategy (shared vs ephemeral per-PR, compose/testcontainers, data isolation, cleanup on failure). Include mobile/device-farm considerations. Give a table: Need | Strategy | Cost/Risk | Watch metric, and a rollout sequence with stop/rollback triggers. Include the trade-offs of parallelism (flakiness, contention, rate limits, licensing, device capacity) and when not to scale. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets or internal URLs; use placeholders/GitHub Secrets and synthetic data.
```

### ✅ Self-check
1. Why can parallelism increase flakiness? *(Shared state/contention/ordering can expose or create races; isolation and balance must be designed.)*
2. What must be true for sharding to be safe? *(Deterministic, balanced assignment, complete coverage, merged reports, and explicit failure policy.)*
3. Why deploy the same artifact across environments? *(What you tested is what runs; environment differences should be config/data, not a rebuild.)*

### 📝 Notes to write
- My scale-up plan (tiers, selection, parallel/shard, environment)
- My before/after measurement and cost/risk notes
- What I deliberately will not parallelize, and why

---

## Day 261 — Phase 8 Mini Project: Harden the Pipeline (Matrix, Sharding, Cache, Artifacts, Reports, Quarantine)

### 📖 Learn
Harden means: the pipeline is correct, fast enough, observable, secure, and honest about flakiness. Build it incrementally and verify each layer with a deliberate experiment. Suggested scope for your Phase 8 project:
- **Matrix**: only dimensions you need (e.g. OS, Python, browser) with a clear reason per dimension; keep the job count explainable.
- **Sharding**: deterministic split, balanced shards, per-shard artifacts, merged results/coverage, and a summary job that runs with `if: always()`.
- **Cache**: keys including OS/runtime/dependency hash; verify a cold run still passes; don't let a restore key mask dependency breakage.
- **Artifacts**: clear names (workflow/job/shard/commit), upload on failure where useful, retention set, no secrets/PII, and downloadable by the right people.
- **Reports**: JUnit for machines/CI, Allure (or HTML) for humans, merged/combined views, and a PR summary that answers "what failed, why, and where to look".
- **Quarantine**: detect flakes (rerun evidence), move/quarantine a test with an owner and deadline, report quarantine count/trend, and never silently disable suites. Define whether retries are allowed and where.
- **Security/reliability**: least-privilege permissions, pinned/verified actions (verify versions), timeouts, concurrency policy, no secret echoing, minimal artifact exposure.
- **Observability**: durations per job, summary of results, and a metrics export/notes you can trend.

**Deliverable:** a hardened pipeline plus evidence: a short architecture/design note, the workflow diff, a cold-cache verification, a shard-completeness check, a failure-report check, a quarantine demo, and a metrics snapshot.

### 🧪 Hands-on
1. Add/confirm matrix, sharding, caching, artifact naming, report upload (including on failure), and a summary job. Keep changes small and reviewable (branch/PR).
2. Verify: run with cache disabled (or empty key) → still green; run twice and compare shard test-ID sets to prove completeness; inspect artifacts for the failing case and confirm a human can understand the failure.
3. Demo quarantine: tag/flag a deliberately flaky test (or a known unstable one), show how it is reported, and define the fix/expiry path. If you cannot make a real flake, document the mechanism and a synthetic example.
4. Check security: permissions minimal, no secrets in logs/artifacts, actions pinned/verified, timeouts set, concurrency policy sensible.
5. Record metrics before/after for the hardened workflow (duration p50/p95, pass/flake, artifacts, estimated cost/run) and list any accepted trade-offs.

Correct result: each hardening item is verified with evidence, not just present in YAML; weaknesses and accepted risks are documented.

Safety: use a scratch repo/branch and dummy data; no real secrets in artifacts/logs — use GitHub Secrets/placeholders; verify current action/tool versions before pinning.

### 🤖 AI Prompt
```
You are a CI/CD hardening reviewer and project coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me harden a GitHub Actions QA pipeline for web/API/mobile with: matrix (justified dimensions), deterministic sharding with merged reports/coverage, caching that cannot mask dependency breakage, artifact naming/retention and failure uploads, human-readable reports plus a PR summary, and a quarantine process for flaky tests (detection, owner, expiry, reporting). Produce: (1) a hardening checklist with acceptance checks, (2) a verification plan for cold-cache runs, shard completeness, report-on-failure, and secret hygiene, (3) a metrics snapshot template (duration p50/p95, pass/flake, cost/run), and (4) a short design note with accepted trade-offs. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets; use placeholders and GitHub Secrets; redact tokens/emails/hostnames; don't put private data in artifacts.
```

### ✅ Self-check
1. Why verify with a cold cache instead of trusting a green warm run? *(A cache can hide missing/broken dependencies; correctness must not depend on it.)*
2. What proves sharding did not drop tests? *(Per-shard ID sets that union to the full collected suite, plus merged results.)*
3. What makes quarantine acceptable rather than avoidance? *(Detection evidence, owner, expiry, reporting, and a plan to fix or accept risk.)*

### 📝 Notes to write
- My hardening checklist and verification evidence
- My metrics before/after and accepted trade-offs
- My quarantine entry and fix/expiry plan

---
---

## Day 262 — Review of CI/CD Practices (What Actually Works)

### 📖 Learn
Synthesize Phase 8 into principles rather than YAML features. Practices that tend to hold up: every change gets an automatic check; PR feedback is fast and scoped; the pipeline is reproducible from the commit with documented steps; failures are explained (log + artifact + summary), not just marked red; required checks are few, meaningful, and monitored for bypasses; secrets/permissions are least-privilege and scoped; caching/artifacts are optimizations validated cold; parallelism is justified by measurement and paired with isolation; flaky tests are owned, quarantined with expiry, and trended, not buried; reports reach the right people at the right time; and the pipeline is documented so a new teammate can reproduce a failure. Practices to be skeptical of: huge "do everything on every PR" workflows that are slow and noisy, retries used as a substitute for root causes, required checks with no owners or expiry, secrets in logs/artifacts, "green but empty" reports, and cost optimizations that remove necessary gates. Also review the social side: who gets notified, how escalation works, how a hotfix bypasses properly (with a record), and how metrics are used to improve rather than blame. Java/C# mapping: this is like code review + CI policy + observability; a pipeline is closer to a build/release governance model than a script. Manual QA lesson: your best pipelines automate the repeatable regression and protect exploratory time; they don't replace judgment, and a red build needs a human triage process.

**Deliverable:** a practice review of your own pipeline against a principles checklist, with ratings (strong/ok/weak), evidence, and a prioritized improvement list (top 3, each with an owner/date or explicit acceptance).

### 🧪 Hands-on
1. Use the checklist (correctness/trust, speed, isolation, security, observability, reporting, flake handling, docs, cost) and score your current pipeline with one line of evidence per item.
2. Identify the top 3 weakest practices; for each, propose the smallest change and the metric that will show improvement.
3. Write a "what I would not change" list with reasons (guards against cargo-cult optimization).
4. Get a second opinion (peer or AI) on your review; resolve disagreements and update the list.

Correct result: an honest, evidence-based review with 3 prioritized actions and explicit non-changes.

Safety: no secrets/PII/internal URLs in shared reviews; use placeholders and GitHub Secrets; keep examples synthetic.

### 🤖 AI Prompt
```
You are a pragmatic CI/CD review coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: give me a principles-based review checklist for a GitHub Actions QA pipeline: trust/reproducibility, PR speed and scope, parallelism/sharding, caching correctness, artifacts/reports, secrets/permissions/action pinning, flake detection and quarantine, observability/metrics, documentation, and cost. For each, ask what evidence would show strong/ok/weak and what a common anti-pattern looks like. Then help me score my own pipeline (I will paste details) with a table: Practice | Rating (strong/ok/weak) | Evidence | Improvement (smallest change) | Metric to watch. Finish with 3 priority actions and a "what I should not change" list with reasons. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets or PII; use placeholders and GitHub Secrets; redact tokens/emails/hostnames.
```

### ✅ Self-check
1. Name two practices that save money without weakening safety. *(Caching verified cold, canceling superseded runs with a sane policy, artifact retention tuned.)*
2. Why are required checks risky if nobody owns them? *(Bypass/stale expectations and unactionable failures; gates need owners and review.)*
3. What is the difference between a green run and a trustworthy one? *(Correct scope, meaningful assertions, reproducible, with evidence that reaches people.)*

### 📝 Notes to write
- My principles review table (rating + evidence)
- My top 3 actions and non-changes
- How I will use metrics to improve (not blame)

---

## Day 263 — Documentation: README, Runbooks, Pipeline Architecture

### 📖 Learn
Documentation exists to make the next action possible: for a developer running locally, for a teammate triaging a failure, for an on-call person, and for a reviewer deciding whether to trust a result. Three artifacts with different jobs:
- **README (project + CI)**: what the project is, how to run tests locally (exact commands, versions), how to add a test, what CI runs on which trigger, where reports are, and how to get help. Keep it short and current; link to deeper docs.
- **Runbook**: a failure-focused procedure — how to reproduce, how to read logs/reports, common failure classes (cache/secrets/browser/shard/flake) with first checks, when to rerun vs fix vs quarantine, escalation/contact, and rollback/stop criteria. Runbooks should be usable at 2 a.m. by someone who didn't write it.
- **Pipeline architecture**: a diagram plus text — triggers, jobs, dependencies, environments/secrets scope, artifact/report flow, sharding/matrix, concurrency, retention, and key decisions (why ephemeral vs shared, why this shard strategy, why this gate). Include "what happens on failure" and "how to add a check".

Good docs are versioned with the code, tested (e.g. a "new teammate" dry run or a docs-only PR), and owned. Avoid prose dumping; use numbered steps, explicit commands, expected results, and troubleshooting tables. Version drift is real: action/tool versions, runner images, and pricing change — note the last-verified date and how to check. Java/C# mapping: README ≈ a build/run README; runbook ≈ an operations runbook/incident playbook; architecture ≈ a solution design doc. Manual QA lesson: test documentation is the same discipline — preconditions, steps, expected result, evidence; a runbook is a test for the pipeline.

**Deliverable:** a CI README section, a runbook for the top 3 failure modes, a short pipeline architecture note/diagram, and a "new teammate" test (follow the docs to reproduce a red run and a green baseline) with the gaps found.

### 🧪 Hands-on
1. Write the README CI section using only information that is true today; include exact commands and expected outputs.
2. Write a runbook for: a red PR, a missing secret/auth error, and a shard/report problem. Each: symptom → checks → fix/fallback → when to escalate.
3. Draw/define the pipeline architecture (diagram or mermaid/text): triggers → jobs → artifacts/reports → environments; include failure paths.
4. Do the "new teammate" test: have someone (or a fresh clone/branch with no notes) follow the docs to reproduce a known failure and a green baseline. Record every question/guess they needed.
5. Fix the top documentation gaps and note the last-verified date/versions.

Correct result: docs that let a newcomer act without asking you; gaps explicitly listed; no stale or dangerous instructions.

Safety: redact internal URLs, hostnames, credentials, and PII from examples; use placeholders/GitHub Secrets. Don't document a bypass you wouldn't want used.

### 🤖 AI Prompt
```
You are a developer documentation and operations writing coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me write (1) a concise CI section for a README (what runs when, exact local commands, versions, where reports are, how to add a test), (2) a runbook for the top 3 pipeline failure modes (red PR, missing/mis-scoped secret, shard/report problem) with symptom → checks → fix/fallback → escalation, and (3) a short pipeline architecture description/diagram (triggers, jobs, dependencies, secrets scope, artifacts/reports, sharding/matrix, concurrency, retention, failure paths, key decisions). Give me a "new teammate" test procedure and a documentation gap checklist. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets/PII/internal URLs; use placeholders and GitHub Secrets; note that versions/pricing change and include a last-verified date/how to check.
```

### ✅ Self-check
1. What makes a runbook usable under pressure? *(Short, ordered, symptom-based, with expected results and escalation/stop criteria.)*
2. Why should docs be tested by someone else? *(It exposes unstated assumptions and stale steps before a real emergency.)*
3. What belongs in architecture vs README? *(Architecture = decisions/flow/constraints; README = what to do now.)*

### 📝 Notes to write
- My README CI section
- My runbook entries (3 failure modes)
- My architecture note and the new-teammate gaps I fixed

---

## Day 264 — Practice: Simulate a Broken Pipeline and Fix It

### 📖 Learn
Simulation turns vague "CI is broken" experience into diagnosis skill. Choose a realistic break (or a few, one at a time) such as: wrong cache key/path; missing/mis-scoped secret; browser install missing `--with-deps` or version mismatch; flaky test that passes on retry; shard coverage gap (one test missing/duplicated); artifact not uploaded on failure; report path wrong; dependency upgrade breaking only CI (lockfile/OS); concurrency canceling an important run; timeout too short; permissions missing for artifact upload. For each: define the failure symptom, the evidence to look for, a hypothesis, one change, a verification, and a prevention. Practice the discipline: don't shotgun changes; don't "fix" by deleting tests or weakening assertions; don't retry blindly; don't commit secrets to "make it pass". Keep a lab log (scenario, hypothesis, experiment, result, root cause, fix, prevention, time). If you can't break your real repo, use a scratch repo with a small pytest suite and a workflow that mirrors production structure. Include at least one "red herring" (e.g. a red test that is actually a config issue) to practice not assuming the obvious.

**Deliverable:** a lab log with 4–6 scenarios, each with root cause, fix, verification, prevention, and time-to-diagnose; plus a reusable triage checklist and one anti-pattern you now avoid.

### 🧪 Hands-on
1. Create a scratch repo/branch with a minimal app + tests + workflow similar to your project. Baseline green with recorded timings.
2. Introduce one break (start with cache or secret). Run, capture evidence, form a hypothesis, change one thing, re-run, record.
3. Add a flake or shard issue: make one shard fail intermittently or split the suite; verify assignment completeness and decide fix vs quarantine with justification.
4. Add a reporting failure: break the artifact path/upload condition; confirm the summary and reports behave correctly (including `if: always()` where needed).
5. Write the lab log and a reusable checklist; do a final clean run (cold cache) and confirm the pipeline is green for the right reasons.

Correct result: diagnosed and fixed with evidence and prevention; no weakened tests, no secrets, no blind retries; lab log is honest (including wrong hypotheses).

Safety: scratch repo/branch, dummy data, no real secrets (GitHub Secrets/placeholders). If you use a real repo, use a branch and avoid altering required checks on shared branches.

### 🤖 AI Prompt
```
You are a CI debugging trainer. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: design a break/fix lab for a GitHub Actions QA pipeline with 6 scenarios: bad cache key/path; missing or mis-scoped secret; Playwright browser install/version/dependency issue; a flaky test that passes on retry; sharding that drops or duplicates a test; and reports/artifacts not uploaded on failure. For each give: the symptom, evidence to inspect, 2 plausible causes, a one-variable experiment, how to verify, a prevention, and what NOT to do (no deleting tests, no weakening assertions, no blind retries, no secrets). Also include one red herring scenario and a reusable triage checklist plus a lab-log template (scenario | hypothesis | experiment | result | root cause | fix | prevention | time). Ask me clarifying questions first if anything is ambiguous. Safety: scratch repo/branch, dummy data, no real secrets; use placeholders and GitHub Secrets.
```

### ✅ Self-check
1. Why change one variable at a time? *(Otherwise you can't attribute the result or learn the cause.)*
2. What are acceptable "fixes" for a flake? *(Root-cause fix or a justified, owned, expiring quarantine — not an unconditional retry or deletion.)*
3. How do you know a repair is complete? *(A clean/cold run with correct scope, evidence, and a prevention note — not just green.)*

### 📝 Notes to write
- My lab log (4–6 scenarios)
- My reusable triage checklist
- One anti-pattern I will avoid going forward

---

## Day 265 — Interview/Presentation Prep: Explain Your CI/CD Design in 5 Minutes

### 📖 Learn
You need to explain a system, not recite YAML. A strong 5-minute story: (1) context/constraints (project, risk, team, budget, what "fast" and "trustworthy" mean); (2) design (stages/jobs, what runs on PR vs nightly, matrix/sharding and why, caching/artifacts/reports, environments and secrets model, flake/quarantine policy, gates); (3) evidence (metrics: duration p50/p95, pass/flake, cost/run, time to first failure; one before/after example); (4) trade-offs and what you'd do next (ephemeral env cost, matrix size, device capacity, flaky risks); (5) how it fails and how you'd diagnose (triage method). Prepare a 1-slide outline and a 90-second "elevator" version; anticipate questions: why this shard strategy, why not more parallelism, how do you prevent flaky-test inflation, how do you handle secrets/fork PRs, what happens when a required check is flaky, how do you measure cost, what would you change with more time, and how does this differ for mobile/Appium and API vs web. Use a concrete example with a real (sanitized) number and one mistake you made and fixed. Java/C# mapping: explain like build/release pipelines and monitoring; connect to concepts you know (build artifacts, feeds, environments). Manual QA lesson: show how automation protects exploratory testing and where human judgment remains; don't oversell.

**Deliverable:** a 5-minute script/outline, a 1-slide diagram or table, a 90-second elevator version, a Q&A prep sheet (10 likely questions with concise answers), and a rehearsal note (what was fuzzy).

### 🧪 Hands-on
1. Draft the 5-minute outline with timings (e.g. 30s context, 2m design, 1.5m evidence, 1m trade-offs, 30s next steps).
2. Rehearse aloud once and time it; cut anything that doesn't answer "why is this better/safer/faster".
3. Prepare answers to the likely questions above; include one honest limitation and one metric-backed example.
4. Run a mock Q&A (peer or AI as interviewer); record questions you fumble and improve them.
5. Finalize the slide/diagram and the sanitized evidence (no secrets/internal URLs/PII).

Correct result: a clear, honest narrative you can deliver in 5 minutes, with evidence and trade-offs, and answers you can defend.

Safety: redact secrets, tokens, internal URLs/hostnames, and PII; use placeholders and aggregates. Don't claim metrics you didn't measure.

### 🤖 AI Prompt
```
You are a technical interview/presentation coach for QA automation. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: help me prepare a 5-minute explanation of my CI/CD design for a QA automation project (web/API/mobile). Produce: (1) a timed outline (context/constraints, design: stages/jobs, PR vs nightly, matrix/sharding, cache/artifacts/reports, environments/secrets, flake/quarantine, gates; evidence: duration p50/p95, pass/flake, cost/run; trade-offs; next steps), (2) a 90-second elevator version, (3) a 1-slide diagram/table structure, and (4) a Q&A prep sheet of 10 likely questions with concise, honest answers (sharding rationale, parallelism trade-offs, flake inflation, secrets/fork PRs, flaky required checks, cost measurement, what I'd change next, mobile/Appium and API vs web differences). Include guidance on what to do when you don't know an answer and how to use one sanitized before/after example. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets/PII/internal URLs; use placeholders and aggregates; don't claim unmeasured metrics.
```

### ✅ Self-check
1. What must the first 30 seconds establish? *(Context, stakes, and what "better" means — so the design makes sense.)*
2. Why include a mistake/fix in the story? *(It shows judgment, evidence use, and learning without hiding weakness.)*
3. What is a good answer to "why not more parallelism?" *(Measured trade-offs: isolation/contention/cost/device capacity, and what you'd monitor.)*

### 📝 Notes to write
- My 5-minute script and timings
- My Q&A prep sheet (10 questions)
- What was fuzzy in rehearsal and the next improvement

---

## Day 266 — Phase 8 Assessment (Self-Quiz + Milestone)

### 📖 Learn
Consolidation: you should be able to (a) explain and justify a pipeline design for web/API/mobile, (b) debug failures with a one-variable method, (c) define and use metrics honestly, (d) scale with tiers/selection/parallelism/sharding/environments and know the risks, (e) harden for correctness, security, reporting, and flake containment, (f) document so others can reproduce, and (g) present trade-offs. Assessment is not "did I write YAML"; it is can you decide, verify, and explain. A good milestone includes: a working pipeline with evidence, a metrics snapshot with definitions, a hardening checklist with verification, a runbook/README/architecture note, a quarantine/failure lab log, and a presentation. Self-quiz should force recall and application (scenarios, not definitions), and your review should include gaps and next actions. Include honesty: note what you did not measure or verify, and what remains risky. Java/C# mapping: this phase ties programming (build/test automation) to operations and governance; the transferable skill is designing observable, repeatable systems. Manual QA lesson: automation augments, not replaces, judgment — including judgment about when not to automate.

**Deliverable:** a completed self-assessment with score/confidence per topic, a milestone checklist (all items or explicit gaps with next steps), a short reflection (2–3 things you'd do differently), and a plan for the next phase/portfolio artifact.

### 🧪 Hands-on
1. Take the self-quiz below (or generate more from an AI prompt) without notes; check answers, mark confidence (low/medium/high) per topic.
2. Complete the milestone checklist; for each item, cite evidence (file/run/log/metric) or mark a gap with a next action.
3. Do a 20-minute "fresh eyes" review: can someone reproduce a red run from your docs? Is any required check unclear? Is any secret/PII exposure risk unaddressed?
4. Update docs/metrics/runbook with findings; record what you would do differently and the next 3 actions.
5. Optional: present the 5-minute story to a peer and collect one improvement.

Correct result: an honest assessment with evidence-backed gaps and a concrete next-step plan; no inflated claims.

Safety: no secrets/PII/internal URLs in shared artifacts; use placeholders/GitHub Secrets; keep examples synthetic.

Self-quiz (answer briefly, then check):
1. CI vs CD, and why a green pipeline doesn't guarantee safe delivery.
2. Workflow vs job vs step; what `needs` and `if: always()` change.
3. Why least-privilege `permissions` and why fork PRs usually lack secrets.
4. A cold-cache verification and why it matters.
5. Playwright/browser install mismatch: how you'd diagnose and fix.
6. Sharding: how to keep assignment deterministic, balanced, complete, and reports merged.
7. Define duration p50/p95, pass rate, flaky rate, and cost per run — with the traps in each.
8. One quality-gate policy (required vs nightly) and how you'd set a flake threshold.
9. Shared vs ephemeral environment: one risk and one benefit for each.
10. A 4-step triage for an intermittent red pipeline.
11. What belongs in README vs runbook vs architecture doc; how you'd test the docs.
12. How you'd explain your design in 5 minutes and one trade-off you'd defend.

### 🤖 AI Prompt
```
You are a Phase 8 examiner and coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.
Task: run a 20-question self-assessment on CI/CD for QA automation (web/API/mobile): fundamentals/anatomy, GitHub Actions YAML/permissions/secrets, debugging (cache, secrets, browser install, sharding, flakes), metrics (duration p50/p95, pass/flake/cost per run) and quality gates, scaling (tiers, selection, parallelism, sharding, environments), hardening (matrix/sharding/cache/artifacts/reports/quarantine), documentation (README/runbook/architecture), and presentation/interview. Mix definition, scenario, and trade-off questions; require short answers. After each answer, give brief feedback (correct/partly/incorrect plus why); at the end give a score, a confidence-vs-accuracy gap, a prioritized gap list with next actions, and one "explain it in 5 minutes" prompt for me to practice. Do not reveal all answers up front. Ask me clarifying questions first if anything is ambiguous. Safety: no real secrets/PII/internal URLs; use placeholders and GitHub Secrets.
```

### ✅ Self-check
1. Which topic is your weakest, and what is the first concrete action? *(Name it and make the action small and dated.)*
2. What evidence would convince you a pipeline improvement is real? *(Before/after metrics with defined method and a clean/cold run, plus prevention.)*
3. What will you do next (next phase/portfolio)? *(One concrete artifact/action with a date.)*

### 📝 Notes to write
- My self-quiz score/confidence and gap list
- My milestone checklist with evidence and gaps
- My 2–3 lessons learned and next 3 actions

---