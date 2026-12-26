import re

phases = [
    ("study/phase-3-ai-fundamentals.md", "ai-prompts/phase-3-day85-112.md", "Phase 3 — AI Fundamentals & Prompt Engineering", "85-112"),
    ("study/phase-4-ai-testgen.md", "ai-prompts/phase-4-day113-140.md", "Phase 4 — AI-Assisted Test Generation", "113-140"),
    ("study/phase-5-selfhealing.md", "ai-prompts/phase-5-day141-168.md", "Phase 5 — Self-Healing & Advanced AI", "141-168"),
    ("study/phase-7-advanced.md", "ai-prompts/phase-7-day197-238.md", "Phase 7 — Advanced AI Testing", "197-238"),
    ("study/phase-8-cicd.md", "ai-prompts/phase-8-day239-266.md", "Phase 8 — CI/CD & Scaling", "239-266"),
    ("study/phase-9-master.md", "ai-prompts/phase-9-day267-308.md", "Phase 9 — Master AI Agents & RAG", "267-308"),
]

for study, out, title, rng in phases:
    with open(study, encoding='utf-8') as f:
        text = f.read()
    headers = re.findall(r'^(?:# 📅 DAY|## Day|## DAY|## day)\s*(.+)$', text, re.M)
    if not headers:
        headers = re.findall(r'^#+\s*Day\s*(.+)$', text, re.M | re.I)
    lines = [f"# AI Prompts — {title} (Days {rng})\n",
             "\n> Copy any prompt below into your AI assistant (ChatGPT/Claude/Gemini/Copilot) to get a personalized, deeper explanation, code review, or practice quiz for that day.\n\n"]
    for h in headers:
        day_label = h.strip()
        lines.append(f"## {day_label}\n")
        lines.append(f"**Prompt:** Act as a senior QA automation mentor. I am learning \"{day_label}\" as part of a 308-day roadmap to master QA automation with AI. Explain the core concepts in simple terms, give a real-world example, provide a hands-on exercise I can do in 30 minutes, and end with 3 self-check questions. Keep it beginner-friendly since I know basic Java/C# and manual QA.\n\n")
    with open(out, 'w', encoding='utf-8') as f:
        f.write(''.join(lines))
    print(f"Wrote {out}: {len(headers)} prompts")
PYEOF