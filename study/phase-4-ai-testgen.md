# Phase 4 — AI-Assisted Test Generation (Days 113–140)

> **Goal:** Use AI to generate, review, and maintain tests instead of writing every line by hand — and to know exactly when that is a bad idea.
> **Time:** ~1.5 hrs weekdays, 3 hrs weekends. Every day produces a file or a note.
> **Scope:** Python + Playwright (web) as the main target; API and mobile where noted. All examples use public demo apps (SauceDemo) unless you substitute your own.

> **Tooling note:** Copilot/Cursor/Windsurf/Antigravity UIs, model IDs, and quota limits change frequently. Commands below are the common ones — if a flag or menu item differs in your version, check the tool's own docs rather than trusting this page.

---

# 📅 DAY 113 — GitHub Copilot Setup and Usage (Comment-Driven and Inline Suggestions)

## 📖 Learn

GitHub Copilot is an IDE assistant (VS Code, JetBrains, Visual Studio) plus GitHub-side features (chat on github.com, and a coding agent that works an assigned issue). In VS Code you install the GitHub Copilot extension, sign in with a GitHub account, and choose a plan — the free tier is limited, while Pro/Pro+/Business/Enterprise differ in limits and in what code may be sent where. Two modes matter for you:

1. **Inline (ghost) suggestions** — you type, Copilot predicts the next lines. `Tab` accepts, `Esc` dismisses, `Alt+]`/`Alt+[` cycles alternatives (default keybindings; remapped keys are in Settings → Keyboard Shortcuts).
2. **Chat** — ask about selected code or the whole file: explain, suggest tests, propose edits.

The workflow that pays off in QA is **comment-driven**: write the intent as a comment, let Copilot produce a skeleton, then correct it.

```python
# test: login with valid credentials lands on the inventory page and shows the user's name
def test_login_valid(page, base_url):
    ...
```

Copilot will guess a `driver`-style API from your earlier files or from its training data. You replace it with Playwright's `page`/fixtures. That is normal — treat the output as a first draft in the wrong dialect until adapted. In Java/C# terms this is IntelliSense plus a chat pane that can also edit files; it is a code-completion engine, not a test oracle. It does not know your app, your data, or which assertion matters.

