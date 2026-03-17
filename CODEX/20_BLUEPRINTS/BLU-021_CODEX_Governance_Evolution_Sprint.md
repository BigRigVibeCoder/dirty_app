---
id: BLU-021
title: "CODEX Governance Evolution — Feature Sprint Plan"
type: feature
status: DRAFT
owner: architect
agents: [architect, coder, tester]
tags: [governance, sprint, codex, agent-control, blueprint]
related: [BLU-020, RES-010, GOV-005]
created: 2026-03-17
updated: 2026-03-17
version: 1.0.0
---

> **BLUF:** This sprint evolves the Agentic Architect template from passive "Docs-as-Guardrails" to active "Docs-as-Code-as-Guardrails" — the core recommendation from the multi-model research swarm (RES-010 v3). It adds 5 governance documents, 2 compliance workflows, an agent permission schema, and updates existing docs to close the 11 gaps identified in the research. Phased into 3 sprints: Foundation (policy docs), Enforcement (workflows + permission engine), and Assurance (telemetry + MCP integration).

# BLU-021: CODEX Governance Evolution Sprint Plan

## 1. Problem Statement

The Agentic Architect template has a strong document-driven governance foundation (GOV-001 through GOV-006), but the v3 research swarm identified **11 critical gaps** that prevent it from being state-of-the-art:

1. No agent Identity & Access Management (IAM / least privilege)
2. No security baseline for agentic systems
3. No data classification or handling rules
4. No formal change approval / rollback process
5. No prompt lifecycle governance
6. No runtime compliance auditing workflow
7. No incident response workflow
8. No budget / telemetry controls
9. No tool sandboxing specification
10. No capability declaration / enforcement
11. No governance context management (token budget for governance docs)

## 2. Architecture: Three-Layer Control Model

From the research, the recommended architecture is **three layers**:

```
┌─────────────────────────────────────────────┐
│  Layer 1: STATIC POLICY                     │
│  GOV docs · frontmatter · MANIFEST · tags   │
├─────────────────────────────────────────────┤
│  Layer 2: EXECUTION CONTROL                 │
│  Permission engine · HITL gates · budgets   │
│  MCP tool gateway · sandboxed execution     │
├─────────────────────────────────────────────┤
│  Layer 3: ASSURANCE                         │
│  /compliance_check · /test · /incident_resp │
│  Audit logging · telemetry · evals          │
└─────────────────────────────────────────────┘
```

## 3. Sprint Phasing

### Sprint 1: Foundation (Policy Layer) — HIGH PRIORITY

Create the missing governance documents. These are **pure markdown — no code required**, but they establish the policy foundation that enforcement layers will reference.

| Deliverable | Path | Priority | Effort |
|:------------|:-----|:---------|:-------|
| **GOV-007: Agent Permissions** | `CODEX/10_GOVERNANCE/GOV-007_AgentPermissions.md` | P0 | Medium |
| **GOV-008: Security Standard** | `CODEX/10_GOVERNANCE/GOV-008_SecurityStandard.md` | P0 | Medium |
| **GOV-009: Data Governance** | `CODEX/10_GOVERNANCE/GOV-009_DataGovernance.md` | P0 | Medium |
| **GOV-010: Change Management** | `CODEX/10_GOVERNANCE/GOV-010_ChangeManagement.md` | P1 | Medium |
| **GOV-011: Prompt Governance** | `CODEX/10_GOVERNANCE/GOV-011_PromptGovernance.md` | P1 | Medium |
| **AGENT_PERMISSIONS.yaml** | `CODEX/00_INDEX/AGENT_PERMISSIONS.yaml` | P0 | Low |
| **TAG_TAXONOMY update** | `CODEX/00_INDEX/TAG_TAXONOMY.yaml` | P1 | Low |
| **MANIFEST.yaml update** | `CODEX/00_INDEX/MANIFEST.yaml` | P1 | Low |

**GOV-007 detail** (highest priority — enables all enforcement):
- Define agent roles: Researcher, Coder, Tester, Architect, Release Agent, Human Maintainer
- Define scopes: read, write, execute, network, git, secrets, deploy, approve
- Role × Scope permission matrix (deny-by-default)
- HITL-required action list
- Policy file write protection rules
- Machine-readable `AGENT_PERMISSIONS.yaml` companion

**GOV-008 detail:**
- Secrets management (no secrets in prompts/logs)
- Dependency security (pinning, lockfiles, scanning)
- Sandbox execution policy
- Network egress restrictions (allowlist model)
- Recommended tooling: `gitleaks`, `trivy`, `semgrep`, `syft`

**GOV-009 detail:**
- Data classes: public, internal, confidential, restricted, regulated
- PII classification rules
- Per-provider data processing policies
- Log sanitization requirements
- Retention windows

**GOV-010 detail:**
- Change classes: standard, elevated, high_risk, emergency
- Approval gates per class
- No self-approval of permission elevation, deployment, or governance changes
- Rollback requirements
- Policy file changes always `high_risk`

**GOV-011 detail:**
- Prompt types: system, developer, workflow, tool wrapper, evaluation/judge
- Version control + review requirements
- Injection resistance rules
- Context minimization policy
- Prompt registry (`CODEX/20_STANDARDS/PROMPT_REGISTRY.yaml`)
- Auditor prompt integrity verification

---

### Sprint 2: Enforcement (Execution Control Layer) — MEDIUM PRIORITY

Create the compliance workflows and permission configuration that make the GOV docs enforceable.

