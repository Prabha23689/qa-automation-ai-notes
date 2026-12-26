# AI Prompt Library — QA Automation with AI

## How to use this folder

- Each prompt is ready to copy-paste into ChatGPT / Claude / Gemini / Copilot / Cursor / Antigravity.
- Replace `<placeholders>` with your specifics.
- If output is too generic, add: "Ask me clarifying questions before answering."
- If output is too long, add: "Use bullet points, max N words."
- Always **review** AI output. It can be wrong, outdated, or unsafe.

## Base prompt template (works for most days)

```
You are a <role: senior QA engineer / QA coach / code reviewer>.
My context: I know basic Java and C#, have some manual QA experience, and am learning QA automation with AI for web, API, and mobile.
Task: <what you want>
Constraints: <format, length, level>
If anything is ambiguous, ask me 1–3 clarifying questions before answering.
```

## Prompt categories

| Category | File |
|----------|------|
| Learning/explaining | `01-learn.md` |
| Test case generation | `02-test-cases.md` |
| Bug reports | `03-bug-report.md` |
| Code generation (Python/Playwright/pytest) | `04-code-gen.md` |
| Code review | `05-code-review.md` |
| Debugging | `06-debug.md` |
| Refactoring / POM | `07-refactor.md` |
| API testing | `08-api.md` |
| AI/LLM usage | `09-llm.md` |
| Self-healing / flaky | `10-selfhealing.md` |
| Test data | `11-testdata.md` |
| CI/CD | `12-cicd.md` |
| Assessment/quizzes | `13-quiz.md` |
| Project planning | `14-planning.md` |

## Rules for using AI as a learning aid

1. **Generate, then verify** — check every claim against official docs.
2. **Ask for examples** — especially for concepts you already know (Java/C# mapping).
3. **Ask it to quiz you** — active recall beats passive reading.
4. **Ask for the "why"** — not just the "how".
5. **Never paste secrets/API keys** into AI tools.
6. **Don't send real PII** to public LLMs.
7. **Track prompts** that work well — reuse them.

---
*Updated: December 2026*
