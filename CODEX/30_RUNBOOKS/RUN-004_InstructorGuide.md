---
id: RUN-004
title: "Instructor Guide — Agentic Architect Training"
type: how-to
status: DRAFT
owner: architect
agents: [none]
tags: [training, instructor, facilitation, runbook]
related: [BLU-001, BLU-002, BLU-003, RES-001, RUN-001, RUN-002, RUN-003, GOV-005]
created: 2026-03-10
updated: 2026-03-10
version: 1.0.0
---

> **BLUF:** Instructor-only field guide for delivering the 5-day Agentic Architect training. Contains pre-flight checklists, Day 1 slide delivery notes, the comprehensive Day 2 "Cooking with Fire" battle plan (Sous Chef facilitation, checkpoint commits, predict-the-output hooks, timeline protection), and Day 3-5 coaching guidance. **Do not distribute to students.**

# Instructor Guide — Agentic Architect Training

> **"Preparation is invisible. Execution looks effortless."**

---

## 1. Pre-Flight Checklist (Before Day 1)

Complete all items **at least 48 hours** before Day 1.

### 1.1 Infrastructure

- [ ] Instructor VM created and running on GCP (c3d-standard-16 or equivalent)
- [ ] Ubuntu 24.04 LTS, Python 3.12+, Node.js 20+, npm installed
- [ ] Tailscale installed and joined to tailnet
- [ ] NoMachine installed and tested
- [ ] Google Antigravity installed and configured with Google One Ultra
- [ ] DarkGravity installed and responding (`darkgravity status`)
- [ ] Git configured with SSH keys + GitHub access verified

### 1.2 Demo App Preparation

- [ ] Fork `agentic_architect` template to a clean `servicedesk-pro` repo
- [ ] Build checkpoint commits (see §3.3) — all 6 checkpoints tagged
- [ ] Dry run: complete the full Day 2 demo end-to-end at least once
- [ ] Verify: both frontend and backend start and communicate at CP-5
- [ ] Time the dry run — target under 3 hours for the build portion
- [ ] Reset to CP-0 (empty template) before Day 2

### 1.3 Materials

- [ ] RES-001 slide deck built and loaded (Day1_Paradigm_Shift.pptx)
- [ ] BLU-002 demo app spec reviewed and memorized
- [ ] This guide (RUN-004) printed — double-sided, in a binder
- [ ] RUN-003 lab exercise packets printed for each student
- [ ] Projector / screen tested with your laptop
- [ ] Whiteboard markers (for diagrams)
- [ ] Sticky notes (for student predictions, optional)

### 1.4 Student Readiness

- [ ] Confirm with Ali: all students have Google One Ultra activated
- [ ] Confirm: students have laptops with Antigravity installed (or will do Day 1 afternoon)
- [ ] Confirm: GCP/cloud console access for all students (needed Day 3)
- [ ] Confirm: GitHub accounts for all students

---

## 2. Day 1 — "You Are No Longer a Developer" Delivery Notes

**Duration:** ~4 hours | **Deck:** RES-001 | **Mode:** Presentation + Discussion

### 2.1 Opening (Slides 1-2) — Set the Tone

- Walk in confidently. Don't rush the title slide.
- **Say the title out loud**, then pause for 3 full seconds. Let the discomfort build.
- "By the end of today, you'll understand why I said that. By Friday, you'll agree."
- Ground rules: phones silent, questions anytime, this is interactive not a lecture.

### 2.2 Identity Shift (Slides 3-7) — The Core Argument

- **Slide 3 vs 4:** These are the money slides. Pause on each. Ask questions directly.
- Slide 5 (The Numbers): *"I know what you're thinking — '1-2 hours? Lies.' I'll prove it live tomorrow."*
- Slide 7 ("But I Like Coding"): **Expect pushback here.** Lean in. Don't get defensive.
  - If someone pushes hard: *"You're right — coding is great. But is it the best use of your $150/hour time?"*

### 2.3 AI Evolution (Slides 9-15) — Technology Landscape

- Walk the timeline slowly. Connect each year to something they experienced.
- **Slides 11-13** (Model portraits): These set up tomorrow's Micro-Lab. Plant the seed: *"Remember these differences. Tomorrow, you'll see them compete live."*
- Slide 15 (Swarms): Brief — just introduce the concept. DarkGravity goes deeper on Day 5.

### 2.4 Agentic Loop & Governance (Slides 16-24) — The Workflow

