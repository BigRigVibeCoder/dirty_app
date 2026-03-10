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
version: 2.0.0
---

> **BLUF:** Complete slide-by-slide content outline with instructor talking points for the Day 1 PowerPoint deck (~90 min). Covers the identity shift from Senior Developer to Agentic Architect, the AI evolution timeline, the Agentic Loop, and why governance is the force multiplier. Each slide includes visual direction, bullet content, and detailed talking points the instructor can follow live.

# Day 1 Slide Deck: "You Are No Longer a Developer"

**Target Duration:** ~90 minutes (3 acts + Q&A buffer)
**Tone:** Provocative, energetic, aspirational — not a lecture, a wake-up call

---

## Act 1: The Identity Shift (Slides 1–8, ~25 min)

**Goal:** Break the students' mental model. They walked in as Senior Developers. They'll leave as something else.

---

### Slide 1 — Title Slide

**Title:** "You Are No Longer a Developer"
**Subtitle:** The Agentic Architect Paradigm
**Visual:** Dark gradient background, minimalist. Your name, date, Sightsource logo.

**🎤 TALKING POINTS:**
- Don't explain the title yet. Just let it sit.
- "Good morning. Let me start with a statement that might bother some of you."
- Read the title aloud. Pause. Let the room react.
- "By the end of today, you'll understand why I said that. And by the end of this week, you'll agree."
- Set the ground rules: phones on silent, questions anytime, this is interactive.

---

### Slide 2 — The Question

**Title:** "What Is Your Job?"
**Content:**
- "If you're still writing `for` loops in 2026, you're doing it wrong."
- Provocative question: "When was the last time you hand-assembled machine code?"
- Point: Just as compilers replaced hand-assembly, agents replace hand-coding.

**🎤 TALKING POINTS:**
- Ask the room directly: "How many of you wrote code yesterday?" (hands go up)
- "How many of you hand-assembled machine code yesterday?" (no hands)
- "There was a time when writing machine code was THE job. Then compilers came and everyone said 'that's not real programming.' Sound familiar?"
- "Agents are the next compiler. They don't replace you — they promote you. A compiler didn't make you less of a programmer. It made you a *higher-level* programmer. That's what's happening right now."
- Let this sink in. This analogy is the foundation of the entire training.

---

### Slide 3 — The Old World

**Title:** "The Senior Developer (2020)"
**Content:** Diagram of a single developer:
- Reads requirements → Writes code → Writes tests → Submits PR → Reviews code → Deploys
- One person, sequential, bottlenecked by typing speed and knowledge

**Visual:** Single figure at a desk with code on screen. Linear arrows left to right.

**🎤 TALKING POINTS:**
- "This is you for the last 10-20 years. Raise your hand if this looks familiar."
- "Notice it's sequential. You can't deploy until you review. You can't review until you test. You can't test until you code. And you can only type so fast."
- "The bottleneck isn't your intelligence. It's your fingers. You can *think* faster than you can *type*. You always could."
- "What if you could remove the typing?"

---

### Slide 4 — The New World

**Title:** "The Agentic Architect (2026)"
**Content:** Diagram of one architect commanding multiple agents:
- Architect has vision and decisions → Agents #1-5 execute in parallel
- Branches, specs, tests, deployment — all agentic
- "You are the conductor. The agents are the orchestra."

**Visual:** One figure at the center, radiating connections to 5 agent icons, each on a separate branch.

**🎤 TALKING POINTS:**
- "Same project, same outcome, completely different workflow."
- "Notice there are 5 agents working *simultaneously*. One is building the backend API. One is building the frontend. One is writing tests. One is doing research. And you? You're *directing*."
- "You went from the musician to the conductor. Same music. Ten times faster."
- Point at the diagram: "This is what your desk looks like on Day 3. Multiple terminals, multiple agents, one architect — you."
- "The job title changes. The job *description* changes. But the value doesn't go down — it goes *up*."

---

### Slide 5 — The Numbers

**Title:** "What Changes?"
**Content:** Side-by-side comparison table:

