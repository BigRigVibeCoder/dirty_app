---
id: BLU-001
title: "Agentic Architect Training Curriculum"
type: reference
status: APPROVED
owner: architect
agents: [all]
tags: [training, curriculum, agentic-development, governance]
related: [GOV-005, BLU-002, BLU-003, RUN-001, RUN-002, RUN-003, RUN-004, RES-001, RES-002]
created: 2026-03-06
updated: 2026-03-09
version: 3.1.0
---

> **BLUF:** Five half-day training program (starting March 26, 2026) that transforms senior developers at Sightsource, LLC into Agentic Architects. Day 1: paradigm shift. Day 2: live cooking show (build a full-stack web app). Day 3: students build VMs + start their own apps. Day 4: continue building. Day 5: show & tell, advanced topics, and sales strategy. Afternoons are reserved for independent practice and validation.

# Agentic Architect Training Curriculum

> **"The Architect thinks. The agents build. The tests prove. The logs remember."**

---

## 1. Program Overview

| Field | Value |
|:------|:------|
| **Client** | Sightsource, LLC (Ali Tahbaz) |
| **Audience** | ~10 senior software developers |
| **Format** | 5 half-days (~4 hours each morning) |
| **Independent Time** | Afternoons reserved for validation testing, practice, and questions |
| **Structure** | Day 1: Learn → Day 2: Watch → Day 3: Build Your Stack + Start Building → Day 4: Continue Building → Day 5: Level Up |
| **Prerequisites** | Google One Ultra plan, laptop, GitHub account, cloud console |
| **Rate** | $75/hr (agreed with Ali, Mar 9) |

### Confirmed Schedule

| Day | Date | Status |
|:----|:-----|:-------|
| Day 1 | **Wed, March 26** | Confirmed |
| Day 2 | **Thu, March 27** | Confirmed |
| Day 3 | **Mon, March 31** | Confirmed |
| Day 4 | TBD (Apr 1-2 likely) | Pending — based on how Days 1-2 go |
| Day 5 | TBD | Pending |