- **Slide 16 is the most important diagram in the training.** Say that explicitly.
- Slides 17-22: Walk through each phase. Use real examples from BLU-002.
- **Slide 23 (Governance):** Spend time here. This is the "most important slide" moment.
  - *"Without governance, an agent writes 500-line functions with no tests. With governance, the SAME agent writes clean, tested, documented code. Same model. Different instructions."*
- **Slide 24:** End with the promise and homework. Make the homework feel important.

### 2.5 Transition to Day 2

- Preview tomorrow: *"Tomorrow I build a full-stack web app live. No pre-written code. You help me write the prompts."*
- Homework: activate Google One Ultra, install Antigravity, review the governance docs.
- End with the power quote: *"You are not being replaced. You are being promoted."*

---

## 3. Day 2 — "Cooking with Fire" Battle Plan

**Duration:** ~4 hours | **Mode:** Live demo with Sous Chef collaboration | **Spec:** BLU-002

> ⚠️ This is the highest-risk, highest-reward day. Your preparation here determines training success.

### 3.1 Sous Chef Model — How It Works

**You are the chef. The students are sous chefs.** They prepare the ingredients (prompts), you cook (execute).

**The Rules:**
1. Before each major agent interaction, **ask the room** to help write the prompt
2. Let students debate prompt wording for ~2 minutes, then **you finalize and type**
3. If the prompt is bad, **run it anyway** — the bad output is the lesson
4. After the agent responds, **critique the prompt together**: what worked, what didn't
5. You always maintain control of the keyboard and terminal

**Why This Works:**
- Students learn prompt engineering by failing forward in a safe environment
- The lesson isn't "watch me type" — it's "watch what happens when you're vague"
- Your timeline stays intact because you control pace

**Key Phrases:**
- *"OK, you're the architects now. How would you prompt this?"*
- *"Notice what happened? The agent skipped error handling. Why? Look at our prompt — we never mentioned GOV-004."*
- *"That prompt was great — specific technology, specific scope, referenced the governance doc. That's how you talk to agents."*

### 3.2 Predict-the-Output Hooks

Before each major agent run, do a **30-second prediction round.** This keeps the room engaged during the 2-3 minute agent generation windows.

| Phase | Prediction Question |
|:------|:-------------------|
| Research Swarm | "What will the three models disagree about? Architecture? Database? Auth?" |
| Spec Generation | "How many features will the agent propose? More or fewer than our BLU-002?" |
| Backend Sprint | "How many API endpoints? Will it include auth endpoints we didn't ask for?" |
| Frontend Sprint | "How many React components? Will it use CSS modules or inline styles?" |
| Testing | "Which test will fail first? Unit or integration? What's the most likely bug?" |
| Merge | "Should we approve this merge? What would you want to see before clicking Approve?" |

**After the prediction:** Compare results. Celebrate correct predictions. Learn from wrong ones.

### 3.3 Checkpoint Commit Plan

Build these **before Day 2** during your dry run. Each checkpoint is a tagged git commit that represents a complete, working state.

| Checkpoint | Git Tag | Content | How to Skip Here |
|:-----------|:--------|:--------|:-----------------|
| **CP-0** | `cp-0-template` | Empty agentic_architect template with CODEX | `git checkout cp-0-template` |
| **CP-1** | `cp-1-research` | Research swarm output saved in `CODEX/70_RESEARCH/` | `git checkout cp-1-research` |
| **CP-2** | `cp-2-spec` | Project spec + feature specs (EVO-001, EVO-002) written | `git checkout cp-2-spec` |
| **CP-3** | `cp-3-backend` | FastAPI backend complete, tests passing | `git checkout cp-3-backend` |
| **CP-4** | `cp-4-frontend` | React frontend complete with mock data | `git checkout cp-4-frontend` |
| **CP-5** | `cp-5-integrated` | Both wired together, all tests pass, app runs | `git checkout cp-5-integrated` |

**How to build checkpoints:**
1. Do a full dry run of the Day 2 demo on your instructor VM
2. After each phase completes successfully, commit and tag: `git tag cp-X-name`
3. Push all tags: `git push --tags`
4. Before Day 2, reset: `git checkout cp-0-template`

**When to use checkpoints:**
- If a phase takes more than **1.5x** the expected duration, say: *"In the interest of time, let me show you what the agent produced when I ran this yesterday."*
- `git checkout cp-X-name` and continue from there
- **Frame it positively:** *"A real architect knows when to skip ahead. Time management IS the job."*

