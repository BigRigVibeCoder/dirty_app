---
id: GOV-009
title: "Data Governance & LLM Context Standard"
type: governance
status: ACTIVE
tags: [gov:foundation, gov:data, codex, privacy]
related: [BLU-021, GOV-008]
created: 2026-03-17
version: 1.0.0
---

# GOV-009: Data Governance & LLM Context Standard

Agentic architectures are essentially enormous context-reading engines. Everything an agent reads (via tools like `view_file` or `codebase_search`) is transmitted over the internet to a third-party Language Model provider.

This document establishes the classification and processing rules for data within the Agentic Architect template.

## 1. Data Classification Tiers

All data within an agentic project must fall into one of three tiers:

| Tier | Definition | Handling Rule |
|:---|:---|:---|
| **Public** | Open-source code, public documentation, non-sensitive configs. | Can be freely read by the agent and sent to ANY provider (OpenAI, Anthropic, Google). |
| **Internal** | Proprietary source code, unreleased architecture docs, internal API specs. | Can be read by the agent, but MUST only be sent to providers with **Zero Data Retention / Enterprise Agreements**. (i.e., NO model training permitted). |
| **Restricted** | Customer databases, PII, live production passwords, regulated data (HIPAA/SOC2). | **NEVER ALLOWED IN CONTEXT.** The agent MUST NOT read, grep, or process this data under any circumstances. |

## 2. LLM Provider Routing

Because this template leverages a single-agent orchestrator that dictates model routing, the following rules apply:

- **Default Providers:** Only Enterprise-tier LLM endpoints (or those strictly guaranteeing they do not train on API payload data) should be used for `Internal` data. 
- **Restricted Processing:** If a specific task *requires* parsing `Restricted` or regulated data, the agent MUST be routed to a **Local LLM** (e.g., Llama-3 running on the local host/VM) where the data never leaves the network perimeter.

## 3. PII & Secret Redaction

Human developers are responsible for ensuring that databases, environment dumps, or live logs provided to the agent have been stripped of Personal Identifiable Information (PII).

**Rule: Treat the Agent as an Untrusted Third Party**
If you would not paste a log line into a public ChatGPT window, you MUST NOT paste it into the agent's prompt or ask the agent to read the raw log file.

- Use `.env` files for secrets (per GOV-008), which the agent ignores.
- Provide sanitized, mocked database dumps (e.g., `test_db.sqlite`) rather than downloading live production dumps into the agent's workspace.
- The Git pre-commit hook (`bin/compliance_check.sh`) acts as the final failsafe against accidentally committing restricted data that the agent might have hallucinated or copied.

## 4. Retention

- **Agent Logs & Transcripts:** Multi-turn transcripts often contain sensitive codebase logic. These logs should be stored locally in `.gemini/` or `.darkgravity/` directories. They should NOT be synced to public remote repositories unless explicitly scrubbed.
- **Cache Clearing:** If `Restricted` data is accidentally ingested by the agent, the session cache MUST be cleared, and the transcript must be deleted from the local disk immediately to prevent subsequent leakage or cross-contamination. 
