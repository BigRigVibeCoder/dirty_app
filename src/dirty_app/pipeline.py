"""Pipeline orchestrator — coordinates the full PDF-to-Markdown conversion.

Wires together all pipeline stages: classify → extract/OCR → structure → render.
This is the main entry point for both CLI and API.

REF: BLU-001 §1 (System Architecture — Conversion Pipeline)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If conversion hangs       → check OCR DPI setting and PDF page count
2. If output is wrong format → check output_format parameter
3. If partial results        → check per-page error handling in extractor/OCR
"""

import time

import structlog

from dirty_app.classifier import classify
from dirty_app.extractor import extract
from dirty_app.models import Document, PdfType
from dirty_app.ocr import extract_ocr
from dirty_app.renderer import render_html, render_markdown
from dirty_app.structurer import detect_structure

logger = structlog.get_logger()


def convert(
    pdf_path: str,
    output_format: str = "md",
    dpi: int = 300,
) -> tuple[str, Document]:
    """Convert a PDF file to Markdown or HTML.

    Orchestrates the full pipeline:
    1. Classify PDF type (digital/scanned/mixed)
    2. Extract text (PyMuPDF for digital, Tesseract for scanned)
    3. Detect document structure (headings, lists, paragraphs)
    4. Render output (Markdown or HTML)

    Args:
        pdf_path: Path to the input PDF file.
        output_format: Output format — "md" or "html".
        dpi: DPI for OCR rendering (only used for scanned PDFs).

    Returns:
        Tuple of (rendered_output_string, Document).

    Raises:
        PdfProcessingError: If any pipeline stage fails.
        ValueError: If output_format is not 'md' or 'html'.
    """
    if output_format not in ("md", "html"):
        msg = f"Invalid output format: {output_format!r}. Must be 'md' or 'html'."
        raise ValueError(msg)

    start_time = time.perf_counter()

    logger.info("pipeline.started", pdf_path=pdf_path, output_format=output_format)

    # Stage 1: Classify
    pdf_type = classify(pdf_path)
    logger.info("pipeline.classified", pdf_type=pdf_type.value)

    # Stage 2: Extract text
    document = _extract_by_type(pdf_path, pdf_type, dpi)

    # Stage 3: Detect structure
    document = detect_structure(document)

    # Stage 4: Render output
    output = render_html(document) if output_format == "html" else render_markdown(document)

    elapsed_ms = (time.perf_counter() - start_time) * 1000

    logger.info(
        "pipeline.complete",
        pdf_path=pdf_path,
        pdf_type=pdf_type.value,
        pages=len(document.pages),
        output_chars=len(output),
        elapsed_ms=round(elapsed_ms, 1),
    )

    return output, document


def _extract_by_type(
    pdf_path: str,
    pdf_type: PdfType,
    dpi: int,
) -> Document:
    """Route extraction to the correct handler based on PDF type.

    DECISION: For MIXED PDFs, we use digital extraction as the primary path
    and fall back to OCR only if digital extraction yields empty pages.
    This is faster and produces higher quality output than running OCR on
    pages that already have selectable text.

    Args:
        pdf_path: Path to the PDF file.
        pdf_type: Classification result.
        dpi: DPI for OCR rendering.

    Returns:
        Document with extracted text.
    """
    if pdf_type == PdfType.DIGITAL:
        return extract(pdf_path)

    if pdf_type == PdfType.SCANNED:
        return extract_ocr(pdf_path, dpi=dpi)

    # MIXED: Use digital extraction, then OCR any empty pages
    document = extract(pdf_path)
    ocr_document = extract_ocr(pdf_path, dpi=dpi)

    for i, page in enumerate(document.pages):
        if not page.blocks and i < len(ocr_document.pages):
            # Digital extraction got nothing — use OCR result
            page.blocks = ocr_document.pages[i].blocks

    document.pdf_type = PdfType.MIXED
    return document