### 3.4 Micro-Lab — Multi-Model Compare (15 min)

This replaces the passive "instructor shows three outputs" with active student participation.

**Setup (1 min):**
- Split room into 3 groups: **Team Claude**, **Team GPT**, **Team Gemini**
- Each team "owns" their model for this exercise

**Execution (8 min):**
- You run the **same prompt** on all three models (pre-run if needed for time)
- Each team gets their model's output (display on screen, one at a time)
- Teams have 3 minutes to review and prepare a 1-minute verdict

**Presentations (6 min):**
- Each team presents: *"Our model (Claude/GPT/Gemini) did well at X, struggled with Y. We'd use it for Z."*
- You synthesize: *"This is why multi-model strategy matters. Match the model to the task."*

**Example Prompt to Use:**
```
Design a REST API for a client service desk application.
Include: client management, service tickets with status workflow,
and invoice generation from completed tickets.
Use FastAPI with SQLAlchemy and SQLite.
Follow coding standard GOV-003: 60-line max functions, full error handling.
```

### 3.5 Timeline Protection — Escalation Tiers

| Behind By | Action | What to Say |
|:----------|:-------|:------------|
| **15 min** | Compress Multi-Model Compare to quick side-by-side screenshot (save 10 min) | *"Let me show you the comparison — we'll discuss differences as we build."* |
| **30 min** | Skip to next checkpoint + reduce Parallel Sprint from 45→30 min | *"Let me show you the backend the agent built yesterday, so we can focus on the frontend live."* |
| **45 min** | Skip DarkGravity Research (show pre-baked output) + skip Course Correction | *"Here's what the research swarm produced — now let's build."* |
| **60+ min** | Switch to guided tour of pre-built app (CP-5) | *"The agent had some trouble today. Let me show you the completed build and walk through how each phase produced this. The workflow is the lesson, not this specific run."* |

**Critical Rule:** Never apologize for skipping ahead. Frame it as an architect decision: *"Architects manage time. I'm modeling that right now."*

### 3.6 Recovery Scripts — When Things Go Wrong

**Agent produces an error:**
> *"Perfect. This is exactly what happens in real work. Watch how I recover."*
> Point the agent to the relevant GOV doc: *"Review GOV-003 and fix the error handling in routes/clients.py per §4."*
> If it fails again: skip to checkpoint.

**Agent writes bad code:**
> *"Look at this — it wrote a 200-line function with no comments. Why? Because we didn't reference GOV-003 in our prompt. Let's fix the prompt."*
> This is the single best teaching moment in the entire training. Don't rush past it.

**Student suggests a prompt that takes the agent off-track:**
> *"Great thinking — but notice what happened. The agent went wide instead of deep. In production, you'd scope it tighter. Let's try again with a more bounded prompt."*
> If time is tight, say: *"Let me save that idea — that's Day 4 territory."* and continue.

**Internet goes down:**
> You have checkpoint commits locally. Switch to a guided walkthrough of the pre-built app.
> *"Welcome to disaster recovery. This is also an architect skill."*

**DarkGravity swarm fails:**
> Skip it. Show pre-baked research output from CP-1.
> *"The swarm had a bad day. But the research output is here — let's move on to the spec."*

---

## 4. Day 3 — "Build Your War Room" Delivery Notes

**Duration:** ~4 hours | **Mode:** Hands-on lab | **Materials:** RUN-001, RUN-002, RUN-003

### 4.1 Morning Rhythm

- Start with a 10-min energy boost: *"Yesterday I built. Today you build."*
- Set expectations: *"By lunch, every one of you will have a running VM with the agentic stack and a project started."*
- Identify your fast students early — they become your TAs for the rest of the week.

### 4.2 VM Setup Block (90 min)

- Walk through RUN-001 as a group for the first 15 minutes
- Then release students to work independently — float and help
- **Common blockers:** GCP billing not enabled, SSH key generation, Tailscale auth, NoMachine display config
- If 3+ students hit the same issue, pull them aside for a 10-min group fix
- Have a "parking lot" whiteboard for non-blocking issues

### 4.3 Project Selection (15 min)

- Present RUN-003 options. Students pick or propose their own.
- **Strongly recommend:** students pick from the menu for their first agentic build. Custom ideas are Day 4 material.
- Pair students who pick the same project — they can compare approaches without sharing code.

### 4.4 First Agentic Loop (45 min)

