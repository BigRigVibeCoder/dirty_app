---
id: BLU-001
title: "PDF-to-Markdown Converter — System Blueprint"
type: reference
status: APPROVED
owner: architect
agents: [coder, tester]
tags: [architecture, blueprint, pdf, ocr, converter]
related: [PRJ-001, SPR-001]
created: 2026-03-26
updated: 2026-03-26
version: 1.0.0
---

> **BLUF:** This blueprint defines the architecture of the DirtyApp PDF-to-Markdown converter. Python application with a 4-stage pipeline (Render → OCR → Structure → Output), exposed via CLI and FastAPI. Uses Tesseract for OCR, poppler for PDF rendering, and PyMuPDF for digital text extraction.

# PDF-to-Markdown Converter — System Blueprint

---

## 1. System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      ENTRY POINTS                           │
│  ┌─────────────┐    ┌──────────────────────────┐            │
│  │   CLI        │    │   FastAPI REST API        │           │
│  │  (click)     │    │  POST /convert            │           │
│  └──────┬──────┘    └────────────┬──────────────┘           │
│         │                        │                           │
│         └────────┬───────────────┘                           │
│                  ▼                                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              CONVERSION PIPELINE                      │   │
│  │                                                       │   │
│  │  Stage 1: PDF Classifier                              │   │
│  │    → Is this a scanned PDF or digital PDF?            │   │
│  │    → Route to appropriate extraction path             │   │
│  │                                                       │   │
│  │  Stage 2a: Digital Text Extraction (PyMuPDF)          │   │
│  │    → Fast path: extract text + layout directly        │   │
│  │                                                       │   │
│  │  Stage 2b: OCR Path (scanned PDFs)                    │   │
│  │    → pdf2image: render pages as images                │   │
│  │    → pytesseract: OCR each page image                 │   │
│  │    → Extract embedded images separately               │   │
│  │                                                       │   │
│  │  Stage 3: Structure Detection                         │   │
│  │    → Detect headings (font size / bold heuristics)    │   │
│  │    → Detect paragraphs, lists, tables                 │   │
│  │    → Build document tree                              │   │
│  │                                                       │   │
│  │  Stage 4: Output Rendering                            │   │
│  │    → Render document tree as Markdown                 │   │
│  │    → Optionally convert to HTML                       │   │
│  │    → Write extracted images to output directory       │   │
│  └──────────────────────────────────────────────────────┘   │
│                  ▼                                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              OUTPUT                                   │   │
│  │  output.md + images/ directory                        │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Tech Stack

| Component | Library | Version | Purpose |
|:----------|:--------|:--------|:--------|
| Language | Python | 3.11+ | Core runtime |
| PDF rendering | pdf2image | latest | Convert PDF pages to images for OCR |
| PDF text | PyMuPDF (fitz) | latest | Extract text from digital PDFs |
| OCR | pytesseract | latest | Optical character recognition |
| Image processing | Pillow | latest | Image manipulation |
| CLI | click | latest | Command-line interface |
| API | FastAPI + uvicorn | latest | REST API |
| Markdown → HTML | markdown | latest | Optional HTML output |
| Testing | pytest + pytest-cov | latest | Test framework |

### 2.1 System Dependencies

These must be installed on the host OS (not pip-installable):

| Dependency | Install Command (Debian/Ubuntu) |
|:-----------|:-------------------------------|
| Tesseract OCR | `sudo apt install tesseract-ocr` |
| Poppler utils | `sudo apt install poppler-utils` |

---

## 3. Module Structure

