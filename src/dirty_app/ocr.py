"""OCR pipeline for scanned PDFs.

Converts PDF pages to images using pdf2image (poppler), then runs
Tesseract OCR on each image to extract text content.

REF: BLU-001 §1 Stage 2b (OCR Path)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If OCR returns empty text    → check Tesseract installation, DPI setting
2. If images fail to render     → check poppler-utils installation
3. If confidence is always 0    → check pytesseract.image_to_data parsing
"""

import shutil

import structlog

from dirty_app.errors import DependencyMissingError, PdfProcessingError
from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock

logger = structlog.get_logger()

# Default DPI for rendering PDF pages as images for OCR.
# Higher = better OCR accuracy but slower and more memory.
# DECISION: 300 DPI is the sweet spot recommended by Tesseract docs.
DEFAULT_DPI = 300


def check_dependencies() -> None:
    """Verify that Tesseract and poppler are installed.

    Raises:
        DependencyMissingError: If either dependency is missing.
    """
    if shutil.which("tesseract") is None:
        raise DependencyMissingError(
            dependency="Tesseract OCR",
            install_command="sudo apt install tesseract-ocr",
        )

    if shutil.which("pdftoppm") is None:
        raise DependencyMissingError(
            dependency="poppler-utils",
            install_command="sudo apt install poppler-utils",
        )


def extract_ocr(pdf_path: str, dpi: int = DEFAULT_DPI) -> Document:
    """Extract text from a scanned PDF using OCR.

    Pipeline: PDF → images (pdf2image/poppler) → OCR text (Tesseract).

    Args:
        pdf_path: Path to the scanned PDF file.
        dpi: Resolution for rendering pages as images.

    Returns:
        Document with OCR-extracted text blocks and confidence scores.

    Raises:
        DependencyMissingError: If Tesseract or poppler is not installed.
        PdfProcessingError: If PDF rendering or OCR fails.
    """
    check_dependencies()

    try:
        import pytesseract  # type: ignore[import-untyped]
        from pdf2image import convert_from_path
    except ImportError as exc:
        raise PdfProcessingError(
            f"Required library not installed: {exc}",
            source_path=pdf_path,
        ) from exc

    # Render PDF pages as images
    try:
        images = convert_from_path(pdf_path, dpi=dpi)
    except Exception as exc:
        raise PdfProcessingError(
            f"Failed to render PDF pages: {exc}",
            source_path=pdf_path,
        ) from exc

    document = Document(source_path=pdf_path, pdf_type=PdfType.SCANNED)

    for page_num, image in enumerate(images, start=1):
        page = Page(number=page_num)

        # Run OCR with detailed output for confidence scores
        try:
            ocr_data = pytesseract.image_to_data(
                image,
                output_type=pytesseract.Output.DICT,
            )
        except Exception as exc:
            logger.warning(
                "ocr.page_failed",
                page=page_num,
                error=str(exc),
            )
            page.blocks.append(
                TextBlock(
                    block_type=BlockType.PARAGRAPH,
                    content="[OCR_FAILED]",
                    confidence=0.0,
                )
            )
            document.pages.append(page)
            continue

        blocks = _parse_ocr_data(ocr_data)
        page.blocks = blocks

        avg_confidence = _calculate_avg_confidence(blocks)
        logger.debug(
            "ocr.page_done",
            page=page_num,
            block_count=len(blocks),
            avg_confidence=round(avg_confidence, 2),
        )

        document.pages.append(page)

    logger.info(
        "ocr.complete",
        pdf_path=pdf_path,
        pages=len(document.pages),
        total_blocks=sum(len(p.blocks) for p in document.pages),
    )

    return document


def _parse_ocr_data(ocr_data: dict[str, list[str | int]]) -> list[TextBlock]:
    """Parse Tesseract OCR output into TextBlock objects.

    Groups words by block number and calculates per-block confidence.

    Args:
        ocr_data: Dictionary output from pytesseract.image_to_data.

    Returns:
        List of TextBlock objects with OCR content and confidence.
    """
    block_texts: dict[int, list[str]] = {}
    block_confidences: dict[int, list[float]] = {}

    num_entries = len(ocr_data.get("text", []))
    for i in range(num_entries):
        text = str(ocr_data["text"][i]).strip()
        conf = float(ocr_data["conf"][i])
        block_num = int(ocr_data["block_num"][i])

        # Tesseract returns -1 conf for empty entries
        if conf < 0 or not text:
            continue

        if block_num not in block_texts:
            block_texts[block_num] = []
            block_confidences[block_num] = []

        block_texts[block_num].append(text)
        block_confidences[block_num].append(conf)

    blocks: list[TextBlock] = []
    for block_num in sorted(block_texts.keys()):
        content = " ".join(block_texts[block_num]).strip()
        if not content:
            continue

        confidences = block_confidences[block_num]
        avg_conf = sum(confidences) / len(confidences) / 100.0

        blocks.append(
            TextBlock(
                block_type=BlockType.PARAGRAPH,
                content=content,
                confidence=round(avg_conf, 3),
            )
        )

    return blocks


def _calculate_avg_confidence(blocks: list[TextBlock]) -> float:
    """Calculate average OCR confidence across all blocks.

    Args:
        blocks: List of TextBlock objects.

    Returns:
        Average confidence as a float [0.0, 1.0]. Returns 0.0 if no blocks.
    """
    if not blocks:
        return 0.0
    return sum(b.confidence for b in blocks) / len(blocks)