- Students start: Fork template → Conversation with agent → Agent writes spec
- **Float aggressively.** This is where students discover the gap between watching and doing.
- Most common student error: jumping to code instead of writing a spec first. Redirect them.
- *"Stop. Where's your spec? The agent can't build what hasn't been specified."*

### 4.5 End of Day Status Check

- Group sync: who's running, who needs help, who's already building
- Students should have: working VM ✓, stack installed ✓, project selected ✓, spec started ✓
- Anyone behind on VM setup should use afternoon independent time to finish

---

## 5. Day 4 — "Your First Agentic Sprint" Delivery Notes

**Duration:** ~4 hours | **Mode:** Coached building | **Materials:** RUN-003

### 5.1 Morning Check-In (15 min)

- Quick status round: *"Give me one word — how's your project?"*
- Identify blockers. Group common issues.
- If anyone is still setting up VMs, pair them with a fast student.

### 5.2 Sprint Time (90 min)

- Students direct agents through feature branches
- **Your job:** float, coach, don't do their work for them
- Coaching style: ask questions, don't give answers
  - *"What would happen if you referenced GOV-003 in that prompt?"*
  - *"Why did the agent skip the unit tests? What's missing from your prompt?"*
  - *"Show me your merge summary. Would you approve this?"*

### 5.3 Breakout: Advanced Topics (30 min, as needed)

If the group is ready, do a mini-session on one of:
- Multi-model comparison on their own code
- Debugging agent output (reading error messages THROUGH agents)
- Branch strategy for larger features
- Mock data → real data integration patterns

### 5.4 Polish for Show & Tell (30 min)

- *"Tomorrow you present in 3 minutes. What does your demo look like?"*
- Help students identify their best moment — the feature that works, the test that passes
- Set expectations: it's OK if the app isn't finished. The process is the demo.

---

## 6. Day 5 — "Level Up" Delivery Notes

**Duration:** ~4 hours | **Mode:** Presentations + Discussion | **Materials:** BLU-003

### 6.1 Show & Tell (40 min)

- Each student: 3-4 minutes max. Timer visible.
- Structure: What you built → How you prompted the agent → What surprised you → What you'd do differently
- After each: quick applause + one question from the room
- **You go last** — show something you built during the week using their feedback

### 6.2 Retrospective (20 min)

Three questions on the whiteboard:
1. "What worked better than expected?"
2. "What was harder than expected?"
3. "What will you do differently on Monday?"

### 6.3 DarkGravity Deep Dive (30 min)

- Now they're ready for this. They've used single agents — show them multi-agent swarming.
- Run DarkGravity on a real problem (ideally something from a student's project).
- Show the adversarial review: Draftsman → Cynic → Synthesizer → Auditor.

### 6.4 Sales Discussion (30 min)

- Reference BLU-003. Frame it as: *"How does Sightsource sell this capability?"*
- Let Ali drive this conversation — it's his company, his clients.
- Key message: *"Every app you build agentically is a case study you can sell."*

### 6.5 Graduation (20 min)

- Review deliverables: template, VM, app, paradigm shift
- Share ongoing resources: this repo, governance docs, DarkGravity access
- Closing: *"You walked in as senior developers. You're leaving as Agentic Architects."*
- End with the power quote: **"You are not being replaced. You are being promoted. Welcome to the era of the Architect."**

---

## 7. Quick Reference — Common Issues

| Issue | Fix |
|:------|:----|
| Agent writes code without being asked | *"Stop. Write the spec first."* Reference GOV-005 §2 |
| Agent ignores governance docs | Prompt must include: *"Follow coding standard GOV-003"* — agents don't auto-discover docs |
| Student can't connect to VM | Check: Tailscale status, NoMachine service running, firewall rules |
| Agent produces 500-line function | Reference GOV-003 explicitly: *"Functions must be ≤60 lines per GOV-003 §3"* |
| Student skips spec and starts coding | This is the #1 anti-pattern. Redirect: *"Where's your spec? Go back to Phase 2."* |
| Frontend/backend CORS error | Add `origins=["*"]` to FastAPI CORS middleware for dev; Vite proxy as backup |
| DarkGravity swarm times out | Restart with `darkgravity status` → `darkgravity restart`. If persistent, skip swarm. |
| Student's VM runs out of disk | GCP default is 10GB. Resize to 50GB: `gcloud compute disks resize` |
| Agent hallucinates a library | *"See this? It invented a function that doesn't exist. This is why we test. Run the tests."* |

---

> **"The best instructors make it look effortless. The secret is ruthless preparation."**
