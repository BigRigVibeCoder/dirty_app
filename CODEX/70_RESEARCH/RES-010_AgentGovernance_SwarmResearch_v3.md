# Feature Specification: Advanced Agentic Governance (CODEX Evolution)

## 1. Executive Summary

This specification upgrades CODEX from a **passive documentation governance layer** into an **active policy enforcement system** for AI coding agents.

Today, CODEX is strong at:
- deterministic documentation structure,
- machine-readable policy indexing,
- governance discoverability,
- workflow standardization.

What it lacks for 2025–2026 is:
- **runtime policy enforcement**,
- **least-privilege agent controls**,
- **security and data handling standards**,
- **formal incident and change governance**,
- **prompt and model behavior governance**,
- **budgeting and telemetry-backed oversight**.

> **Note on "2025–2026 parity":** The claim in earlier drafts that this achieves parity with Anthropic, Google, or OpenAI internal systems is removed. The internal governance architectures of those organizations are not publicly documented in sufficient detail to make that comparison. What this specification does is align CODEX with publicly available frameworks (NIST AI RMF, Google SAIF, Constitutional AI principles) and with patterns visible in open-source agent platforms. That is a meaningful and verifiable target; parity with undisclosed internal systems is not.

The recommended target state is a hybrid architecture:

> **Docs-as-Code-as-Guardrails**
>
> Human-authored governance docs define policy.  
> Machine-readable manifests and taxonomies expose policy.  
> Runtime workflows enforce policy before, during, and after agent action.

This aligns with:
- **NIST AI RMF**: Govern / Map / Measure / Manage (partial coverage — see Section 4.1)
- **Google SAIF**: secure-by-design AI systems (partial alignment — see Section 4.2)
- **Anthropic Constitutional AI**: explicit normative constraints at governance time (not training time — see Section 4.3)
- **modern agent platform practice**: tool gating, sandboxing, auditability, human approval, eval-driven release controls

### 1.1 Critical Threat Model Acknowledgment

This specification introduces enforcement machinery. That machinery is itself an attack surface. The following threats are addressed explicitly throughout this document:

1. **Policy file tampering**: An agent or attacker modifies GOV docs, `MANIFEST.yaml`, or `AGENT_PERMISSIONS.yaml` to weaken controls. → Addressed in Section 5.3 and Section 13.7.
2. **Auditor agent compromise**: The LLM compliance auditor is prompt-injected or manipulated via crafted diffs. → Addressed in Section 7.1 and Section 13.2.
3. **MCP wrapper bypass**: Bugs in MCP server implementations allow agents to escape sandboxing. → Addressed in Section 8.2 and Section 13.8.
4. **Enforcement engine manipulation**: The compliance check workflow itself is targeted by adversarial inputs. → Addressed in Section 7.1.

A governance framework that does not threat-model its own enforcement layer is incomplete. These are not edge cases; they are the primary attack surface once enforcement is in place.

> **Note on Section 13:** Section 13 (Threat Mitigations Detail) is defined in the implementation phasing plan (Section 12). Sections 13.2, 13.7, and 13.8 are produced as Phase 3 deliverables. Forward references to Section 13 in this document refer to that planned artifact. The structure and required content of each subsection is specified in Section 12.3.

---

# 2. Objectives

## 2.1 Primary Goals
1. Add missing governance documents `GOV-007` through `GOV-011`.
2. Introduce active runtime workflows:
 - `/compliance_check`
 - `/incident_response`
3. Enforce strict agent boundaries:
 - read/write/execute scopes,
 - sandboxed tool execution via MCP (see Section 8.2),
 - human approval gates,
 - token/cost budgets (see Section 8.4).
4. Extend `MANIFEST.yaml` and `TAG_TAXONOMY.yaml` to support governance metadata for security, telemetry, permissions, and compliance (see Section 9).
5. Manage governance context window consumption to prevent token bloat (see Section 10).

## 2.2 Non-Goals
1. Replacing all existing GOV docs.
2. Building a full SIEM/SOC platform.
3. Solving universal AI safety in one iteration.
4. Turning governance into a pure LLM decision layer.
5. Claiming complete NIST AI RMF coverage (see Section 4.1 for explicit scope).
6. Achieving Constitutional AI in the training-time sense — this specification governs agent behavior at inference time through documented policy, not through RLHF/RLAIF constitutional ranking (see Section 4.3).

