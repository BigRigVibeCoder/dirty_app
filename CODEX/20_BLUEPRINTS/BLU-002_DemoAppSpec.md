---
id: BLU-002
title: "ServiceDesk Pro — Full-Stack Web App Demo Specification"
type: reference
status: APPROVED
owner: architect
agents: [coder, tester]
tags: [demo, specification, web-app, training, full-stack]
related: [BLU-001, BLU-003, GOV-003, GOV-005]
created: 2026-03-06
updated: 2026-03-09
version: 2.0.0
---

> **BLUF:** Full-stack web app built live during training Day 2 ("Cooking Show"). A client portal / service dashboard where businesses manage clients, service tickets, and invoices. Decomposes into two feature branches (backend API + frontend UI) for parallel agentic development. Deployed on GCP. This app doubles as the proof-of-concept for the sales strategy (BLU-003).

# ServiceDesk Pro — Demo App Specification

> **"Simple enough to build in a cooking show. Complex enough to sell to a client."**

---

## 1. Overview

| Field | Value |
|:------|:------|
| **Purpose** | Live demo app for Agentic Architect training (Day 2 cooking show) |
| **Type** | Full-stack web application |
| **Frontend** | React (Vite) with modern CSS |
| **Backend** | FastAPI (Python) |
| **Database** | SQLite (local) — upgrade path to PostgreSQL |
| **Auth** | Simple session-based (demo-grade) |
| **Deployment** | Local dev server during demo; GCP Cloud Run deploy as stretch goal |
| **Build Time** | ~3-4 hours total agent time (live, no pre-testing) |

---

## 2. Features

### 2.1 Core Features (MVP — must have for demo)

| Feature | Description |
|:--------|:------------|
| **Dashboard** | KPI cards: total clients, open tickets, completed this week, revenue this month |
| **Client Management** | CRUD: name, email, phone, company, notes |
| **Service Tickets** | Create and track service requests with status flow: Open → In Progress → Complete |
| **Ticket Detail** | Assign to client, priority (P0-P3), description, timestamps |
| **Simple Invoice View** | Generate invoice from completed tickets (display only) |
| **Responsive Layout** | Clean, modern dark-themed UI that works on desktop |

### 2.2 Polish Features (nice to have — include if time allows)

| Feature | Description |
|:--------|:------------|
| **Search/Filter** | Filter clients and tickets by keyword, status, priority |
| **Ticket Comments** | Add notes/updates to a ticket |
| **CSV Export** | Export client list or ticket list to CSV |
| **Status Badges** | Color-coded priority and status indicators |
| **Activity Feed** | Recent actions displayed on dashboard |

---

## 3. Architecture

