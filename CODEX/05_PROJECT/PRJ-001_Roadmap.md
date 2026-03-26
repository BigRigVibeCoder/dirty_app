---
id: PRJ-001
title: "DirtyApp PDF-to-Markdown Converter — Roadmap"
type: explanation
status: DRAFT
owner: human
agents: [all]
tags: [project-management, roadmap, governance, agentic-development]
related: [BCK-001, BLU-001]
created: 2026-03-26
updated: 2026-03-26
version: 1.0.0
---

> **BLUF:** DirtyApp is a personal-use PDF-to-Markdown converter with OCR support. The goal is a Python CLI tool and FastAPI service that takes scanned or digital PDFs and produces clean Markdown output. Single-phase delivery. One agent (Architect + Developer).

# DirtyApp PDF-to-Markdown Converter — Project Roadmap

> **This document is authored by the Human. The Architect Agent maintains it.**

---

## 1. Project Vision

PDF documents — especially scanned ones — are black boxes. You can't search them, you can't edit them, you can't version them. This tool cracks them open.

DirtyApp takes a PDF (scanned or digital), runs OCR where needed, detects document structure (headings, paragraphs, lists, tables), and outputs clean Markdown. It exposes this as both a CLI tool and a lightweight REST API.

Success looks like: `dirty-app convert invoice.pdf` → `invoice.md` with readable, structured Markdown.

---

## 2. Guiding Principles

- **Markdown-first:** Markdown is the primary output. HTML is a conversion flag, not the default.
- **OCR by default:** Assume every PDF might be scanned. Digital text extraction is a fast path, not the only path.
- **Good enough structure:** We detect headings, paragraphs, lists, and tables. We don't try to pixel-perfect reproduce the PDF layout.
- **Personal tool quality:** No auth, no multi-tenancy, no cloud deploy. But the code is clean, tested, and well-structured.

---

## 3. Scope

### 3.1 In Scope
- PDF-to-image rendering (poppler/pdf2image)
- OCR via Tesseract (pytesseract)
- Digital PDF text extraction (pdfplumber or PyMuPDF)
- Document structure detection (headings, paragraphs, lists, tables)
- Image extraction and Markdown embedding
- Markdown output (`.md` files)
- Optional HTML output via `--format html` flag
- CLI interface (`dirty-app convert <file>`)
- FastAPI REST API (`POST /convert`)
- Unit and integration tests

### 3.2 Out of Scope
- Web UI / frontend
- User authentication or multi-tenancy
- Cloud deployment or containerization
- PDF form field extraction
- Handwriting recognition
- Multi-language OCR (English only for v1)
- PDF generation (output only, no round-trip)

---

## 4. Delivery Phases

### Phase 1: Core Converter + CLI + API
**Goal:** Fully functional PDF-to-Markdown pipeline with CLI and API access.
**Exit criteria:**
- [ ] CLI converts a scanned PDF to Markdown with correct structure
- [ ] CLI converts a digital PDF to Markdown with correct structure
- [ ] API accepts PDF upload and returns Markdown
- [ ] `--format html` flag produces valid HTML
- [ ] Images extracted and referenced in output Markdown
- [ ] Unit tests pass with >80% coverage on core modules

**Key deliverables:**
- `BLU-001` — PDF Converter System Blueprint
- `SPR-001` — Core implementation sprint

---

## 5. Agent Team

| Role | Agent Type | Primary CODEX Docs |
|:-----|:-----------|:------------------|
| Architect + Developer | Single Agent | `AGT-001`, `AGT-002`, `BLU-001`, `SPR-001` |

---

## 6. Key Contracts

> No formal `CON-` contracts for this project. Single-agent, personal tool — the blueprint (`BLU-001`) serves as both spec and contract.

---

## 7. Success Criteria

This project is complete when:
- [ ] Phase 1 exit criteria met
- [ ] CLI and API both functional
- [ ] Tests pass
- [ ] Human signs off

---

## 8. Change Log

| Date | Version | Change | Author |
|:-----|:--------|:-------|:-------|
| 2026-03-26 | 1.0.0 | Initial roadmap | Human + Architect |