---

# 3. Current State vs Target State

## 3.1 Current State
Existing strengths:
- `10_GOVERNANCE/` as authoritative policy source
- YAML frontmatter on every doc
- `00_INDEX/MANIFEST.yaml` as machine-readable registry
- controlled taxonomy
- deterministic workflows (`/manage_documents`, `/git_commit`, `/test`)
- runbook foundation

## 3.2 Gap Analysis
Missing capabilities:
1. **Agent IAM / least privilege**
2. **Security baseline**
3. **Data handling rules**
4. **Formal change approval and rollback**
5. **Prompt lifecycle governance**
6. **Runtime compliance auditing**
7. **Incident handling**
8. **Budget and telemetry controls**
9. **Tool sandboxing**
10. **Capability declaration and enforcement**
11. **Governance context management** (token budget for governance docs loaded into agent context)

## 3.3 Target State
A governed agent system where:
- every agent has an explicit role and capability profile,
- every tool call is mediated through a sandboxed interface layer,
- every critical action is checked against policy,
- every run emits auditable telemetry,
- every exception path has a runbook,
- every deployment/destructive action requires HITL approval,
- policy files themselves are integrity-protected and change-controlled,
- governance context is loaded selectively to avoid token exhaustion.

---

# 4. Alignment to External Frameworks

## 4.1 NIST AI RMF Mapping

**Scope caveat:** The NIST AI RMF is a comprehensive framework with detailed subcategories covering organizational accountability, third-party risk, workforce considerations, stakeholder engagement, impact assessment, bias testing, and fairness metrics. This specification addresses a subset of the framework focused on technical enforcement controls for agentic coding systems. The mapping below reflects **partial coverage** and should not be read as full conformance.

Subcategories explicitly **not addressed** in this specification:
- Govern: organizational accountability structures, third-party risk management, workforce diversity
- Map: stakeholder engagement processes, sociotechnical impact assessment
- Measure: bias testing, fairness metrics, demographic impact evaluation

| NIST AI RMF Function | CODEX Capability (Partial) | New/Updated Artifact |
| --- | --- | --- |
| Govern | Organizational policy, roles, change gates, auditability | GOV-007..011, RUN-002 |
| Map | Contextualize data, model, tool, and use-case risks | GOV-008, GOV-009, GOV-011 |
| Measure | Runtime compliance checks, telemetry, testing, evals | `/compliance_check`, GOV-006 updates, manifest metadata |
| Manage | Incident response, rollback, HITL escalation, permission requests | RUN-002, GOV-010, sandboxed enforcement |

Full NIST AI RMF conformance would require additional organizational, process, and fairness work beyond this specification's scope.

## 4.2 Google SAIF Mapping

**Scope caveat:** Google SAIF (Secure AI Framework) is a set of principles published by Google in 2023. The mapping below cites specific SAIF principles by name as published. This specification achieves **partial alignment** — it addresses the technical controls dimension of SAIF but does not address organizational culture, supply chain vendor assessment, or model evaluation at scale. The mapping should not be read as full SAIF conformance.

SAIF principles addressed (partial):

| SAIF Principle | CODEX Implementation | Coverage |
| --- | --- | --- |
| Expand strong security foundations to the AI ecosystem | Sandboxed tool execution, secrets policy, dependency scanning (GOV-008) | Partial — covers development pipeline; does not cover model training infrastructure |
| Extend detection and response to bring AI into existing SOC visibility | `/compliance_check` telemetry fields, `/incident_response` workflow, audit log requirements | Partial — defines what to log and when to escalate; does not build a SOC |
| Automate defenses to keep pace with existing and new threats | Deterministic Phase 1 checks in `/compliance_check`, CI-enforced scanning, deny-by-default permission engine | Partial — automates pre-merge and pre-execution checks; does not automate threat intelligence |
| Harmonize platform-level controls | MCP tool gateway as unified enforcement point, OPA/Rego permission engine | Partial — covers agentic tool calls; does not cover model serving infrastructure |
| Adapt controls to accommodate the dual-use nature of AI | HITL gates on dangerous actions, data classification rules (GOV-009), prompt governance (GOV-011) | Partial — addresses misuse prevention at the agent layer |