| Metric | Senior Developer | Agentic Architect |
|:-------|:----------------|:------------------|
| Feature delivery | 1-2 weeks | 1-2 hours |
| Branch parallelism | 1 (yourself) | 3-5 (agents) |
| Code review | Manual, slow | Agent-assisted, thorough |
| Test coverage | "I'll add tests later" | Tests before code |
| Documentation | "I'll document later" | Spec before code |

**🎤 TALKING POINTS:**
- "I know what you're thinking. '1-2 hours? That's a lie.' I'll prove it tomorrow. Day 2, I will build a full-stack web application from scratch in front of you, live, in about 2-3 hours. No pre-written code. No tricks."
- Point at "I'll add tests later" — "Be honest — how many of you have said this in the last month?" (laughs) "That line is why agents are better. The governance REQUIRES tests before merge. The agent can't skip it."
- "The biggest difference isn't speed. It's *discipline*. Agents don't cut corners when you give them rules."

---

### Slide 6 — The Role Change

**Title:** "Three Roles in Agentic Development"

| Role | Who | Does What |
|:-----|:----|:----------|
| **Architect** | You (human) | Vision, decisions, approval |
| **Agent** | AI (Claude, GPT, Gemini) | Research, coding, testing, documentation |
| **Protocol** | CODEX governance docs | Rules agents follow without asking |

**🎤 TALKING POINTS:**
- "There are three players. You, the agents, and the protocols."
- "The Architect — you — makes decisions. What to build. Whether the design is right. Whether to merge. Whether to deploy. These are HUMAN decisions."
- "The Agent does the labor. Coding. Testing. Documenting. Research. These are MACHINE tasks."
- "But here's the secret sauce — Protocol. The governance docs. Without them, the agent is a wild horse. With them, the agent is a trained professional. Tomorrow, you'll see me reference governance docs in my prompts. That's how the agent knows what 'good code' looks like."
- **Key moment:** "Governance is the difference between an agent that writes slop and an agent that writes production-grade code."

---

### Slide 7 — "But I Like Coding"

**Title:** "Let Go. Level Up."
**Content:**
- "Enjoying coding is not a business strategy."
- "Your value is in architectural decisions, not syntactically correct Python."
- "A general doesn't carry a rifle. A pilot doesn't flap the wings."
- The competitive advantage: companies with agentic architects ship 10x faster

**🎤 TALKING POINTS:**
- This is the slide where you might get pushback. Lean into it.
- "Listen, I love coding too. I've been coding for [your years]. But I had to ask myself a hard question: am I coding because it's the best use of my time, or because it's comfortable?"
- "Here's the business reality. If Company A has 5 senior devs writing code by hand, and Company B has 2 agentic architects commanding 10 agents — who ships faster? Who's cheaper? Who wins the contract?"
- "Your boss doesn't care if you enjoy writing for loops. Your boss cares about delivery speed and code quality. This training makes you faster AND better."
- "If you still want to code after this training, fine. But you'll be coding differently — you'll code *through* agents."

---

### Slide 8 — The Promise

**Title:** "By The End of This Training..."
**Content:**
- ✅ You will have a cloud VM running AI coding agents
- ✅ You will have directed agents to build a real application
- ✅ You will understand the full agentic loop — from conversation to deployment
- ✅ You will never look at a blank `main.py` the same way again

**🎤 TALKING POINTS:**
- "This is not a lecture series. This is hands-on."
- "By Friday, you will have built something real. Your own application, on your own VM, using your own agents. Not a tutorial — a real thing."
- "Day 2, I build live in front of you. Day 3, you set up your war room and start your own builds. Days 4-5, you're flying solo with me coaching."
- "Any questions before we look at the technology?" (Take 2-3 questions if they come)

---

## Act 2: The AI Evolution (Slides 9–15, ~25 min)

**Goal:** Give students context on where AI development is, which models exist, and why multi-model strategy matters. This is the "technology landscape" portion.

---

### Slide 9 — The Timeline

**Title:** "How We Got Here"
**Visual:** Horizontal timeline with logos:

