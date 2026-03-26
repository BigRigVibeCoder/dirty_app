"""PDF type classifier — determines if a PDF is digital, scanned, or mixed.

Examines each page to determine whether text is selectable (digital) or
the page is a rendered image requiring OCR (scanned). Uses PyMuPDF to
check for extractable text content.

REF: BLU-001 §1 Stage 1 (PDF Classifier)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If all PDFs classified as SCANNED  → check fitz.open() and text extraction
2. If MIXED classification wrong      → check TEXT_THRESHOLD_CHARS constant
3. If crypto/DRM PDFs crash           → check error handling in classify()
"""

import structlog

from dirty_app.errors import PdfProcessingError
from dirty_app.models import PdfType

logger = structlog.get_logger()

# Minimum characters on a page to consider it "digital" (has selectable text).
# Pages with fewer chars than this are treated as scanned/image-only.
# DECISION: 10 chars chosen to filter out page numbers and watermarks
# that appear as selectable text on otherwise scanned pages.
TEXT_THRESHOLD_CHARS = 10


def classify(pdf_path: str) -> PdfType:
    """Classify a PDF as digital, scanned, or mixed.

    Opens the PDF and checks each page for extractable text content.
    Pages with more than TEXT_THRESHOLD_CHARS of text are considered digital.

    Args:
        pdf_path: Absolute or relative path to the PDF file.

    Returns:
        PdfType indicating the extraction method needed.

    Raises:
        PdfProcessingError: If the PDF cannot be opened or read.
    """
    # Late import to avoid crash if PyMuPDF is missing at module load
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
            f"Cannot open PDF: {exc}",
            source_path=pdf_path,
        ) from exc

    total_pages = len(doc)
    if total_pages == 0:
        doc.close()
        raise PdfProcessingError("PDF has zero pages", source_path=pdf_path)

    digital_count = 0
    scanned_count = 0

    for page in doc:
        text = page.get_text("text").strip()
        if len(text) > TEXT_THRESHOLD_CHARS:
            digital_count += 1
        else:
            scanned_count += 1

    doc.close()

    logger.debug(
        "classifier.result",
        pdf_path=pdf_path,
        total_pages=total_pages,
        digital_pages=digital_count,
        scanned_pages=scanned_count,
    )

    if scanned_count == 0:
        return PdfType.DIGITAL
    if digital_count == 0:
        return PdfType.SCANNED
    return PdfType.MIXED
