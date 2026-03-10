---
id: RES-001
title: "Paradigm Shift — PowerPoint Slide Deck Outline"
type: reference
status: DRAFT
owner: architect
agents: [all]
tags: [training, presentation, paradigm-shift, slides]
related: [BLU-001, GOV-005]
created: 2026-03-06
updated: 2026-03-09
version: 1.1.0
---

> **BLUF:** Slide-by-slide content outline for the Day 1 PowerPoint deck. Covers the identity shift from Senior Developer to Agentic Architect, the AI evolution timeline, the Agentic Loop, and why governance is the force multiplier. This document drives the PPTX build — it is not the presentation itself.

# Day 1 Slide Deck: "You Are No Longer a Developer"

---

## Slide Sequence

### Act 1: The Identity Shift (Slides 1-8, ~20 min)

---

#### Slide 1 — Title Slide
**Title:** "You Are No Longer a Developer"
**Subtitle:** The Agentic Architect Paradigm
**Visual:** Dark gradient background, minimalist. Your name and date.

---

#### Slide 2 — The Question
**Title:** "What Is Your Job?"
**Content:**
- "If you're still writing `for` loops in 2026, you're doing it wrong."
- Provocative question: "When was the last time you hand-assembled machine code?"
- Point: Just as compilers replaced hand-assembly, agents replace hand-coding.

**Speaker Notes:** Set the tone immediately. This isn't a gentle intro — it's a wake-up call. You want a reaction.

---

#### Slide 3 — The Old World
**Title:** "The Senior Developer (2020)"
**Content:** Diagram of a single developer:
- Reads requirements → Writes code → Writes tests → Submits PR → Reviews code → Deploys
- One person, sequential, bottlenecked by their typing speed and knowledge

**Visual:** Single figure at a desk with code on screen. Linear arrows.

---

#### Slide 4 — The New World
**Title:** "The Agentic Architect (2026)"
**Content:** Diagram of one architect commanding multiple agents:
- Architect has vision and decisions → Agents #1-5 execute in parallel
- Branches, specs, tests, deployment — all agentic
- "You are the conductor. The agents are the orchestra."

**Visual:** One figure at the center, radiating connections to 5 agent icons, each on a branch.

---

#### Slide 5 — The Numbers
**Title:** "What Changes?"
**Content:** Side-by-side comparison table:

| Metric | Senior Developer | Agentic Architect |
|:-------|:----------------|:------------------|
| Feature delivery | 1-2 weeks | 1-2 hours |
| Branch parallelism | 1 (yourself) | 3-5 (agents) |
| Code review | Manual, slow | Agent-assisted, thorough |
| Test coverage | "I'll add tests later" | Tests before code |
| Documentation | "I'll document later" | Spec before code |

---

#### Slide 6 — The Role Change
**Title:** "Three Roles in Agentic Development"

| Role | Who | Does What |
|:-----|:----|:----------|
| **Architect** | You (human) | Vision, decisions, approval |
| **Agent** | AI (Claude, GPT, Gemini) | Research, coding, testing, documentation |
| **Protocol** | CODEX governance docs | Rules agents follow without asking |

**Speaker Notes:** Emphasize that you are not removing the human — you are *elevating* the human. The human does the hard part (thinking). The agents do the tedious part (typing).

---

#### Slide 7 — "But I Like Coding"
**Title:** "Let Go. Level Up."
**Content:**
- "Enjoying coding is not a business strategy."
- "Your value is in architectural decisions, not syntactically correct Python."
- "A general doesn't carry a rifle. A pilot doesn't flap the wings."
- The competitive advantage: companies with agentic architects ship 10x faster

---

#### Slide 8 — The Promise
**Title:** "By The End of This Training..."
**Content:**
- ✅ You will have a cloud VM running AI coding agents
- ✅ You will have directed agents to build a real application
- ✅ You will never look at a blank `main.py` the same way again

---

### Act 2: The AI Evolution (Slides 9-15, ~30 min)

---

#### Slide 9 — The Timeline
**Title:** "How We Got Here"
**Visual:** Horizontal timeline with logos:

```
2021          2022          2023          2024          2025          2026
  │             │             │             │             │             │
Codex       Copilot       ChatGPT      Claude 3.5   Claude 4.0    Opus 4.6
(OpenAI)    (GitHub)      (GPT-4)      Sonnet       Opus          GPT 5.4
                                                                  Gemini 3.1
```

**Speaker Notes:** Walk through each milestone. The acceleration is the story — 5 years from "autocomplete" to "autonomous developer."

---

#### Slide 10 — The Inflection Point
**Title:** "When Autocomplete Became Autonomous"
**Content:**
- 2022: Copilot completed your line of code
- 2023: ChatGPT wrote whole functions from descriptions
- 2024: Claude 3.5 understood entire codebases and refactored them
- 2025: Agents could run test suites, fix failures, and iterate autonomously
- **2026: Agents can own a feature branch end-to-end**

---

#### Slide 11 — The Big Three: Claude Opus 4.6
**Title:** "Claude Opus 4.6 — The Deep Thinker"
**Content:**
- **Strengths:** Deepest reasoning, longest context window, best at complex architecture, follows instructions precisely
- **Best for:** System design, complex refactoring, governance-heavy work
- **Weakness:** Can be slower, sometimes overthinks simple tasks
- **When to use:** Architecture phase, code review, research

---