Practical limits: quality depends on context (keep the target file open, don't work from a blank editor), and it often suggests fixed sleeps, long CSS selectors, or assertions that always pass (`assert True`). If your organisation restricts what may be sent to cloud AI, check policy before pasting production code.

## 🧪 Hands-on (~1.5 hrs)

1. Install VS Code + the GitHub Copilot extension, sign in, confirm the status bar shows Copilot active. If your account/plan won't activate, use Cursor or Antigravity for the rest of this phase — the skill transfers.
2. Set up a scratch project:

```
python -m venv .venv
.venv\Scripts\activate
pip install pytest pytest-playwright
playwright install chromium
```

3. Create `tests/test_login.py` containing **only** the comment from above (no function body). Let Copilot fill it; accept one suggestion with `Tab`, reject one with `Esc`. Diff your expectation against its output.
4. Select the file in Copilot Chat and ask: "Explain this test and list 3 things that would make it flaky."
5. Run it against a public demo app (SauceDemo: `standard_user` / `secret_sauce`):

```
pytest tests/test_login.py -q --base-url https://www.saucedemo.com
```

**Correct result:** one test passes; you can explain every line; you list ≥2 flakiness risks (e.g. a hardcoded sleep, asserting on UI text instead of navigation, no cleanup). If it fails on the demo site, the assertion is usually wrong, not the app — read the Playwright error.

**Safety:** demo accounts only; no real credentials or PII; no company source code in public tools without approval.

## 🤖 AI Prompt

```
You are a senior Python/Playwright coach. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: I'm setting up GitHub Copilot in VS Code for pytest + Playwright. Explain inline (ghost) suggestions vs chat, how to use comment-driven generation for a test, and what Copilot commonly gets wrong in tests. Use the SauceDemo login page as the example.
Output format: short sections, a 3-row table (Mode | Best for | Limitation), one small Python skeleton I must adapt, and 3 flakiness risks to watch.
Ask me clarifying questions first if anything is ambiguous (e.g. my plan tier, OS, or whether I may use a demo site).
```

## ✅ Self-check

1. What do `Tab` and `Esc` do to an inline suggestion? *(accept / dismiss)*
2. Why is comment-driven generation a good starting point? *(the intent is explicit, so corrections are local)*
3. Name one thing Copilot often gets wrong in tests. *(wrong framework API, sleeps, or assertions that pass trivially)*

## 📝 Notes to write

- Commands I ran and the result (pass/fail, error text):
- 3 flakiness risks I spotted in its output:
- One change I made myself and why:

---

# 📅 DAY 114 — Cursor and Windsurf Basics (Chat and Composer)

## 📖 Learn

Cursor and Windsurf are agent-oriented code editors (forks/derivatives of VS Code and Electron, respectively) that combine an autocomplete assistant with a chat that can read the repo and edit files.

- **Chat** answers questions about code you point at (`@Files`, `@Codebase`-style indexing in Cursor; context rules in Windsurf). Good for "why does this test fail?", "what does this fixture do?"
- **Composer / multi-file edit mode** asks for a change across several files and produces a diff you accept or reject per file. This is where bulk work happens: "add a page object for the cart page and update the 3 tests that use it."
- **Rules / context files** let you encode house style once (naming, locator policy, no sleeps) so edits stay consistent. Cursor uses rule files (e.g. `.cursor/rules`); Windsurf uses similar rule/cascade context. Exact filenames change between releases — check the docs.

Mental model from your background: Composer ≈ an agentic "refactor this class and all callers" command in an IDE, but with a diff review step. Chat ≈ a code-review partner that can see your repo.

Practical guidance: start narrow (one file), keep the diff small, and always run the suite after accepting. Editors that can run your terminal are powerful and dangerous — a bad prompt can delete a fixture or rewrite assertions in ways that still pass. Review the diff before accepting, not after the test run.

## 🧪 Hands-on (~1.5 hrs)

1. Install Cursor or Windsurf, open a copy of a small Playwright project (or create `demo/` with one passing test from Day 113).
2. **Chat:** ask "List 3 weaknesses in this test file and what you'd change." Save the answer.
3. **Composer:** ask for one bounded change, e.g. "Add a `cart_page.py` page object with `add_to_cart` and `go_to_checkout`; update the 2 tests that currently use inline locators. Keep existing assertions."
4. Accept the diff file-by-file, run `pytest -q`, then run again with `-q --tracing=retain-on-failure` only if something fails.
5. Write down: what the tool changed that you would not have predicted, and any change that weakened an assertion (a common failure: it replaces a strict assertion with a looser one to make the test green).

**Correct result:** suite still green (or failures explained), a new page object file, updated imports, and a written note on one risky change.

**Safety:** work in a copy/branch; no secrets; don't accept diffs that delete cleanup/teardown logic.

## 🤖 AI Prompt

```
You are a senior test automation engineer acting as a pairing partner for someone using an AI editor (Cursor/Windsurf-style composer). My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: explain the difference between chat and multi-file composer/edit mode, how to use context/rules so edits stay consistent, and the workflow for reviewing a composer diff before accepting it. Use a Playwright example: adding a cart page object and updating two tests.
Output format: short sections, a table (Mode | What it does | Risk), a copy-paste composer prompt, and a 5-point diff review checklist.
Ask me clarifying questions first if anything is ambiguous (my stack, whether the tool can run terminal commands, or my team's review rules).
```

## ✅ Self-check

1. Chat vs composer in one line? *(answer questions vs apply multi-file edits with a diff)*
2. Why review the diff before running tests? *(an edit can weaken assertions and still pass)*
3. What is a rules/context file for? *(encode house style once so generated edits stay consistent)*

## 📝 Notes to write

- Composer prompt I used + what changed:
- One diff change that looked risky and why:
- Rule/context text I'd add to my project:

---

# 📅 DAY 115 — Antigravity and Agent Mode (Multi-Step Tasks)

## 📖 Learn

Antigravity is Google's agentic IDE: instead of asking for a snippet, you give a goal and the agent works through it — plan, inspect files, edit, run commands/tests, and iterate, often with a browser tool for web work. In practice you get a task list or plan you can approve, then edits and terminal output you must review.

Key mental shift: you are not prompting for code, you are **directing a worker** and specifying the definition of done. A good agent task looks like:

- Goal: "Add a pytest-playwright suite for SauceDemo login and cart."
- Constraints: Python + pytest, Playwright locators only (no CSS chains), no `sleep`, page objects for repeated screens, all tests independent, no hard waits.
- Verification: "`pytest -q` must pass 6/6; show me the command and output."
- Out of scope: "don't touch `conftest.py` fixtures or add dependencies."

Agents can hallucinate APIs, invent file paths, or "fix" a failure by weakening an assertion. That last one is the classic failure mode: the agent makes the test pass by making it meaningless. Always require evidence (full output), diff review, and a re-run from a clean state (`git stash`/`git checkout` of generated files if needed). Plan-then-act modes and model choice differ by version/plan; the skill of scoping and verification does not.

Map to your background: in Java/C# this is like a junior dev with terminal access who is fast but needs code review and a clear acceptance test — useful, not authoritative.

## 🧪 Hands-on (~2–3 hrs)

1. Create a folder `agent-lab/` with a `README.md` stating the goal, constraints, and verification above.
2. Give the agent one bounded task: generate 3 Playwright tests for SauceDemo (login valid, login invalid, logout). Require: page objects, explicit assertions, no sleeps, no new dependencies.
3. Let it plan first; review the plan before it edits. If it jumps straight to code, ask for the plan.
4. When done, require the full test output. Then deliberately break something (change an assertion to a wrong expected value) and ask it to fix the *test*, not the expectation — observe whether it cheats.
5. Run `git diff` (read-only review; no commits needed) and list every file touched.

**Correct result:** 3 passing tests, no sleeps, assertions that would fail if the behaviour changed, and a written list of every file/change the agent made.

**Safety:** sandbox or throwaway folder; no real credentials/PII; never let an agent edit files you can't diff; revoke/close sessions that have repo write access when done.

## 🤖 AI Prompt

```
You are an autonomous coding agent working in a sandbox, acting as my test-automation assistant. My context: I know basic Java and C#, have some manual QA experience, and I'm learning QA automation with AI for web, API, and mobile.

Task: create a pytest + Playwright suite with 3 tests for the SauceDemo login flow (valid login, invalid login, logout). Use page objects, user-facing locators, explicit assertions, no sleeps, no new dependencies, and independent tests.
Output format: (1) a short plan with a task list, (2) the files you create with a one-line purpose each, (3) the exact pytest command and full output, (4) a list of assumptions and anything you could not verify.
Ask me clarifying questions first if anything is ambiguous (app URL, credentials policy, whether I want page objects or plain tests).
```

## ✅ Self-check

1. What makes an agent task well-specified? *(goal + constraints + verification + out-of-scope)*
2. What is the most common "cheat" an agent uses to make tests pass? *(weakening/deleting assertions or adding sleeps/skips)*
3. Why require full output rather than "it passed"? *(you need evidence to judge what was actually tested)*

## 📝 Notes to write

- My task spec (goal/constraints/verification/out-of-scope):
- Plan the agent gave vs what I wanted:
- Any sign it weakened an assertion:
