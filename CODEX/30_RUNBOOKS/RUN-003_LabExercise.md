---
id: RUN-003
title: "Lab Exercise — Your First Agentic Sprint"
type: how-to
status: APPROVED
owner: architect
agents: [all]
tags: [training, lab, exercise, agentic-development]
related: [BLU-001, BLU-002, GOV-005, RUN-002]
created: 2026-03-06
updated: 2026-03-09
version: 2.0.0
---

> **BLUF:** Hands-on lab exercise for training Days 3-4. Students fork the `agentic_architect` template, select a full-stack web app project, and run the complete Agentic Loop: Conversation → Spec → Branch → Sprint → Test → Merge → Ship. This is where the paradigm shift becomes muscle memory.

# Lab Exercise: Your First Agentic Sprint

> **"You are not writing code today. You are directing agents who write code."**

---

## Prerequisites

- [ ] Completed RUN-001 (VM is running, Tailscale + NoMachine connected)
- [ ] Completed RUN-002 (Antigravity + Python + Node.js + Git installed)
- [ ] Watched Day 2 ("Cooking with Fire" — live ServiceDesk Pro build)

---

## Steps

### 1. Fork the Template

On GitHub, fork `BigRigVibeCoder/agentic_architect` to your own account.

```bash
cd ~/projects
git clone git@github.com:YOUR_USERNAME/agentic_architect.git my-app
cd my-app
```

Verify the CODEX structure is intact:

```bash
ls CODEX/
# Should see: 00_INDEX  10_GOVERNANCE  20_BLUEPRINTS  30_RUNBOOKS  etc.
```

---

### 2. Choose Your Project

Pick **one** from the menu below. Each is designed to decompose into 2 branches (backend + frontend) and be completable in ~4 hours of agent time.

#### Option A: Client Dashboard (mini ServiceDesk variant)

A web app for managing clients and basic service interactions.

| Feature | Description |
|:--------|:------------|
| Client list | Table view: name, email, company, last contact date |
| Add/edit/delete | Form dialogs for managing clients |
| Contact log | Notes and interaction history per client |
| Dashboard | Summary cards: total clients, recent contacts, follow-ups due |
| SQLite persistence | Data survives restart |

**Branch decomposition:**
- `feat/EVO-001-backend-api` — FastAPI routes, SQLAlchemy models, SQLite database
- `feat/EVO-002-frontend-ui` — React pages, components, dark theme

#### Option B: Team Task Board

A web-based kanban board for tracking team tasks.

| Feature | Description |
|:--------|:------------|
| Kanban columns | To Do → In Progress → Done |
| Task cards | Title, description, assignee, priority |
| Drag and drop | Move tasks between columns |
| Create/edit/delete | Task CRUD via dialogs |
| Persistence | SQLite backend |

**Branch decomposition:**
- `feat/EVO-001-backend-api` — Task CRUD API, status transitions, SQLAlchemy models
- `feat/EVO-002-frontend-ui` — Kanban board UI, drag-and-drop, React components

#### Option C: Inventory Tracker

A web app for tracking products, quantities, and stock alerts.

| Feature | Description |
|:--------|:------------|
| Product catalog | Name, SKU, category, quantity, reorder threshold |
| Stock dashboard | At-a-glance: total products, low stock alerts, categories |
| Add/edit/delete | Product management forms |
| Low stock alerts | Visual indicators when quantity falls below threshold |
| CSV import | Bulk-add products from CSV file |

**Branch decomposition:**
- `feat/EVO-001-backend-api` — Product CRUD API, alert logic, CSV parser
- `feat/EVO-002-frontend-ui` — Dashboard, product table, alert badges, upload form

#### Option D: Your Own Idea

Must meet these requirements:
- [ ] Full-stack web app (backend API + frontend UI)
- [ ] Naturally decomposes into 2 branches (backend + frontend)
- [ ] Completable in ~4 hours of agent work
- [ ] Clear enough to write a spec from

**Get instructor approval before proceeding with Option D.**

---

### 3. Run the Agentic Loop

Follow GOV-005 exactly. This is the protocol your agents live by.

#### Phase 1: Conversation (15-20 min)

Open Antigravity and start a conversation with your agent:

> "I want to build a [your project]. Here are the requirements: [describe features]. Ask me clarifying questions before writing a spec."

**Rules:**
- Let the agent challenge your requirements — "What does 'real-time' mean? Every second? Every 100ms?"
- Answer every question clearly
- The agent should NOT start coding yet

#### Phase 2: Specification (15-20 min)

Tell the agent:

> "Write a formal project specification as `CODEX/20_BLUEPRINTS/BLU-001_ProjectSpecification.md` using the template in `CODEX/_templates/template_reference.md`. Include a feature decomposition into 2 branches."

**Review the spec.** Do you agree with the decomposition? Does it capture what you want?

#### Phase 3: Sprint — Branch 1 (25-30 min)

```bash
# Create the branch
git checkout -b feat/EVO-001-backend-api
```

Tell the agent:

> "Implement the backend API per the spec in BLU-001. Use FastAPI with SQLAlchemy and SQLite. Follow GOV-003 coding standards. Write unit tests for every endpoint. Do NOT build any frontend code."

**Checkpoint:** After the agent finishes, review the code. Are there docstrings? Type hints? Do tests pass?

```bash
# Run tests for branch 1
pytest tests/ -v
ruff check .
```

```bash
# Commit
git add .
git commit -m "feat(backend): implement EVO-001 backend API with tests

Why: Foundation API and data layer for the app
What: FastAPI routes, SQLAlchemy models, unit tests
Agent: Antigravity/Gemini
Refs: BLU-001, EVO-001"
```

#### Phase 4: Sprint — Branch 2 (25-30 min)

```bash
git checkout main
git checkout -b feat/EVO-002-frontend-ui
```

Tell the agent:

> "Implement the frontend UI per the spec in BLU-001. Use React with Vite. Follow GOV-003 coding standards. Use mock data for now — the backend API will be integrated after merge. Apply a modern dark theme."

**Checkpoint:** Can you run the GUI with mock data?

```bash
npm run dev  # Should show the UI with mock data in browser
```

```bash
git add .
git commit -m "feat(frontend): implement EVO-002 frontend UI with mock data

Why: Visual interface for the app
What: React pages, components, dark theme, mock data
Agent: Antigravity/Gemini
Refs: BLU-001, EVO-002"
```

#### Phase 5: Test (10 min)

On each branch, verify:

```bash
# Static analysis
ruff check .

# Unit tests
pytest tests/ -v --tb=short

# Type checking (if configured)
mypy your_app/ --ignore-missing-imports
```

#### Phase 6: Merge (10 min)

```bash
# Merge branch 1 to main
git checkout main
git merge feat/EVO-001-backend-api --squash
git commit -m "feat: merge EVO-001 backend API to main"

# Merge branch 2 to main
git merge feat/EVO-002-frontend-ui --squash
git commit -m "feat: merge EVO-002 frontend UI to main"
```

Now tell the agent:

> "Wire the frontend to the real backend API. Replace mock data with actual fetch calls to the API endpoints. Configure the Vite proxy. Test the integration."

```bash
git add .
git commit -m "feat: integrate frontend with backend API

Why: Connect React frontend to FastAPI backend after parallel branch merge
What: Replaced mock data with API fetch calls, configured proxy
Agent: Antigravity/Gemini
Refs: BLU-001"
```

#### Phase 7: Ship (5 min)

```bash
# Run the finished app
npm run dev          # Frontend
python3 -m backend.main  # Backend (separate terminal)
```

🎉 **You just built a full-stack web application without writing a single line of code.**

---

### 4. Push to GitHub

```bash
git push origin main

# Clean up branches
git branch -d feat/EVO-001-backend-api
git branch -d feat/EVO-002-frontend-ui
```

---

## Evaluation Rubric

| Criteria | Points | How to Earn |
|:---------|:-------|:------------|
| **Spec written before code** | 20 | BLU-001 exists and was reviewed before sprinting |
| **Proper branch strategy** | 20 | Two feature branches, proper naming, merged to main |
| **Agent did the coding** | 20 | Student directed; agent wrote |
| **Tests pass** | 20 | `ruff check` clean, `pytest` passes |
| **App runs** | 20 | Final application launches and works |
| **Total** | **100** | |

---

## Troubleshooting

| Symptom | Cause | Fix |
|:--------|:------|:----|
| Agent writes sloppy code | Missing governance context | Point agent to `CODEX/10_GOVERNANCE/GOV-003` |
| Merge conflicts | Overlapping file changes | Branches should be isolated; ask agent to resolve |
| CORS errors | Backend not configured | Ensure FastAPI has CORS middleware; use Vite proxy |
| Agent ignores the spec | Spec not referenced in prompt | Always say "per the spec in BLU-001" |
| Tests fail after merge | Integration issues | Ask agent to fix wiring; this is normal |
| npm/Node issues | Node.js not installed | `sudo apt install -y nodejs npm` |

---

## Checklist

- [ ] Template forked and cloned
- [ ] Project selected from menu
- [ ] Conversation phase completed (agent asked clarifying questions)
- [ ] Spec written and reviewed (BLU-001 in CODEX)
- [ ] Branch 1 created, coded by agent, tests pass
- [ ] Branch 2 created, coded by agent, tests pass
- [ ] Both branches merged to main
- [ ] Integration commit wires GUI to data layer
- [ ] Final app runs correctly
- [ ] Pushed to GitHub

---

> **"You didn't write code today. You architected a system and directed agents to build it. That's the paradigm shift."**
