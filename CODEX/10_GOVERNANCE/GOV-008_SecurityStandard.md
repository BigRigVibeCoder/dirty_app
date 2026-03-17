---
id: GOV-008
title: "Security Baseline & Sandboxing Standard"
type: governance
status: ACTIVE
tags: [gov:foundation, gov:security, codex, sandbox]
related: [BLU-021]
created: 2026-03-17
version: 1.0.0
---

# GOV-008: Security Baseline & Sandboxing Standard

This document declares the minimum security posture required for the Agentic Architect ecosystem. Unlike multi-agent frameworks requiring complex Docker/MCP orchestration, this architecture relies on a **Single-Agent, VM-Sandboxed, Git-Native** security model.

## 1. Execution Sandboxing (The "Air Gap")

Agents executing arbitrary code (bash scripts, compiled binaries, Python modules) present a critical system risk. 

**Rule: Agents MUST NOT execute local system commands on naked host machines without isolation.**

In this architecture, **Virtual Machines (VMs) serve as the primary sandbox.**
- The entire agent process runs within a dedicated VM snapshot or isolated workspace.
- If an agent generates destructive code (e.g., `rm -rf /`), the blast radius is confined to the disposable VM environment.
- No specialized in-code sandboxing (like `pysandbox` or complex Docker-in-Docker sidecars) is required or permitted, as this duplicates the infrastructure-level VM isolation and creates friction.

## 2. Secrets Management & Credential Leaks

LLM context windows are untrusted boundaries. Any text within the environment can be ingested and sent to third-party API providers (OpenAI, Anthropic, Google).

**Rules:**
1. **Zero Hardcoded Secrets:** No API keys, passwords, or sensitive tokens may be committed to code or written in prompt files.
2. **Environment Variable Injection:** All secrets MUST be loaded via `.env` files or secure runtime injection mechanisms.
3. **Pre-Commit Blocking:** The `bin/compliance_check.sh` script serves as the rigid Execution Control gate. It runs lightweight Regex scans (e.g., `sk-ant-*`) before any commit to prevent accidental leakage.

## 3. Threat Model Mitigation

| Vulnerability | Mitigation Strategy | Enforcement Layer |
|:--------------|:--------------------|:------------------|
| **Prompt Injection** | Treat prompts as code (version-controlled); rely on checksum validation in CI. | GOV-011 |
| **Destructive Execution** | Run the agent inside a dedicated VM. Revert snapshot if the agent bricks the OS. | Infrastructure |
| **Credential Leakage** | Enforce pre-commit `gitleaks` or `compliance_check.sh` screening. | Git Hook |
| **Silent Rule Evasion** | The compliance script itself enforces its own execution before code enters history. | CI/CD Pathway |

## 4. Compliance & Auditing

The `compliance_check.sh` gate is non-negotiable. Bypassing it via `git commit --no-verify` is acceptable **only** when debugging the compliance engine itself or resolving a false positive. In such cases, the agent or human MUST manually record the bypass reason in the commit message body.

> **Note:** The agent does not require multi-party "Approver" roles to submit code. The combination of Git branches, the pre-commit script, and human review during PR merges provides sufficient "Human-In-The-Loop" (HITL) protection for a single-agent architecture.