SAIF principles **not addressed** in this specification:
- Understand the AI supply chain at the model and dataset level
- Conduct red-teaming and adversarial testing at model scale
- Organizational security culture and AI literacy programs

## 4.3 Constitutional AI Mapping

**Important scope clarification:** Anthropic's Constitutional AI (CAI) as described in their 2022 paper involves a **training-time** process: a set of constitutional principles is used to rank model outputs during RLHF/RLAIF, shaping model weights to internalize those principles. This specification does **not** implement Constitutional AI in that sense. CODEX does not modify model weights, does not perform RLAIF, and does not have access to training infrastructure.

What this specification does implement is **governance-time policy authoring** that is *inspired by* the Constitutional AI approach:
- Explicit, enumerated behavioral norms (analogous to constitutional principles, but enforced at inference time through prompts and policy checks rather than baked into weights)
- Prioritized refusal and deferral rules
- Conflict resolution hierarchy
- Semantic review by an auditor agent for ambiguous cases

This is a meaningful but fundamentally different mechanism. The analogy is: Constitutional AI shapes what a model *wants* to do; this specification shapes what an agent *is permitted* to do at runtime. Both aim at aligned behavior; the enforcement layer is different.

This maps to:
- `GOV-011_PromptGovernance.md` (behavioral norms, refusal rules)
- `/compliance_check` (enforcement of norms at action time)
- escalation rules in `GOV-007` and `GOV-010` (conflict resolution hierarchy)

---

# 5. Recommended Architecture

## 5.1 Architectural Principle
Use a **three-layer control model**:

1. **Static Policy Layer**
 - GOV docs
 - frontmatter metadata
 - manifest registration
 - taxonomy constraints

2. **Execution Control Layer**
 - sandboxed tool gateway via MCP (see Section 8.2 for implementation detail)
 - permission engine (OPA/Rego or Cedar — see Section 5.4)
 - token/cost budget monitor (see Section 8.4)
 - HITL approval gate

3. **Assurance Layer**
 - deterministic static checks
 - test workflows
 - auditor-agent semantic compliance review (bounded scope — see Section 7.1)
 - incident logging and response

## 5.2 Why This Architecture
Pure docs are not enough because agents act at runtime.  
Pure runtime AI judging is not enough because LLMs are nondeterministic.

So the correct design is:
- **deterministic where possible**
- **LLM review where ambiguity exists and scope is bounded**
- **human approval where irreversible risk exists**

This is the same pattern used in mature secure systems:
- policy definitions,
- enforcement points,
- logging,
- post-incident recovery.

## 5.3 Policy File Integrity Protection

The governance documents and machine-readable policy files are themselves high-value targets. An agent that can modify `AGENT_PERMISSIONS.yaml` or `GOV-007` can effectively grant itself any permission.

**Required controls:**

1. **Write-protect policy files from agent roles.** No agent role below Human Maintainer may write to `CODEX/00_INDEX/AGENT_PERMISSIONS.yaml`, `CODEX/10_GOVERNANCE/GOV-007` through `GOV-011`, or `MANIFEST.yaml` without HITL approval (see GOV-007 role matrix).
2. **Cryptographic integrity checks.** Policy files have SHA-256 checksums stored out-of-band in a separate signed manifest committed to a protected CI artifact store (not a path writable by agents). The compliance engine verifies checksums before loading policy.
3. **Change detection in CI.** Any diff touching policy files triggers mandatory human review and blocks merge until approved.
4. **Immutable audit log.** Policy file changes are written to an append-only log that agents cannot modify.
5. **Bootstrap trust.** The initial policy load must come from a trusted source: a pinned git commit hash verified by CI against the out-of-band checksum store. The checksum store is a CI artifact (e.g., a GitHub Actions artifact or S3 object with object-lock) written only by the CI pipeline running under human-controlled credentials, not by any agent role. The compliance engine reads the checksum store path from an environment variable set by CI, not from any file that an agent can overwrite.

**Bootstrap trust detail:** The integrity verification chain is:
- CI pipeline (trusted root, human-controlled credentials) generates checksums at merge time and writes them to the protected artifact store.
- At runtime, the compliance engine reads the artifact store path from `CODEX_CHECKSUM_STORE_URL` (environment variable, set by CI).
- The compliance engine fetches checksums over TLS from the artifact store and verifies each policy file before loading it.
- If any checksum fails, the compliance engine halts and triggers `/incident_response` at SEV-1.
- The checksum verification code itself is part of the compliance engine binary/package, which is itself pinned to a specific version in the CI pipeline and verified against a published hash. This pins the verification code outside the agent-writable filesystem.

