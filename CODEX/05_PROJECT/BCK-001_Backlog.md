---
id: BCK-001
title: "DirtyApp — Development Backlog"
type: reference
status: ACTIVE
owner: architect
agents: [coder]
tags: [project-management, backlog, workflow]
related: [PRJ-001, BLU-001]
created: 2026-03-26
updated: 2026-03-26
version: 1.0.0
---

> **BLUF:** Prioritized feature backlog for DirtyApp. Single-phase project — all items target SPR-001.

# DirtyApp — Development Backlog

---

## Priority Legend

| Priority | Meaning |
|:---------|:--------|
| **P0** | Must have — project fails without it |
| **P1** | Should have — significantly improves quality |
| **P2** | Nice to have — defer if time is short |

---

## Backlog Items

| # | Priority | Item | Sprint | Status |
|:--|:---------|:-----|:-------|:-------|
| 1 | P0 | Project scaffolding (pyproject.toml, src layout, venv) | SPR-001 | DONE |
| 2 | P0 | Data models (Document, Page, TextBlock, enums) | SPR-001 | DONE |
| 3 | P0 | PDF classifier (scanned vs digital detection) | SPR-001 | DONE |
| 4 | P0 | Digital text extractor (PyMuPDF) | SPR-001 | DONE |
| 5 | P0 | OCR pipeline (pdf2image + pytesseract) | SPR-001 | DONE |
| 6 | P0 | Structure detection (headings, paragraphs, lists, tables) | SPR-001 | DONE |
| 7 | P0 | Markdown renderer | SPR-001 | DONE |
| 8 | P0 | Conversion pipeline orchestrator | SPR-001 | DONE |
| 9 | P0 | CLI interface (click) | SPR-001 | DONE |
| 10 | P1 | FastAPI REST API | SPR-001 | DONE |
| 11 | P1 | Image extraction and Markdown embedding | SPR-001 | DEFERRED |
| 12 | P1 | HTML output format flag | SPR-001 | DONE |
| 13 | P1 | Unit + integration tests | SPR-001 | DONE |
| 14 | P2 | Table detection heuristics | SPR-001 | DEFERRED |

---

## Change Log

| Date | Version | Change | Author |
|:-----|:--------|:-------|:-------|
| 2026-03-26 | 1.0.0 | Initial backlog from design conversation | Architect |
