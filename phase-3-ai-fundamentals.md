# Phase 3 — AI Fundamentals & Prompt Engineering (Days 85–112)

> **Goal:** Understand AI/LLMs and how to apply them to testing.  
> **Time:** ~1.5 hrs/day weekdays, 3 hrs/day weekends.

---

## AI CONCEPTS — Days 85–91

### Day 85 — What is AI, ML, DL, LLM, GenAI

**Topic:** AI hierarchy and terminology.

**Self-Check:**
1. Q: LLM stands for? → A: Large Language Model
2. Q: GenAI vs Discriminative AI? → A: GenAI creates new content; discriminative classifies

---

### Day 86 — How LLMs Work (Tokens, Context, Temperature)

**Topic:** Tokenization, context window, temperature, top-p.

**Practice:**
- Use OpenAI tokenizer (tiktoken) to count tokens in a test case

**Self-Check:**
1. Q: Temperature 0 vs 1? → A: 0 = deterministic; 1 = creative/random

---

### Day 87 — Prompt Engineering Basics

**Topic:** Zero-shot, few-shot, chain-of-thought prompts.

**Practice:**
```
Zero-shot: "Generate 5 test cases for login page"
Few-shot: "Here are 2 examples... now generate 3 more"
CoT: "Think step by step: 1. Identify inputs 2. Identify boundaries 3. Generate cases"
```

---

### Day 88 — System Prompts & Role Prompting

**Topic:** System messages, role assignment, constraints.

**Practice:**
- System: "You are a senior QA engineer. Output only valid JSON."

---

### Day 89 — LLM Limitations: Hallucinations, Non-determinism

**Topic:** Why AI makes mistakes; how to mitigate.

**Self-Check:**
1. Q: What is hallucination? → A: AI generates plausible but false information
2. Q: Mitigation? → A: Grounding, RAG, verification, human review

---

### Day 90 — Responsible AI & Data Privacy

**Topic:** PII, data leakage, enterprise AI policies.

**Self-Check:**
1. Q: Should you send production test data to public LLMs? → A: No (unless approved & anonymized)

---

### Day 91 — AI Tools Landscape for QA

**Topic:** Copilot, Cursor, Windsurf, Antigravity, ChatGPT, Claude, Gemini.

**Practice:** Try each tool for 10 min; note strengths.

---

## LLM APIs — Days 92–98

### Day 92 — OpenAI API Basics

**Topic:** API key, chat completions, models.

**Practice:**
```python
from openai import OpenAI
client = OpenAI(api_key="sk-...")
resp = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Generate 3 login test cases"}]
)
print(resp.choices[0].message.content)
```

---

### Day 93 — Anthropic Claude API

**Topic:** Claude API, system prompts, messages.

---

### Day 94 — Google Gemini API

**Topic:** Gemini API, multimodal capabilities.

---

### Day 95 — Local Models with Ollama

**Topic:** Run LLMs locally; privacy benefits.

**Practice:**
```bash
ollama pull llama3
ollama run llama3 "Generate test cases for search"
```

---

### Day 96 — Embeddings & Vector Databases (Conceptual)

**Topic:** Embeddings, semantic search, vector DBs (Chroma, Pinecone).

---

### Day 97 — RAG (Retrieval-Augmented Generation) Concept

**Topic:** How RAG works: retrieve → augment → generate.

---

### Day 98 — Cost & Latency Optimization

**Topic:** Token costs, caching, model selection by task.

**Self-Check:**
1. Q: Cheapest model for simple tasks? → A: gpt-4o-mini / gemini-flash / local

---

## PRACTICE — Days 99–112

### Day 99–101 — Prompt Library

**Topic:** Build 5 reusable prompts:
1. Test case generator from user story
2. Bug report summarizer
3. Locator suggestions
4. Test data generator
5. Code review for test code

---

### Day 102–104 — AI Test Case Generation

**Topic:** Use LLM to generate test cases from requirements.

**Practice:**
- Take a real user story → generate 10 test cases → review & refine

---

### Day 105–107 — AI for Bug Report Summarization

**Topic:** Script that takes a bug report → LLM summarizes → outputs structured JSON.

---

### Day 108–110 — Compare Prompts

**Topic:** A/B test 3 prompts for same task; measure quality.

---

### Day 111 — Review

---

### Day 112 — Phase 3 Assessment

**Milestone:** ✅ You can craft effective prompts and call an LLM API programmatically.

---

## 📌 Phase 3 Key Takeaways
- LLMs are tools, not oracles — always verify output
- Prompt engineering is a skill: be specific, give examples, set constraints
- Use cheaper models for simple tasks, expensive for complex
- Never send real PII to public LLMs
- RAG grounds LLMs in your own data

---
*Next: [Phase 4 — AI-Assisted Test Generation](phase-4-ai-testgen.md)*