**What this does not fully solve:** A sufficiently privileged attacker with repository write access and CI credentials can still modify policy files and update the checksum store. This specification assumes the human maintainer role and CI infrastructure are trusted roots. Protecting those is an organizational and infrastructure security problem outside this specification's scope.

## 5.4 Architecture Alternatives Considered

The three-layer model with sandboxed tool execution and LLM auditing is not the only viable architecture. The following alternatives were evaluated:

### Option A: OPA/Rego-Based Policy Enforcement
**Open Policy Agent (OPA)** with Rego policy language is a mature, widely-deployed deterministic policy engine used in Kubernetes, API gateways, and CI systems.

| Dimension | Assessment |
| --- | --- |
| Maturity | Production-grade, CNCF graduated project |
| Determinism | Fully deterministic — no LLM involvement |
| Expressiveness | Rego handles complex attribute-based rules |
| Integration | Requires OPA sidecar or API call from agent orchestrator |
| Learning curve | Rego syntax is non-trivial |
| Fit for CODEX | Strong for permission checks; cannot handle semantic policy review |

**Verdict:** OPA/Rego should be the **preferred implementation** for the permission engine component (Section 8.1). It is more reliable than custom Python logic and has an established ecosystem. The YAML permission schema in Section 6.2 uses a human-readable intermediate format; Section 8.1 specifies the translation layer to OPA data model.

### Option B: Cedar (AWS Authorization Policy Language)
**Cedar** is a purpose-built authorization language from AWS designed for fine-grained, auditable access control.

| Dimension | Assessment |
| --- | --- |
| Maturity | Open-sourced 2023, growing adoption |
| Determinism | Fully deterministic |
| Expressiveness | Designed specifically for authorization decisions |
| Integration | Rust library with Python/Java bindings |
| Fit for CODEX | Strong alternative to OPA for permission engine |

**Verdict:** Cedar is a viable alternative to OPA, particularly if the team has AWS infrastructure familiarity. Either OPA or Cedar is preferable to a custom permission engine.

### Option C: CI/CD Policy Gates Only
Use existing CI/CD mechanisms — GitHub Actions required checks, branch protection rules, CODEOWNERS — as the primary enforcement layer.

| Dimension | Assessment |
| --- | --- |
| Maturity | Production-grade, widely understood |
| Coverage | Pre-merge only; no runtime enforcement |
| Gaps | Cannot gate mid-session agent tool calls |
| Fit for CODEX | Necessary but not sufficient |

**Verdict:** CI/CD gates are **required as a defense-in-depth layer** but cannot replace runtime enforcement for agentic systems that act between commits.

### Option D: Wasm-Based Tool Sandboxing
WebAssembly sandboxing (e.g., via Wasmtime or WASI) provides strong isolation for tool execution without requiring a network-based MCP server.

| Dimension | Assessment |
| --- | --- |
| Maturity | Wasmtime is production-grade; WASI is still evolving |
| Isolation | Strong memory and capability isolation |
| Performance | Near-native for compute; I/O overhead varies |
| Fit for CODEX | Strong alternative for `execute` scope sandboxing |

**Verdict:** Wasm sandboxing is a **viable alternative or complement** to MCP-based tool isolation, particularly for the `test-runner` and `execute` scopes. It should be evaluated as a fallback if MCP adoption stalls (see Section 8.2).

### Recommended Synthesis
- **Permission engine**: OPA/Rego (or Cedar) — deterministic, auditable
- **Tool sandboxing**: MCP where available; Wasm as fallback for execution isolation
- **Semantic review**: Bounded LLM auditor for ambiguous policy interpretation only
- **Pre-merge gates**: CI/CD required checks as defense-in-depth layer

---

# 6. Governance Document Expansion

## 6.1 New Documents Overview