#### Slide 12 — The Big Three: GPT 5.4
**Title:** "GPT 5.4 — The Generalist"
**Content:**
- **Strengths:** Broad knowledge, fast, excellent at rapid prototyping, strong tool use
- **Best for:** Boilerplate, API integration, documentation, quick iterations
- **Weakness:** Can be confidently wrong on niche topics
- **When to use:** Feature sprints, API glue code, documentation

---

#### Slide 13 — The Big Three: Gemini 3.1
**Title:** "Gemini 3.1 — The Google Native"
**Content:**
- **Strengths:** Google ecosystem integration, multimodal, built into Antigravity
- **Best for:** GCP projects, Antigravity IDE workflows, visual/multimodal tasks
- **Weakness:** Less battle-tested in long agentic coding sessions vs Claude
- **When to use:** Anything in Antigravity, GCP infrastructure, image/data analysis

---

#### Slide 14 — Multi-Model Strategy
**Title:** "Use All Three. They Have Different Superpowers."
**Content:** Matrix:

| Task | Best Model | Why |
|:-----|:-----------|:----|
| Research & architecture | Claude Opus 4.6 | Deep reasoning |
| Feature sprint (backend) | GPT 5.4 | Speed + breadth |
| Feature sprint (frontend) | Gemini 3.1 | Antigravity native |
| Code review | Claude Opus 4.6 | Catches subtle bugs |
| Testing | GPT 5.4 | Fast test generation |

**Speaker Notes:** This is where DarkGravity comes in — it orchestrates multiple models on the same task. Tease Day 3.

---

#### Slide 15 — The Swarming Concept
**Title:** "Agent Swarms: Adversarial Intelligence"
**Content:**
- A **swarm** sends the same task to multiple models
- Each model produces a solution
- A **synthesizer** merges the best parts
- An **auditor** verifies compliance and quality
- Result: better code than any single model produces alone

**Visual:** Diagram: Task → 3 models (parallel) → Synthesizer → Auditor → Final Output

---

### Act 3: The Agentic Loop & Governance (Slides 16-24, ~40 min)

---

#### Slide 16 — The Agentic Loop
**Title:** "Six Phases. Zero Typing."
**Content:** The loop diagram from GOV-005 §2:

```
Conversation → Specification → Sprint → Verification → Merge → Deploy
     ↑____________________________________________________________↓
```

---

#### Slide 17 — Phase 1: Conversation
**Title:** "Talk to Your Agent Like a Senior Developer"
**Content:**
- Describe what you want (in plain English)
- The agent asks clarifying questions
- You iterate until scope is clear
- **No vague requirements.** If it's vague, the agent will build the wrong thing.

---

#### Slide 18 — Phase 2: Specification
**Title:** "The Spec Is Written Before Any Code"
**Content:**
- Agent writes a formal specification document
- Lives in CODEX (the project's documentation system)
- You review and approve before coding begins
- "No building from memory."

---

#### Slide 19 — Phase 3: Sprint
**Title:** "One Agent. One Branch. One Purpose."
**Content:** Branch naming convention:
- `feat/EVO-001-short-description`
- `fix/DEF-001-short-description`
- `research/RES-001-short-description`

---

#### Slide 20 — Phase 4: Verification
**Title:** "The Tests Prove the Work"
**Content:** Testing pyramid (GOV-002):
- Static analysis → Unit → Property → Integration → E2E
- Fail fast: first failure halts the cascade
- "Untested code is broken code."

---

#### Slide 21 — Phase 5: Merge
**Title:** "No Merge Without Architect Approval"
**Content:**
- Agent provides merge summary (what changed, which spec, test results)
- **You approve.** This is not optional.
- Squash or rebase — clean history

---

#### Slide 22 — Phase 6: Deploy
**Title:** "The Architect Triggers. The Agent Executes."
**Content:**
- Agent prepares deployment
- Agent runs verification
- **You trigger deploy.** This is always a human decision.
- Agent verifies deployment health

---

#### Slide 23 — Why Governance Matters
**Title:** "Without Protocols, Agents Are Chaos"
**Content:**
- Agents are fast but not wise
- They'll write code that works but violates every standard
- They'll skip tests if you don't mandate them
- They'll create spaghetti if you don't enforce structure
- **The CODEX is your constitution. Agents follow it without asking.**

**Visual:** Two sides: "With Governance" (clean repo, passing tests, clear docs) vs "Without Governance" (500-line functions, no tests, no docs)

---

#### Slide 24 — Closing
**Title:** "The Architect Thinks. The Agents Build."
**Content:**
- Day 2: I build a full-stack web app live — you watch
- Day 3: You build your war room + start your own app
- Day 4: Continue building with agents
- Day 5: Show & Tell, advanced topics, and what's next
- **"Fast doesn't mean reckless. It means every minute counts."**

**Homework:**
1. Activate Google One Ultra
2. Install Google Antigravity on your laptop
3. Come ready for Day 2 with your cloud console open

---

## Slide Design Guidelines

| Element | Guideline |
|:--------|:----------|
| **Background** | Dark (near-black) with subtle gradient |
| **Text** | White primary, accent colors for highlights |
| **Fonts** | Sans-serif (Inter, Roboto, or similar) |
| **Diagrams** | High contrast, labeled arrows, minimal clutter |
| **Code Samples** | Syntax-highlighted blocks on dark background |
| **Animations** | Minimal — reveal bullet points sequentially, no flying text |
| **Slide Count** | ~24 slides for ~90 min of content (remaining time is Q&A + demo) |

---

> **"You are not being replaced. You are being promoted. Welcome to the era of the Architect."**