```
2021          2022          2023          2024          2025          2026
  │             │             │             │             │             │
Codex       Copilot       ChatGPT      Claude 3.5   Claude 4.0    Opus 4.6
(OpenAI)    (GitHub)      (GPT-4)      Sonnet       Opus          GPT 5.4
                                                                   Gemini 3.1
```

**🎤 TALKING POINTS:**
- Walk the timeline left to right, slowly.
- "2021 — Codex. OpenAI released the first model that could write code from natural language. It was mostly a toy. It could write a function if you described it perfectly."
- "2022 — Copilot. GitHub put Codex into VS Code. This one you all probably used. It autocompleted your code. Sometimes wrong. But it was the first time AI was IN your editor."
- "2023 — GPT-4 / ChatGPT. The public explosion. Now the model could hold a conversation, understand context, write entire files. But you still had to copy-paste everything."
- "2024 — Claude 3.5 Sonnet. This is where things shifted. Anthropic released a model that could understand an entire codebase, not just one file. It could do multi-file refactors."
- "2025 — the IDE tools matured. Cursor, Windsurf, Antigravity — they put the models inside the IDE with terminal access, file editing, browser control. The agent could actually *do things*, not just suggest."
- "2026 — now. The models can own a feature branch end-to-end. That's what we're training on."

---

### Slide 10 — The Inflection Point

**Title:** "When Autocomplete Became Autonomous"
**Content:**
- 2022: Copilot completed your line of code
- 2023: ChatGPT wrote whole functions from descriptions
- 2024: Claude 3.5 understood entire codebases and refactored them
- 2025: Agents could run test suites, fix failures, and iterate autonomously
- **2026: Agents can own a feature branch end-to-end**

**🎤 TALKING POINTS:**
- "The key shift happened between 2024 and 2025. Before that, the AI was a *helper*. After that, it became a *worker*."
- "A helper suggests. A worker does. The difference is autonomy."
- "In 2024, you told Claude 'refactor this function' and it gave you the code. You copy-pasted it. In 2025, you tell the agent 'refactor this function' and it edits the file, runs the tests, fixes any failures, and commits — all without you touching the keyboard."
- "That's the inflection point. That's why this training exists. Because the tools are now powerful enough that *how you direct agents* matters more than *how you write code*."

---

### Slide 11 — The Big Three: Claude Opus 4.6

**Title:** "Claude Opus 4.6 — The Deep Thinker"
**Content:**
- **Strengths:** Deepest reasoning, longest context window, best at complex architecture, follows instructions precisely
- **Best for:** System design, complex refactoring, governance-heavy work
- **Weakness:** Can be slower, sometimes overthinks simple tasks
- **When to use:** Architecture phase, code review, research

**🎤 TALKING POINTS:**
- "Claude is the philosopher. If you need something *thought through* — system design, a complex refactor, understanding a 10,000-line codebase — this is your model."
- "It follows instructions precisely. If your governance says 'no functions over 60 lines,' Claude will not write a function over 60 lines. Period."
- "The downside? Sometimes it overthinks. You ask for a simple utility function and it gives you an abstract base class with three interfaces. You learn to prompt it correctly."

---

### Slide 12 — The Big Three: GPT 5.4

**Title:** "GPT 5.4 — The Generalist"
**Content:**
- **Strengths:** Broad knowledge, fast, excellent at rapid prototyping, strong tool use
- **Best for:** Boilerplate, API integration, documentation, quick iterations
- **Weakness:** Can be confidently wrong on niche topics
- **When to use:** Feature sprints, API glue code, documentation

**🎤 TALKING POINTS:**
- "GPT is the sprinter. It's the fastest model for cranking out code. If you need a REST API built in 20 minutes, GPT is your agent."
- "The weakness to watch: it will confidently hallucinate an API that doesn't exist. It will write a beautiful function call to a library method that was never real. Claude is less likely to do this."
- "Use it for speed work. Don't use it as your sole reviewer."

---

### Slide 13 — The Big Three: Gemini 3.1