```
┌─────────────────────────────────────────────────────┐
│                  ServiceDesk Pro                     │
│                                                     │
│  ┌───────────────────────────────────────────────┐  │
│  │          Frontend (React + Vite)               │  │
│  │  ┌────────────┬─────────────┬──────────────┐  │  │
│  │  │ Dashboard  │  Clients    │  Tickets     │  │  │
│  │  │  (KPIs)    │  (CRUD)     │  (Workflow)  │  │  │
│  │  └────────────┴─────────────┴──────────────┘  │  │
│  │         Router + API Client (fetch)            │  │
│  └─────────────────────┬─────────────────────────┘  │
│                        │ REST API                    │
│  ┌─────────────────────┴─────────────────────────┐  │
│  │          Backend (FastAPI + Python)            │  │
│  │  ┌──────────┬──────────────┬───────────────┐  │  │
│  │  │ Routes   │  Models      │  Database     │  │  │
│  │  │ /clients │  Client      │  SQLite       │  │  │
│  │  │ /tickets │  Ticket      │  (SQLAlchemy) │  │  │
│  │  │ /invoices│  Invoice     │               │  │  │
│  │  └──────────┴──────────────┴───────────────┘  │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

---

## 4. Branch Decomposition

### 4.1 Branch: `feat/EVO-001-backend-api`

**Agent builds the REST API — zero frontend code.**

| File | Purpose |
|:-----|:--------|
| `backend/models.py` | SQLAlchemy models: Client, Ticket, Invoice |
| `backend/database.py` | SQLite connection, session management |
| `backend/routes/clients.py` | CRUD endpoints: GET/POST/PUT/DELETE /api/clients |
| `backend/routes/tickets.py` | CRUD endpoints + status transitions: /api/tickets |
| `backend/routes/invoices.py` | Generate invoice from completed tickets: /api/invoices |
| `backend/routes/dashboard.py` | Aggregated KPI data: /api/dashboard |
| `backend/main.py` | FastAPI app, CORS config, router mounting |
| `backend/schemas.py` | Pydantic request/response schemas |
| `tests/test_clients.py` | Unit tests for client CRUD |
| `tests/test_tickets.py` | Unit tests for ticket workflow |
| `requirements.txt` | Python dependencies |

**Key implementation details:**
- Client model: id, name, email, phone, company, notes, created_at
- Ticket model: id, client_id (FK), title, description, priority (P0-P3 enum), status (OPEN/IN_PROGRESS/COMPLETE), created_at, updated_at
- Invoice model: id, ticket_id (FK), amount, generated_at
- All endpoints return JSON with proper HTTP status codes
- CORS enabled for local frontend dev server
- SQLAlchemy with SQLite; connection string configurable for PostgreSQL upgrade

### 4.2 Branch: `feat/EVO-002-frontend-ui`

**Agent builds the React UI — uses mock data initially (no backend dependency).**

| File | Purpose |
|:-----|:--------|
| `frontend/src/App.jsx` | Main app with router |
| `frontend/src/pages/Dashboard.jsx` | KPI cards + recent activity |
| `frontend/src/pages/Clients.jsx` | Client list + CRUD dialogs |
| `frontend/src/pages/Tickets.jsx` | Ticket list with status workflow |
| `frontend/src/pages/TicketDetail.jsx` | Single ticket view with comments |
| `frontend/src/components/Sidebar.jsx` | Navigation sidebar |
| `frontend/src/components/KPICard.jsx` | Reusable metric card |
| `frontend/src/components/DataTable.jsx` | Reusable table component |
| `frontend/src/components/StatusBadge.jsx` | Color-coded status/priority badge |
| `frontend/src/components/Modal.jsx` | Reusable modal dialog |
| `frontend/src/api/client.js` | API client (fetch wrapper) — uses mock data initially |
| `frontend/src/styles/index.css` | Global styles, dark theme, design system |
| `frontend/index.html` | HTML entry point |
| `frontend/vite.config.js` | Vite configuration |
| `frontend/package.json` | npm dependencies |

**Key implementation details:**
- React with Vite (no Next.js — keep it simple for demo)
- React Router for page navigation
- Dark theme with modern CSS (gradients, glass effects, accent colors)
- Mock data in api/client.js for standalone testing before merge
- Responsive layout with CSS Grid/Flexbox
- Status colors: Open=blue, In Progress=amber, Complete=green
- Priority colors: P0=red, P1=orange, P2=yellow, P3=gray

### 4.3 Merge to `main`

After both branches merge, one integration commit connects frontend to backend:

| Change | Description |
|:-------|:------------|
| `frontend/src/api/client.js` | Replace mock data with real fetch calls to FastAPI |
| `frontend/vite.config.js` | Add proxy config for `/api` → FastAPI backend |
| `backend/main.py` | Add static file serving for production build (optional) |

---

## 5. File Structure (Final — after merge)

```
servicedesk-pro/
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI entry point
│   ├── database.py           # SQLite/SQLAlchemy setup
│   ├── models.py             # ORM models
│   ├── schemas.py            # Pydantic schemas
│   └── routes/
│       ├── __init__.py
│       ├── clients.py
│       ├── tickets.py
│       ├── invoices.py
│       └── dashboard.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── api/
│       │   └── client.js
│       ├── components/
│       │   ├── Sidebar.jsx
│       │   ├── KPICard.jsx
│       │   ├── DataTable.jsx
│       │   ├── StatusBadge.jsx
│       │   └── Modal.jsx
│       ├── pages/
│       │   ├── Dashboard.jsx
│       │   ├── Clients.jsx
│       │   ├── Tickets.jsx
│       │   └── TicketDetail.jsx
│       └── styles/
│           └── index.css
├── tests/
│   ├── test_clients.py
│   └── test_tickets.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## 6. Acceptance Criteria

