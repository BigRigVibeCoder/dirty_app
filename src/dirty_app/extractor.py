"""Digital PDF text extractor using PyMuPDF.

Extracts text and font metadata from digitally-created PDFs where text
is selectable. This is the fast path — no OCR needed.

REF: BLU-001 §1 Stage 2a (Digital Text Extraction)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If text is garbled       → check PDF encoding, try different extraction flags
2. If font sizes wrong      → check span["size"] extraction in _extract_blocks
3. If pages are empty       → check that PDF is actually digital (classifier)
"""

from typing import Any

import structlog

from dirty_app.errors import PdfProcessingError
from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock

logger = structlog.get_logger()

# Font size threshold: text larger than this is considered a heading candidate.
# The structurer module makes the final heading/paragraph decision.
HEADING_FONT_SIZE_THRESHOLD = 14.0


def extract(pdf_path: str) -> Document:
    """Extract text and metadata from a digital PDF.

    Uses PyMuPDF to extract text spans with font information from each page.
    Text blocks are initially classified as PARAGRAPH — the structurer
    module refines classification later.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        Document with pages and text blocks populated.

    Raises:
        PdfProcessingError: If extraction fails.
    """
    try:
        import fitz  # type: ignore[import-untyped]
    except ImportError as exc:
        raise PdfProcessingError(
            "PyMuPDF (fitz) is not installed",
            source_path=pdf_path,
        ) from exc

    try:
        doc = fitz.open(pdf_path)
    except Exception as exc:
        raise PdfProcessingError(
            f"Cannot open PDF for extraction: {exc}",
            source_path=pdf_path,
        ) from exc

    document = Document(source_path=pdf_path, pdf_type=PdfType.DIGITAL)

    for page_num, fitz_page in enumerate(doc, start=1):
        page = Page(number=page_num)
        blocks = _extract_page_blocks(fitz_page)
        page.blocks = blocks

        logger.debug(
            "extractor.page_done",
            page=page_num,
            block_count=len(blocks),
        )
        document.pages.append(page)

    doc.close()

    logger.info(
        "extractor.complete",
        pdf_path=pdf_path,
        pages=len(document.pages),
        total_blocks=sum(len(p.blocks) for p in document.pages),
    )

    return document


def _extract_page_blocks(fitz_page: Any) -> list[TextBlock]:
    """Extract text blocks from a single PyMuPDF page.

    Groups text by blocks and extracts font size metadata for
    downstream structure detection.

    Args:
        fitz_page: A PyMuPDF page object.

    Returns:
        List of TextBlock objects with content and font metadata.
    """
    blocks: list[TextBlock] = []
    text_dict = fitz_page.get_text("dict", flags=11)

    for block in text_dict.get("blocks", []):
        # Skip image blocks — we handle those separately
        if block.get("type") != 0:
            continue

        lines_text: list[str] = []
        max_font_size = 0.0

        for line in block.get("lines", []):
            line_text_parts: list[str] = []
            for span in line.get("spans", []):
                text = span.get("text", "").strip()
                if text:
                    line_text_parts.append(text)
                    font_size = span.get("size", 12.0)
                    if font_size > max_font_size:
                        max_font_size = font_size

            line_text = " ".join(line_text_parts)
            if line_text:
                lines_text.append(line_text)

        content = "\n".join(lines_text).strip()
        if not content:
            continue

        blocks.append(
            TextBlock(
                block_type=BlockType.PARAGRAPH,
                content=content,
                confidence=1.0,
                metadata={"font_size": max_font_size},
            )
        )

    return blocks