**Title:** "Gemini 3.1 — The Google Native"
**Content:**
- **Strengths:** Google ecosystem integration, multimodal, built into Antigravity
- **Best for:** GCP projects, Antigravity IDE workflows, visual/multimodal tasks
- **Weakness:** Less battle-tested in long agentic coding sessions vs Claude
- **When to use:** Anything in Antigravity, GCP infrastructure, image/data analysis

**🎤 TALKING POINTS:**
- "Gemini is the one that's baked into our IDE — Antigravity. When you're working in Antigravity, Gemini has native access to your files, terminal, browser. It can run commands, edit files, take screenshots."
- "It's also multimodal — you can show it a screenshot of a UI bug and it understands what you're looking at."
- "We'll use Gemini the most in this training because we're working inside Antigravity."

---

### Slide 14 — Multi-Model Strategy

**Title:** "Use All Three. They Have Different Superpowers."
**Content:** Matrix:

| Task | Best Model | Why |
|:-----|:-----------|:----|
| Research & architecture | Claude Opus 4.6 | Deep reasoning |
| Feature sprint (backend) | GPT 5.4 | Speed + breadth |
| Feature sprint (frontend) | Gemini 3.1 | Antigravity native |
| Code review | Claude Opus 4.6 | Catches subtle bugs |
| Testing | GPT 5.4 | Fast test generation |

**🎤 TALKING POINTS:**
- "You wouldn't use a hammer for every job. Same with models. Match the model to the task."
- "This is where DarkGravity comes in. DarkGravity is a swarm engine — it sends the same task to multiple models, gets multiple solutions, and synthesizes the best parts."
- "I'll show you DarkGravity in action this week. For now, just know: multi-model is better than single-model."

---

### Slide 15 — The Swarming Concept

**Title:** "Agent Swarms: Adversarial Intelligence"
**Content:**
- A **swarm** sends the same task to multiple models
- Each model produces a solution
- A **synthesizer** merges the best parts
- An **auditor** verifies compliance and quality
- Result: better code than any single model produces alone

**Visual:** Diagram: Task → 3 models (parallel) → Synthesizer → Auditor → Final Output

**🎤 TALKING POINTS:**
- "Think of it like peer review on steroids. Three developers each write a solution. A senior dev reads all three and picks the best parts. Then a QA manager reviews the merged result."
- "That's what DarkGravity does, except the 'developers' are AI models and the whole process takes 2 minutes instead of 3 days."
- "This is Sightsource's unfair advantage. You're not just using AI — you're using AI that reviews *itself*."
- Transition: "OK, we know the tools. Now let's talk about the *workflow*. How do you actually use this stuff day to day?"

---

## Act 3: The Agentic Loop & Governance (Slides 16–24, ~35 min)

**Goal:** Teach the operational workflow. This is the practical core — how the Agentic Loop works, why governance matters, and what they'll be doing for the rest of the week.

---

### Slide 16 — The Agentic Loop

**Title:** "Six Phases. Zero Typing."
**Content:** The loop diagram from GOV-005 §2:

```
Conversation → Specification → Sprint → Verification → Merge → Deploy
     ↑____________________________________________________________↓
```

**🎤 TALKING POINTS:**
- "This is the Agentic Loop. This is GOV-005. This is the single most important diagram you'll see all week."
- Point to each phase: "Conversation — you talk to the agent. Specification — the agent writes a formal doc. Sprint — the agent builds on a branch. Verification — the agent runs tests. Merge — you approve. Deploy — you trigger, agent executes."
- "Notice what's missing? Typing code. You don't write code. You *direct* agents who write code."
- "We're going to walk through each phase in detail. Take notes — this is the workflow for the rest of the week."

---

### Slide 17 — Phase 1: Conversation

**Title:** "Talk to Your Agent Like a Senior Developer"
**Content:**
- Describe what you want (in plain English)
- The agent asks clarifying questions
- You iterate until scope is clear
- **No vague requirements.** If it's vague, the agent will build the wrong thing.

