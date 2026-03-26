"""Data models for the PDF-to-Markdown conversion pipeline.

Defines the core data structures used throughout the pipeline:
Document → Page → TextBlock, plus enums for classification.

REF: BLU-001 §4 (Data Models specification)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If blocks have wrong types        → check BlockType enum values
2. If OCR confidence is always 1.0   → check that OCR path sets confidence
3. If Document.title is always None  → check structurer.py heading detection
"""

from dataclasses import dataclass, field
from enum import Enum


class BlockType(Enum):
    """Classification of a text block's structural role in the document.

    DECISION: Using string values instead of auto() for human-readable
    serialization in logs and API responses.
    """

    HEADING_1 = "h1"
    HEADING_2 = "h2"
    HEADING_3 = "h3"
    PARAGRAPH = "paragraph"
    LIST_ITEM = "list_item"
    TABLE = "table"
    IMAGE = "image"
    CODE_BLOCK = "code"


class PdfType(Enum):
    """Classification of PDF extraction method required.

    DIGITAL: Text is selectable, extract directly via PyMuPDF.
    SCANNED: Pages are images, OCR required via Tesseract.
    MIXED: Some pages digital, some scanned.
    """

    DIGITAL = "digital"
    SCANNED = "scanned"
    MIXED = "mixed"


@dataclass
class TextBlock:
    """A single structural block of text within a page.

    PRECONDITION: block_type must be a valid BlockType enum member.
    PRECONDITION: confidence must be in range [0.0, 1.0].

    Args:
        block_type: Structural classification of this block.
        content: The text content of this block.
        confidence: OCR confidence score. 1.0 for digital text.
        metadata: Additional extraction metadata (font size, etc.).
    """

    block_type: BlockType
    content: str
    confidence: float = 1.0
    metadata: dict[str, str | int | float] = field(default_factory=dict)


@dataclass
class Page:
    """A single page extracted from the PDF.

    Args:
        number: 1-indexed page number.
        blocks: Ordered list of text blocks on this page.
        images: Paths to images extracted from this page.
    """

    number: int
    blocks: list[TextBlock] = field(default_factory=list)
    images: list[str] = field(default_factory=list)


@dataclass
class Document:
    """Complete document representation after extraction.

    This is the central data structure passed through the pipeline:
    Classifier → Extractor/OCR → Structurer → Renderer.

    Args:
        source_path: Absolute path to the original PDF file.
        pdf_type: Classification result from the classifier.
        pages: Ordered list of extracted pages.
        title: Document title detected by the structurer (if any).
    """

    source_path: str
    pdf_type: PdfType
    pages: list[Page] = field(default_factory=list)
    title: str | None = None