| Deliverable | Path | Priority | Effort |
|:------------|:-----|:---------|:-------|
| **`/compliance_check` workflow** | `.agent/workflows/compliance_check.md` | P0 | High |
| **`/incident_response` workflow** | `.agent/workflows/incident_response.md` | P1 | Medium |
| **RUN-002: Incident Response Runbook** | `CODEX/30_RUNBOOKS/RUN-002_IncidentResponse.md` | P1 | Medium |
| **GOV-005 update** | Update Agentic Dev Lifecycle to reference GOV-007–011 | P1 | Low |
| **context.md update** | Update `.agent/context.md` to reference new GOV docs | P1 | Low |

**`/compliance_check` workflow detail** (2-phase design per research):

**Phase 1 — Deterministic checks (no LLM):**
- Frontmatter validation (all 11 required fields)
- MANIFEST registration verification
- Tag taxonomy compliance
- Permission boundary check (against `AGENT_PERMISSIONS.yaml`)
- Secrets scanning (gitleaks)
- File path scope verification

**Phase 2 — LLM-assisted review (bounded scope):**
- Semantic compliance check of diffs against relevant GOV docs
- Auditor agent prompt pinned + checksum-verified (GOV-011)
- Structured JSON/YAML output schema (no free-form pass/fail)
- Hallucination check on cited evidence

**`/incident_response` workflow detail:**
- Severity levels: SEV-1 (critical), SEV-2 (high), SEV-3 (medium), SEV-4 (low)
- Escalation paths per severity
- HITL triggers
- Post-incident review template
- Automatic audit trail preservation

---

### Sprint 3: Assurance (Telemetry & Advanced Controls) — LOWER PRIORITY

These items build on Sprint 1 + 2 and add runtime monitoring and advanced enforcement.

| Deliverable | Path | Priority | Effort |
|:------------|:-----|:---------|:-------|
| **MCP tool gateway spec** | `CODEX/20_BLUEPRINTS/BLU-022_MCPToolGateway.md` | P2 | High |
| **Token/cost budget spec** | Section in GOV-007 or standalone | P2 | Medium |
| **Prompt template** | `CODEX/_templates/template_prompt.md` | P2 | Low |
| **Verification templates** | `CODEX/40_VERIFICATION/VER-001_ComplianceCheckResults.md` | P2 | Low |
| **CODEX area README updates** | All empty areas get updated READMEs | P2 | Low |

---

## 4. Architecture Decisions

Based on the v3 research's evaluation of 4 alternatives:

| Decision | Choice | Rationale |
|:---------|:-------|:----------|
| Permission engine | **OPA/Rego** (documented, not implemented) | Deterministic, CNCF graduated, auditable. Spec the policy format in GOV-007; implementation is downstream. |
| Tool sandboxing | **MCP specification** (blueprint only) | Industry-standard tool gateway. Document the architecture; implementation depends on agent platform. |
| Compliance enforcement | **2-phase workflow** | Deterministic first, LLM second. Prevents LLM-only bypass. |
| Policy integrity | **Checksum verification spec** | Document the scheme in GOV-007 + GOV-010. CI implementation is downstream. |

> **Important:** This is a **template project**. The GOV docs and workflows define *what* the rules are and *how* they should be enforced. Actual OPA/Rego engines, MCP servers, and CI pipelines are implementation-level concerns for projects that adopt the template. We spec the interface, not the runtime.

## 5. Framework Alignment Targets

The research mapped our CODEX to three frameworks. Sprint deliverables close these gaps:

| Framework | Current Coverage | After Sprint 1+2 |
|:----------|:----------------|:------------------|
| **NIST AI RMF** | Govern (partial) | Govern + Map + Manage (partial Measure) |
| **Google SAIF** | 1 of 6 principles | 4 of 6 principles (partial) |
| **Constitutional AI** | Principles only | Principles + inference-time enforcement |

## 6. What NOT To Do

Per the research's explicit non-goals and scope caveats:
1. Do NOT claim "NIST/SAIF parity" — we achieve partial coverage
2. Do NOT build a runtime OPA engine in this template — spec the interface
3. Do NOT implement Constitutional AI training-time alignment — we enforce at governance/inference time
4. Do NOT build a SIEM/SOC — spec what to log and when to escalate
5. Do NOT overclaim alignment with internal Anthropic/Google/OpenAI systems — their governance is not publicly documented

## 7. Deliverable Summary

| Sprint | Docs | Workflows | Config | Updates |
|:-------|:-----|:----------|:-------|:--------|
| **S1: Foundation** | 5 GOV docs | — | 1 YAML | 2 updates |
| **S2: Enforcement** | 1 runbook | 2 workflows | — | 2 updates |
| **S3: Assurance** | 1 blueprint | — | 1 template | 3 updates |
| **Total** | **7 documents** | **2 workflows** | **2 configs** | **7 updates** |

## 8. Verification Plan

After each sprint:
1. Run `/manage_documents` to verify all new docs pass lint
2. Verify MANIFEST.yaml includes all new documents
3. Verify TAG_TAXONOMY.yaml includes new tags (iam, sandboxing, telemetry, compliance)
4. Run `/test` to verify no existing tests broken
5. Send to DarkGravity architect for adversarial review
6. Human review of all GOV docs before merge

## 9. Open Questions for Architect Review

1. Should `AGENT_PERMISSIONS.yaml` live in `00_INDEX/` alongside MANIFEST, or in `10_GOVERNANCE/` alongside GOV-007?
2. Should we add a `15_SECURITY/` CODEX area or keep security within `10_GOVERNANCE/`?
3. Is the 3-sprint phasing correct, or should GOV-007 (permissions) be delivered separately as Sprint 0 since everything depends on it?
4. Should the template include example OPA/Rego policies or just the YAML permission schema?
5. How should we handle the governance context window problem — selective loading via manifest queries, or a dedicated context budget spec?