```
src/
└── dirty_app/
    ├── __init__.py
    ├── cli.py              # Click CLI entry point
    ├── api.py              # FastAPI application
    ├── pipeline.py         # Main conversion pipeline orchestrator
    ├── classifier.py       # PDF type detection (scanned vs digital)
    ├── extractor.py        # Digital PDF text extraction (PyMuPDF)
    ├── ocr.py              # OCR pipeline (pdf2image + pytesseract)
    ├── structurer.py       # Document structure detection
    ├── renderer.py         # Markdown/HTML output rendering
    ├── models.py           # Data models (Document, Page, Block, etc.)
    ├── errors.py           # GOV-004 structured error hierarchy
    └── logging_config.py   # GOV-006 structlog configuration
tests/
├── conftest.py
├── test_models.py
├── test_errors.py
├── test_classifier.py
├── test_extractor.py
├── test_ocr.py
├── test_structurer.py
├── test_renderer.py
├── test_pipeline.py
├── test_cli.py
├── test_api.py
├── test_api_expanded.py
├── test_edge_cases.py
├── generate_fixtures.py
└── fixtures/
    └── sample_digital.pdf
```

---

## 4. Data Models

```python
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

class BlockType(Enum):
    HEADING_1 = "h1"
    HEADING_2 = "h2"
    HEADING_3 = "h3"
    PARAGRAPH = "paragraph"
    LIST_ITEM = "list_item"
    TABLE = "table"
    IMAGE = "image"
    CODE_BLOCK = "code"

class PdfType(Enum):
    DIGITAL = "digital"
    SCANNED = "scanned"
    MIXED = "mixed"

@dataclass
class TextBlock:
    block_type: BlockType
    content: str
    confidence: float = 1.0  # OCR confidence (1.0 for digital)
    metadata: dict = field(default_factory=dict)

@dataclass
class Page:
    number: int
    blocks: list[TextBlock] = field(default_factory=list)
    images: list[str] = field(default_factory=list)  # extracted image paths

@dataclass
class Document:
    source_path: str
    pdf_type: PdfType
    pages: list[Page] = field(default_factory=list)
    title: Optional[str] = None
```

---

## 5. CLI Interface

```
Usage: dirty-app convert [OPTIONS] PDF_FILE

Options:
  -o, --output PATH       Output file path (default: <input>.md)
  -f, --format [md|html]  Output format (default: md)
  --images-dir PATH       Directory for extracted images (default: ./images)
  --dpi INTEGER           DPI for OCR rendering (default: 300)
  --no-images             Skip image extraction
  --verbose               Enable verbose logging
  --help                  Show this message
```

---

## 6. API Interface

```
POST /convert
  Content-Type: multipart/form-data
  Body: file=<pdf_file>
  Query params:
    format: "md" | "html" (default: "md")
    dpi: int (default: 300)
    extract_images: bool (default: true)

Response 200:
  Content-Type: application/json
  {
    "markdown": "# Document Title\n\n...",
    "images": ["base64_encoded_image_1", ...],
    "metadata": {
      "pages": 5,
      "pdf_type": "scanned",
      "processing_time_ms": 1234
    }
  }

Response 422: Validation error
Response 500: Processing error

GET /health
  Response 200: {"status": "ok"}
```

---

## 7. Structure Detection Heuristics

The structurer module uses these heuristics to classify text blocks:

| Pattern | Classification |
|:--------|:--------------|
| ALL CAPS line, short (<80 chars) | `HEADING_1` |
| Line followed by blank line, starts uppercase | `HEADING_2` |
| Line starting with `•`, `-`, `*`, or `1.` | `LIST_ITEM` |
| Text with consistent column spacing | `TABLE` |
| Multi-line continuous text | `PARAGRAPH` |
| Font size significantly larger (digital PDFs) | `HEADING_1` or `HEADING_2` |

> These are heuristics, not guarantees. Accuracy will vary by PDF quality.

---

## 8. Error Handling

| Error Case | Behavior |
|:-----------|:---------|
| PDF file not found | CLI exits with error code 1 + clear message |
| Tesseract not installed | CLI exits with install instructions |
| Poppler not installed | CLI exits with install instructions |
| Corrupt/unreadable PDF | Return partial result + warning log |
| OCR produces empty output | Return page with `[OCR_FAILED]` placeholder |
| API upload too large | 413 response (limit: 50MB) |

---

## 9. Change Log

| Date | Version | Change | Author |
|:-----|:--------|:-------|:-------|
| 2026-03-26 | 1.0.0 | Initial blueprint | Architect |