> See [RES-002](file:///home/bdavidriggins/Documents/train_agentic_architect/CODEX/70_RESEARCH/RES-002_AliCommunicationLog.md) for full communication log.

---

## 2. Program Flow

```
  ┌──────────────────────────────────────────────────────────────┐
  │                    5-DAY TRAINING ARC                        │
  │          Half-days (mornings) + independent practice (PM)    │
  │                                                              │
  │  PRE-WORK (before Day 1)                                    │
  │  └── Activate Google One Ultra                               │
  │                                                              │
  │  DAY 1: "You Are No Longer a Developer"        [LEARN]       │
  │  ├── PowerPoint: Paradigm Shift + AI Evolution               │
  │  ├── The Agentic Loop (GOV-005)                              │
  │  ├── Why governance matters                                  │
  │  └── Quick side-by-side demo: manual coding vs agentic       │
  │  PM: Activate Ultra, install Antigravity on laptop           │
  │                                                              │
  │  DAY 2: "Cooking with Fire"                    [WATCH]       │
  │  ├── Build ServiceDesk Pro (full-stack web app) from scratch │
  │  ├── DarkGravity research swarm (multi-model)                │
  │  ├── Parallel agent sprints (backend API + frontend UI)      │
  │  └── Test → Merge → Ship — live, no pre-testing              │
  │  PM: Students explore Antigravity on their laptops           │
  │                                                              │
  │  DAY 3: "Build Your War Room + Start Building" [DO]          │
  │  ├── Students create GCP VMs + install agentic stack         │
  │  ├── Breakout sessions for VM/Git/GCP weak spots             │
  │  ├── Fork template + pick a project                          │
  │  └── Start the Agentic Loop on their own app                 │
  │  PM: Continue VM setup + building                            │
  │                                                              │
  │  DAY 4: "Your First Agentic Sprint"            [BUILD]       │
  │  ├── Continue building (or start if Day 3 ran long)          │
  │  ├── Instructor circulates for coaching                      │
  │  ├── Test → Merge → Ship their own app                       │
  │  └── Polish for Show & Tell                                  │
  │  PM: Finalize app + prepare demo                             │
  │                                                              │
  │  DAY 5: "Level Up"                             [EVOLVE]      │
  │  ├── Show & Tell: each student demos their app               │
  │  ├── Retrospective: what worked, what surprised              │
  │  ├── Advanced: multi-model swarming + DarkGravity            │
  │  ├── Sales strategy: applying this to client work            │
  │  └── Graduation + next steps                                 │
  └──────────────────────────────────────────────────────────────┘
```

---

## 3. Day Details

### Day 1 — "You Are No Longer a Developer" (~4h) — Mar 26

**Objective:** Paradigm shift. Students understand the Agentic Architect role and are motivated to build during Days 2-5.

| Block | Duration | Content |
|:------|:---------|:--------|
| **Act 1: Identity Shift** | 20 min | Senior Developer → Agentic Architect. "You should no longer be coding." |
| **Act 2: AI Evolution** | 30 min | Copilot (2022) → ChatGPT → Claude 3.5 → Opus 4.6 / GPT 5.4 / Gemini 3.1 |
| **Act 3: The Big Three** | 20 min | Claude strengths (deep reasoning), GPT strengths (speed/breadth), Gemini strengths (Google-native) |
| **Act 4: The Agentic Loop** | 40 min | GOV-005 walkthrough: Conversation → Spec → Sprint → Verify → Merge → Deploy |
| **Act 5: Governance** | 30 min | Why protocols matter. CODEX overview. Agents as real entities that need rules. |
| **Act 6: Quick Demo** | 20 min | Side-by-side: manual coding vs agentic sprint — same feature, time comparison |
| **Day 2 Preview** | 10 min | Walk through what's coming tomorrow. Pre-work: activate Google One Ultra. |
| **Q&A Buffer** | 10 min | Open discussion |

**Key Messages:**
- "You are not being replaced. You are being promoted."
- "Without governance, agents are chaos. With governance, they're a force multiplier."
- "The CODEX is your constitution. Agents follow it without asking."

**Materials:** RES-001 slide deck, GOV-005 handout

**Afternoon (independent):** Activate Google One Ultra. Install Antigravity on laptop. Review RUN-001 + RUN-002.

---

### Day 2 — "Cooking with Fire" (~4h) — Mar 27

**Objective:** Students participate in building a complete full-stack web app with agents — from research through deployment. Uses the **"Sous Chef" model**: students craft the prompts, instructor executes. Live, raw, warts and all. Checkpoint commits provide timeline insurance.

**Collaboration Model:** Sous Chef — students drive prompts, instructor executes. See RUN-004 for detailed facilitation notes.

| Block | Duration | Content | Engagement |
|:------|:---------|:--------|:-----------|
| **Demo App Intro** | 10 min | Introduce ServiceDesk Pro (BLU-002) | Set ground rules: "You write the prompts, I type them" |
| **Template Fork** | 5 min | Fork `agentic_architect`, review CODEX structure | Students identify governance docs in the repo |
| **DarkGravity Research Swarm** | 25 min | Run research swarm: "Design a client portal web app" | 🔮 Predict: "What will the swarm disagree about?" |
| **Multi-Model Compare** | 15 min | Same prompt → Claude vs GPT vs Gemini | 🧪 Micro-Lab: 3 teams own 3 models, each presents 1-min verdict |
| **Spec Generation** | 15 min | Agent writes project spec + feature specs (EVO-001, EVO-002) | 🍳 Sous Chef: room dictates the spec prompt |
| **Branch Creation** | 5 min | Create `feat/EVO-001-backend-api` + `feat/EVO-002-frontend-ui` | Checkpoint 2 committed |
| **Parallel Agent Sprints** | 45 min | Agent #1: FastAPI backend, Agent #2: React frontend (2 terminals) | 🍳 Sous Chef: students draft prompts; 🔮 Predict: "How many endpoints?" |
| **Course Correction** | 10 min | Redirect agents mid-sprint (GOV-005 checkpoints) | Show what happens with vague vs precise governance references |
| **Testing Phase** | 15 min | Static analysis → unit tests → integration per GOV-002 | 🔮 Predict: "What will fail? Which test?" |
| **Merge & Ship** | 15 min | PR summary → review → squash merge → integration → run both servers | Students vote: "Approve or reject this merge?" |
| **Live Walkthrough** | 15 min | Add a client, create ticket, complete it, generate invoice | Students call out the steps |
| **Debrief** | 10 min | "We built this without writing code. Day 3 you build yours." | Retro: "What surprised you about the prompts?" |

**Checkpoint Commits (Timeline Insurance):**
- CP-0: Empty template with CODEX → CP-1: After research output → CP-2: After spec generation → CP-3: Backend API working → CP-4: Frontend working → CP-5: Integrated + tests passing
- If any phase runs long, instructor skips ahead to next checkpoint: *"In the interest of time, let me show you what the agent produced."*
- See RUN-004 §3.3 for full checkpoint plan and escalation tiers.

**Key Messages:**
- "The Architect never writes code. The Architect directs, reviews, approves."
- "Notice what happened when the prompt was vague? The agent built the wrong thing. Prompt quality IS your job."
- "Governance is the difference between a toy and production code."
- "This app could be reskinned and sold to a client tomorrow."

**Materials:** BLU-002, RUN-004 (instructor guide), DarkGravity repo, instructor VM with Node.js + Python pre-installed, checkpoint commits pre-built

**Afternoon (independent):** Students explore Antigravity on their laptops. Try agent prompts using what they learned about prompt quality today. Come back Day 3 ready to build.

---

### Day 3 — "Build Your War Room + Start Building" (~4h) — Mar 31

**Objective:** Students build their own cloud VMs, install the agentic stack, and begin building their assigned web app. Breakout sessions address individual weak spots.

| Block | Duration | Content |
|:------|:---------|:--------|
| **Day 3 Overview** | 10 min | Today: build your environment, pick your project, start building |
| **VM Creation** | 45 min | Students create their own Ubuntu VMs on GCP (or AWS/Azure) per RUN-001 |
| **Stack Install** | 45 min | Tailscale + NoMachine + Antigravity + Node.js + Python per RUN-002 |
| **Breakout Sessions** | 30 min | Instructor floats — help with VM/Git/GCP/Tailscale issues as they arise |
| **Project Selection** | 15 min | Pick from project menu (RUN-003) or propose own idea |
| **Start the Agentic Loop** | 45 min | Fork template → Conversation phase → Agent writes spec |
| **Status Check** | 10 min | Group sync — who's running, who needs help |

> **Breakout model:** No formal breakout schedule. Instructor circulates. If multiple students hit the same wall (e.g. Git SSH), pull them aside for a 10-min group fix. Senior devs who finish early help their peers.

**Checkpoint:** Every student has: working VM, agentic stack verified, project selected, spec written.

**Materials:** RUN-001, RUN-002, RUN-003 lab exercise packet

**Afternoon (independent):** Continue building. Students should have at least one feature branch with code by end of day.

---

### Day 4 — "Your First Agentic Sprint" (~4h) — TBD

**Objective:** Students continue building their web apps. Focus shifts from setup to pure agentic development — directing agents through the full loop.

| Block | Duration | Content |
|:------|:---------|:--------|
| **Status Check** | 15 min | Where is everyone? What's working, what's stuck? |
| **Continue Sprints** | 90 min | Agent builds backend + frontend on feature branches |
| **Breakout: Advanced Topics** | 30 min | As needed: multi-model comparison, debugging agent output, governance enforcement |
| **Test + Merge** | 30 min | Run tests, merge branches, wire integration |
| **Ship It** | 15 min | Run the finished app |
| **Polish Time** | 30 min | Prep for Show & Tell. Add finishing touches. |
| **Day 5 Preview** | 10 min | "Tomorrow: you demo. Prepare a 3-minute walkthrough." |

**Lab Project Options** (from RUN-003):
1. Client Dashboard (mini ServiceDesk variant)
2. Team Task Board (kanban-style web app)
3. Inventory Tracker (products, quantities, alerts)
4. Student's own idea (instructor-approved)

**Materials:** RUN-003 lab exercise packet

**Afternoon (independent):** Finalize app. Polish for Show & Tell. Prepare 3-minute demo.

---

### Day 5 — "Level Up" (~4h) — TBD

**Objective:** Celebrate work done, share learnings, introduce advanced topics, and plant the seed for applying this methodology to client work.

| Block | Duration | Content |
|:------|:---------|:--------|
| **Show & Tell** | 40 min | Each student demos their app (~3-4 min each) |
| **Retrospective** | 20 min | Group: What worked? What surprised you? What would you change? |
| **Advanced: Multi-Model Swarming** | 30 min | DarkGravity deep dive — adversarial review, model cascading |
| **Advanced: Real-World Patterns** | 30 min | Brownfield codebases, TypeScript/React, cloud deployment |
| **Sales Discussion** | 30 min | How does Sightsource sell this? Service tiers, client pitches — REF: BLU-003 |
| **Graduation** | 20 min | Deliverables review, advanced resources, ongoing support model |

**Deliverables — Each Student Walks Away With:**
- Forked `agentic_architect` template with governance protocols
- A working VM with the full Antigravity stack (built by the student)
- A completed web app they built agentically
- Exposure to multi-model swarming (DarkGravity)
- The paradigm shift burned into their brain

---

## 4. Prerequisites (Before Day 1)

- [ ] Google One Ultra plan activated for all students
- [ ] GitHub accounts for all students
- [ ] Cloud console access (GCP preferred, AWS/Azure acceptable)
- [ ] This repository URL shared with all students

> Ali has confirmed he can get everyone registered on Google One Ultra prior to arrival (RES-002).

---

## 5. Instructor Materials Checklist

- [ ] RES-001 PowerPoint deck built
- [ ] BLU-002 demo app spec reviewed
- [ ] RUN-001 + RUN-002 tested end-to-end on a fresh VM
- [ ] RUN-003 lab exercise printed for students
- [ ] DarkGravity installed and tested on instructor VM
- [ ] BLU-003 sales strategy document drafted for Day 5 discussion
- [ ] RUN-004 instructor guide printed and reviewed
- [ ] Checkpoint commits (CP-0 through CP-5) pre-built and tagged on instructor VM

---

## 6. Compliance Checklist

- [ ] All sessions reference CODEX governance (GOV-001 through GOV-006)
- [ ] Branch strategy follows GOV-005 §5.1
- [ ] Testing follows GOV-002 pyramid
- [ ] All materials live in CODEX structure
- [ ] MANIFEST.yaml up to date

---

> **"Learn it. Build your cockpit. Watch it. Do it. Level up. Five days to change how you build software forever."**