| ID | File | Purpose | Priority |
| --- | --- | --- | --- |
| GOV-007 | `CODEX/10_GOVERNANCE/GOV-007_AgentPermissions.md` | Least-privilege permissions and scope boundaries | Critical |
| GOV-008 | `CODEX/10_GOVERNANCE/GOV-008_SecurityStandard.md` | Security-by-design baseline for agentic systems | Critical |
| GOV-009 | `CODEX/10_GOVERNANCE/GOV-009_DataGovernance.md` | Data classification, PII, retention, egress rules | Critical |
| GOV-010 | `CODEX/10_GOVERNANCE/GOV-010_ChangeManagement.md` | Approval gates, rollback, audit trails, exception handling | High |
| GOV-011 | `CODEX/10_GOVERNANCE/GOV-011_PromptGovernance.md` | Prompt lifecycle, versioning, injection defenses, context policy | High |

---

## 6.2 GOV-007: Agent Permissions

**File:** `CODEX/10_GOVERNANCE/GOV-007_AgentPermissions.md`

### Purpose
Define machine-enforceable permissions per agent role.

### Required Sections
1. Purpose
2. Scope
3. Agent roles
4. Permission model
5. Tool access matrix
6. Escalation / temporary elevation
7. Denied actions
8. HITL-required actions
9. Audit requirements
10. Exception process
11. **Policy file integrity requirements** (see Section 5.3)

### Recommended Permission Model
Use explicit scopes:
- `read`
- `write`
- `execute`
- `network`
- `git`
- `secrets`
- `deploy`
- `approve`

### Example YAML Frontmatter
```yaml
---
doc_id: GOV-007
title: Agent Permissions
version: 1.0.0
status: active
owner: architecture
tags: [governance, iam, compliance, sandboxing]
enforcement_level: blocking
applies_to: [all_agents, swarm_engine, mcp_servers]
related_docs: [GOV-005, GOV-008, GOV-010, RUN-002]
---
```

### Example Role Matrix