**🎤 TALKING POINTS:**
- "Phase 1 is where most people fail. They say 'build me a web app' and then wonder why the agent builds garbage."
- **Teaching moment — this is the prompt engineering lesson (from your earlier discussion):**
- "Bad prompt: 'Build me a web app.' Good prompt: 'Build the backend API per BLU-002 using FastAPI with SQLAlchemy, following the coding standards in GOV-003. Start with the user authentication endpoints.'"
- "See the difference? The good prompt references specific docs (BLU-002, GOV-003), specifies the technology (FastAPI), and scopes the work (auth endpoints only)."
- "The more specific your conversation, the better the agent's output. You'll see me do this live tomorrow."
- "If the agent builds something wrong, it's almost always because your prompt was vague. Don't blame the agent — fix your prompt."

---

### Slide 18 — Phase 2: Specification

**Title:** "The Spec Is Written Before Any Code"
**Content:**
- Agent writes a formal specification document
- Lives in CODEX (the project's documentation system)
- You review and approve before coding begins
- "No building from memory."

**🎤 TALKING POINTS:**
- "This is the discipline that separates an Agentic Architect from someone just messing around with ChatGPT."
- "Before any code is written, there is a spec. The agent writes it. You review it. If it's wrong, you say 'change X.' If it's right, you say 'go.'"
- "Why? Because the spec becomes the source of truth. Tests trace back to it. Code traces back to it. When something breaks in 6 months, you look at the spec, not at some Slack message."
- "This is where CODEX comes in. CODEX is the documentation system — every spec, every blueprint, every defect report lives in CODEX. It's versioned. It's searchable. The MANIFEST.yaml file gives agents a map of everything."

---

### Slide 19 — Phase 3: Sprint

**Title:** "One Agent. One Branch. One Purpose."
**Content:** Branch naming convention:
- `feat/EVO-001-backend-api`
- `fix/DEF-001-null-check-crash`
- `research/RES-001-auth-alternatives`

**🎤 TALKING POINTS:**
- "A sprint is scope-bounded, not time-bounded. It ends when the spec is done, not when the clock runs out."
- "One agent per branch. No two agents edit the same files. That's how you avoid merge conflicts."
- "Notice the branch names include the CODEX doc ID. `feat/EVO-001-backend-api` tells you: this is a feature branch, implementing EVO-001, building the backend API. Traceability is built into the *name*."
- "When I build tomorrow, you'll see me kick off 2-3 branches simultaneously. One for the backend, one for the frontend. Two agents, working in parallel, on separate branches. That's 2x the output of a single developer."

---

### Slide 20 — Phase 4: Verification

**Title:** "The Tests Prove the Work"
**Content:** Testing pyramid (GOV-002):
- Static analysis → Unit → Property → Integration → E2E
- Fail fast: first failure halts the cascade
- "Untested code is broken code."

**🎤 TALKING POINTS:**
- "Every merge requires passing tests. This is GOV-002. The agent can't skip it."
- "The testing pyramid runs from fastest to slowest. Static analysis first — linting, type checking. Then unit tests. Then integration. Then end-to-end. If static analysis fails, everything else stops."
- "Here's the beauty: the AGENT writes the tests. You don't write tests anymore. You write governance docs that tell the agent what kind of tests to write. The agent reads GOV-002 and knows exactly what 'done' looks like."
- "An agent that writes code without tests is an agent that didn't read the governance. If that happens, you point it to GOV-002 and say 'try again.'"
- **Key teaching moment:** "When the agent produces bad output, don't explain the problem in detail. Just point it to the governance doc. 'Review GOV-002 and rewrite the tests per §4.' That's how you direct agents efficiently."

---

### Slide 21 — Phase 5: Merge

**Title:** "No Merge Without Architect Approval"
**Content:**
- Agent provides merge summary (what changed, which spec, test results)
- **You approve.** This is not optional.
- Squash or rebase — clean history

**🎤 TALKING POINTS:**
- "The human is always in the loop at merge time. The agent can build anything it wants on a branch. But NOTHING goes into main without your approval."
- "This is the safety net. If the agent built something wrong, you catch it here."
- "The agent provides a summary — here's what I changed, here's which spec I was implementing, here are the test results. You scan it, and if it looks good, you say 'merge.'"
- "If you're not sure, you can ask the agent: 'Walk me through the changes in routes.py.' The agent will explain every change."

---

### Slide 22 — Phase 6: Deploy

**Title:** "The Architect Triggers. The Agent Executes."
**Content:**
- Agent prepares deployment
- Agent runs verification
- **You trigger deploy.** This is always a human decision.
- Agent verifies deployment health

**🎤 TALKING POINTS:**
- "Deployment is the one thing I will never hand fully to an agent. The agent can PREPARE the deployment. The agent can RUN the health checks. But the button? That's you."
- "Why? Because if something goes wrong in production, a human needs to have made the decision. That's accountability."
- "The agent will say 'everything looks good, ready to deploy.' And you say 'do it.' That's the workflow."

---

### Slide 23 — Why Governance Matters

**Title:** "Without Protocols, Agents Are Chaos"
**Content:**
- Agents are fast but not wise
- They'll write code that works but violates every standard
- They'll skip tests if you don't mandate them
- They'll create spaghetti if you don't enforce structure
- **The CODEX is your constitution. Agents follow it without asking.**

**Visual:** Two sides: "With Governance" (clean repo, passing tests, clear docs) vs "Without Governance" (500-line functions, no tests, no docs)

**🎤 TALKING POINTS:**
- "This is the most important slide in the deck."
- "Without governance, an agent will write you a 500-line function with no comments, no tests, no error handling, and it will *work*. It will pass. It will run. And it will be unmaintainable garbage."
- "With governance — with GOV-003 (our coding standard) — the SAME agent writes clean, commented, 60-line max functions with full error handling and type hints. Same agent. Different instructions."
- "The governance docs are the difference between a coding toy and a production engineering tool."
- "This week, I'll show you the six governance docs we use: Documentation Standard, Testing Protocol, Coding Standard, Error Handling, the Agentic Loop, and Logging. They're already written. The agents read them. Your job is to point agents at them when they stray."
- **The punchline:** "Governance is the *force multiplier*. Speed without governance is just fast chaos. Speed WITH governance is a competitive advantage."

---

### Slide 24 — Closing

**Title:** "The Architect Thinks. The Agents Build."
**Content:**
- Day 2: I build a full-stack web app live — you watch
- Day 3: You build your war room + start your own app
- Day 4: Continue building with agents
- Day 5: Show & Tell, advanced topics, and what's next
- **"Fast doesn't mean reckless. It means every minute counts."**

**Homework:**
1. Activate Google One Ultra ($249.99/mo plan)
2. Install Google Antigravity on your laptop
3. Come ready for Day 2 with your cloud console open

**🎤 TALKING POINTS:**
- "Here's your roadmap for the week."
- "Tomorrow, Day 2 — I build a real application live in front of you. No pre-written code. I start from an empty repo at 9 AM and by lunchtime there's a working full-stack web app. You watch the entire process — the prompts, the governance, the branch strategy, the testing."
- "Day 3 — your turn. You set up your own cloud VM, install the agentic stack (Antigravity, DarkGravity, Tailscale, NoMachine), and start building your own project."
- "Days 4-5 — you keep building. I'm coaching. Day 5 afternoon, we do Show & Tell and talk about what's next."
- "Tonight, I need you to do three things." (Go through the homework)
- "Any questions before we wrap?" (Take questions)
- End with the closing quote: **"You are not being replaced. You are being promoted. Welcome to the era of the Architect."**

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
| **Slide Count** | 24 slides for ~90 min of content (remaining time is Q&A + demo) |

---

## Timing Guide

| Act | Slides | Target Duration | Key Moment |
|:----|:-------|:----------------|:-----------|
| **Act 1: Identity Shift** | 1–8 | ~25 min | Slide 5 — "I'll prove it tomorrow" |
| **Act 2: AI Evolution** | 9–15 | ~25 min | Slide 14 — Multi-model strategy |
| **Act 3: Loop & Governance** | 16–24 | ~35 min | Slide 23 — "Most important slide" |
| **Buffer** | — | ~5 min | Q&A, transitions |

---

> **"You are not being replaced. You are being promoted. Welcome to the era of the Architect."**