- [ ] Dashboard shows 4 KPI cards with live data
- [ ] User can add, edit, and delete a client
- [ ] User can create a service ticket linked to a client
- [ ] User can move a ticket through Open → In Progress → Complete
- [ ] Completed tickets can generate an invoice
- [ ] Dark theme is applied and looks professional
- [ ] Backend tests pass (pytest)
- [ ] Frontend builds without errors (npm run build)
- [ ] Both servers run locally and communicate via API

---

## 7. Test Plan

| Test Type | What to Test | Expected Result |
|:----------|:------------|:----------------|
| Unit | Client CRUD endpoints | 200/201/404 responses, correct JSON |
| Unit | Ticket status transitions | Only valid transitions allowed |
| Unit | Invoice generation from completed ticket | Invoice created with correct amount |
| Integration | Frontend → Backend: create client | Client appears in list after API call |
| Integration | Ticket workflow end-to-end | Create → assign → progress → complete → invoice |
| Smoke | Both servers start | Frontend loads, API responds to /api/dashboard |

---

## 8. Demo Script (Day 2 Cooking Show Timeline)

| Time | Action | What Audience Sees |
|:-----|:-------|:-------------------|
| 0:00 | Intro: "We're building a full-stack web app from nothing" | Empty project directory |
| 0:05 | Fork template, review CODEX governance | Students see the rules agents follow |
| 0:10 | DarkGravity research swarm: "Design a client portal" | Multi-model debate on architecture |
| 0:25 | Agent writes project spec (this document, live) | Spec appearing in real time |
| 0:35 | Create two branches, start Agent #1 on backend | FastAPI code streaming in terminal 1 |
| 0:40 | Start Agent #2 on frontend | React components building in terminal 2 |
| 1:00 | Agent #1 checkpoint: show API tests passing | Green test output, curl demos |
| 1:15 | Agent #2 checkpoint: run frontend with mock data | Beautiful dark dashboard in browser |
| 1:30 | Course correction: "That KPI card needs a sparkline" | Agent adjusts mid-sprint |
| 1:45 | Both agents run test suites | Static analysis + unit tests |
| 2:00 | Merge workflow: squash merge both branches | Clean git log |
| 2:10 | Integration commit: wire frontend to real API | One small commit |
| 2:15 | Run both servers, open browser | **Full working ServiceDesk Pro** |
| 2:30 | Add a client, create a ticket, complete it, generate invoice | Live walkthrough |
| 2:45 | Debrief: "We just built this without writing code. Tomorrow you do it." | 🎤 drop |

> **Buffer:** The timeline above is ~3 hours. Remaining time is Q&A and troubleshooting. If the build runs long, skip polish features and demonstrate the core flow.

---

## 9. Risks & Mitigations

| Risk | Mitigation |
|:-----|:-----------|
| npm/Node not on instructor VM | Pre-install Node.js + npm in VM setup |
| CORS issues between frontend/backend | Agent configures CORS in FastAPI; Vite proxy as backup |
| Agent writes non-responsive CSS | Spec explicitly requires dark theme; provide reference screenshots |
| Build takes longer than expected | Core features only; polish features are optional |
| SQLite concurrency issues | Single-user demo — not a concern |
| Agent doesn't know FastAPI well | FastAPI is well-represented in training data; fallback to Flask |

---

## 10. Sales Value

This app is not just a demo — it's a proof-of-concept for Tier 3 (Project Delivery) in the sales strategy (BLU-003):

- **"We built this in 3 hours without writing code."** → Client: "How much would this cost me?"
- **Reskinnable:** Change the logo, colors, and data model → instant client deliverable
- **Extensible:** Add auth, multi-tenant, hosting → production-grade SaaS
- **Stack-agnostic lesson:** "We built this with React + FastAPI. Your stack is Angular + .NET? The agents don't care."

---

> **"The goal isn't the app. The goal is watching agents build the app while you direct. Then tomorrow, you do it yourself."**