| Role | Read | Write | Execute | Network | Git Push | Deploy | Secrets |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Researcher | repo/docs only | docs only | no | allowlisted only | no | no | no |
| Coder | repo/src/tests | src/tests/generated only | sandbox only | package registries only | no | no | no |
| Tester | repo/tests/build artifacts | test outputs only | sandbox only | no | no | no | no |
| Architect | repo/* | governance/docs/config only | limited | allowlisted | no | no | no |
| Release Agent | repo/release files | version/changelog only | signed pipeline only | artifact registries | controlled | controlled | no |
| Human Maintainer | full by policy | full by policy | controlled | controlled | yes | yes | approved only |

**Critical constraint:** No agent role (including Architect) may write to policy files (`AGENT_PERMISSIONS.yaml`, GOV-007 through GOV-011, `MANIFEST.yaml`) without explicit HITL approval. This is enforced at the permission engine level, not just by policy prose.

### Enforcement Recommendation
Implement deny-by-default using OPA/Rego or Cedar (see Section 5.4).  
Every action must map to:
- actor,
- resource,
- action,
- environment,
- approval state.

### YAML Permission Schema and OPA Translation

The YAML schema below is a **human-readable intermediate format** for authoring permissions. It is not OPA/Rego syntax. The permission engine translates this schema into OPA data at load time via a schema adapter (see Section 8.1 for the adapter specification).

```yaml
agent_permissions:
  researcher:
 read: ["docs/**", "CODEX/**", "README.md"]
 write: ["docs/**", "CODEX/**"]
 execute: []
 network: ["https://docs.python.org", "https://developer.mozilla.org"]
 git:
 commit: false
 push: false
 requires_hitl_for: ["delete:*", "modify:10_GOVERNANCE/*", "modify:00_INDEX/AGENT_PERMISSIONS.yaml"]
 write_denied_always: ["CODEX/00_INDEX/AGENT_PERMISSIONS.yaml", "CODEX/10_GOVERNANCE/GOV-007*"]
```

The OPA data model equivalent (loaded into OPA as `data.agent_permissions`):

```rego
# data/agent_permissions.json (generated by schema adapter)
{
  "researcher": {
 "read": ["docs/**", "CODEX/**", "README.md"],
 "write": ["docs/**", "CODEX/**"],
 "execute": [],
 "network": ["https://docs.python.org", "https://developer.mozilla.org"],
 "git": {"commit": false, "push": false},
 "requires_hitl_for": ["delete:*", "modify:10_GOVERNANCE/*"],
 "write_denied_always": [
 "CODEX/00_INDEX/AGENT_PERMISSIONS.yaml",
 "CODEX/10_GOVERNANCE/GOV-007*"
 ]
  }
}
```

Example OPA policy (Rego):

```rego
package codex.permissions

import future.keywords.if
import future.keywords.in

default allow = false

# Deny always-denied write targets regardless of role
deny if {
  input.action == "write"
  some pattern in data.agent_permissions[input.role].write_denied_always
  glob.match(pattern, [], input.resource)
}

# Allow read if resource matches role's read patterns
allow if {
  not deny
  input.action == "read"
  some pattern in data.agent_permissions[input.role].read
  glob.match(pattern, [], input.resource)
}

# Require HITL for sensitive actions
requires_hitl if {
  some pattern in data.agent_permissions[input.role].requires_hitl_for
  glob.match(pattern, [], concat(":", [input.action, input.resource]))
}
```

The schema adapter is a standalone tool (`tools/permission_schema_adapter.py`) that converts `AGENT_PERMISSIONS.yaml` to the OPA JSON data format and verifies the output against a JSON Schema before writing it to the OPA data directory. The adapter is run as a CI step whenever `AGENT_PERMISSIONS.yaml` changes.

---

## 6.3 GOV-008: Security Standard

**File:** `CODEX/10_GOVERNANCE/GOV-008_SecurityStandard.md`

### Purpose
Establish secure development and operation standards for agents.

### Required Coverage
1. Secrets management
2. Dependency and supply chain security
3. SAST/DAST/scanning requirements
4. Sandbox execution policy
5. Network egress restrictions
6. Artifact integrity and provenance
7. Log sanitization
8. Vulnerability disclosure and remediation SLA
9. Third-party tool onboarding
10. Model/provider risk review
11. **Multi-provider data processing agreements** (see Section 8.5)

### Required Policies
- no raw secrets in prompts
- no writing secrets to logs
- all execute actions run in sandbox
- no unrestricted shell access
- allowlist external domains
- dependency pinning required
- lockfiles mandatory
- code scanning before merge
- critical CVEs block merge

### Suggested Security Controls
- `gitleaks` for secret scanning
- `trivy` for filesystem/container scanning
- `semgrep` for SAST
- SBOM generation via `syft`
- provenance where possible via SLSA-compatible workflow

### Tradeoff
**Option A: simple markdown standard only**
- Pros: easy to adopt
- Cons: weak enforcement

**Option B: markdown + CI-enforced scanners**
- Pros: real control, measurable
- Cons: more setup, false positives

**Recommendation:** Option B.

---

## 6.4 GOV-009: Data Governance

**File:** `CODEX/10_GOVERNANCE/GOV-009_DataGovernance.md`

### Purpose
Define what data agents may access, transform, send, retain, or store.

### Required Data Classes
- `public`
- `internal`
- `confidential`
- `restricted`
- `regulated`

### Required Rules
1. PII must be classified before processing.
2. Restricted/regulated data cannot be sent to external LLM APIs unless explicitly approved.
3. Prompts containing sensitive data must be redacted/minimized.
4. Logs must not contain secrets, access tokens, raw PII, or customer payloads.
5. Retention windows must be explicit.
6. Training/fine-tuning on user data must be opt-in and documented.
7. External API egress must be logged.
8. **Data governance rules apply per provider** — different providers have different data processing agreements (DPAs). Sending `confidential` data to Provider A (with an enterprise DPA) is not equivalent to sending it to Provider B (consumer API). GOV-009 must enumerate approved providers per data class. See Section 8.5.

### Suggested Metadata Fields
```yaml
data_classification: internal
contains_pii: false
retention_days: 30
egress_allowed: false
approved_processors: []
```

### Why It Matters
Without data governance, security rules are incomplete.  
Most real-world AI incidents are not model-misalignment incidents; they are data leakage, credential leakage, or unauthorized retention incidents.

---

## 6.5 GOV-010: Change Management

**File:** `CODEX/10_GOVERNANCE/GOV-010_ChangeManagement.md`

### Purpose
Control risky changes beyond normal git hygiene.

### Required Sections
1. Change classes
2. Approval gates
3. Required evidence
4. Rollback requirements
5. Emergency change path
6. Audit trail requirements
7. Separation of duties
8. Release freeze/incident override rules
9. **Policy file change controls** (changes to GOV docs and YAML policy files are always `high_risk` minimum)

### Suggested Change Classes
- `standard`
- `elevated`
- `high_risk`
- `emergency`

### Example Mapping

| Change Type | Class | Approval |
| --- | --- | --- |
| docs typo | standard | auto |
| prompt update | elevated | reviewer |
| agent permission change | high_risk | architect + maintainer |
| deployment pipeline edit | high_risk | architect + maintainer |
| GOV doc modification | high_risk | architect + maintainer |
| AGENT_PERMISSIONS.yaml modification | high_risk | architect + maintainer + checksum update |
| production secret rotation | emergency | incident commander + post-hoc review |

### Key Requirement
No agent may self-approve:
- its own permission elevation,
- deployment,
- deletion of governance docs,
- security control changes,
- **modifications to policy files or the permission engine configuration**.

---

## 6.6 GOV-011: Prompt Governance

**File:** `CODEX/10_GOVERNANCE/GOV-011_PromptGovernance.md`

### Purpose
Govern prompts as first-class system artifacts.

### Required Coverage
1. Prompt types:
 - system
 - developer
 - workflow
 - tool wrapper
 - evaluation/judge
2. Prompt versioning
3. Prompt review requirements
4. Injection resistance rules
5. Context minimization policy
6. Allowed context sources
7. Prompt registry references
8. Eval requirements before rollout
9. Drift detection
10. Rollback
11. **Auditor agent prompt integrity** (the auditor agent's system prompt is itself a governed artifact subject to all rules in this document)

### Mandatory Rules
- prompts must be version-controlled
- prompts must not contain live secrets
- external content is untrusted unless marked verified
- system prompts cannot be silently changed
- evaluator prompts require gold-test validation
- context injection must be source-attributed
- **the auditor agent's system prompt must be pinned to a specific version and verified against a stored checksum before each compliance run**

### Recommended Repo Addition
Add:
- `CODEX/40_TEMPLATES/PROMPT_TEMPLATE.md`
- optionally `CODEX/20_STANDARDS/PROMPT_REGISTRY.yaml`

---

# 7. Runtime Compliance Workflows

## 7.1 `/compliance_check`

### Purpose
Active pre-merge and pre-execution policy audit.

### Workflow Goal
Check proposed changes and intended actions against:
- governance docs,
- manifest registration,
- tags/taxonomy,
- permission rules,
- security/data requirements,
- prompt governance requirements.

### Threat Model for the Compliance Workflow Itself

The compliance check workflow is an enforcement point and therefore a high-value target. The following attacks must be mitigated:

**Attack 1: Crafted diff manipulates auditor agent**
A malicious or compromised agent submits a diff containing adversarial text designed to manipulate the LLM auditor into returning `PASS`.

*Mitigations:*
- Deterministic checks (Phase 1) run first and cannot be overridden by LLM output.
- The auditor agent receives the diff as **data**, not as instructions. The system prompt explicitly instructs the auditor to treat all diff content as untrusted input.
- The auditor's system prompt is pinned and checksum-verified before each run (GOV-011).
- Auditor output is validated against a strict schema — free-form text cannot produce a `PASS` result; only a structured JSON/YAML response matching the required schema is accepted.
- A deterministic post-processor validates that the auditor's cited evidence actually exists in the diff (no hallucinated citations).

**Attack 2: Policy files modified before compliance check loads them**
An agent modifies `AGENT_PERMISSIONS.yaml` and then triggers a compliance check that loads the modified (weakened) policy.

*Mitigations:*
- The compliance engine verifies policy file checksums against out-of-band stored values before loading (Section 5.3).
- Policy files are write-protected from agent roles (GOV-007).
- Any diff touching policy files automatically escalates to `ESCALATE_TO_HUMAN` regardless of other check results.

**Attack 3: Compliance check itself is bypassed**
An agent finds a path to execute actions without triggering the compliance workflow.

*Mitigations:*
- Enforcement is at the permission engine and MCP gateway level, not only at the workflow level. The compliance check is an additional gate, not the only gate.
- The permission engine (OPA/Rego or Cedar) enforces deny-by-default independently of whether `/compliance_check` was invoked.
- CI gates enforce compliance check completion as a required status check before merge.

### Recommended Execution Phases

#### Phase 1: Deterministic Checks
Run first, unconditionally, before any LLM involvement. These checks are fully automatable and produce binary pass/fail results