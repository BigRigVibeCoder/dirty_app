"""Document structure detection using text heuristics.

Analyzes raw text blocks and reclassifies them as headings, lists,
tables, or paragraphs based on formatting patterns and font metadata.

REF: BLU-001 §7 (Structure Detection Heuristics)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If headings not detected      → check font_size threshold or ALL CAPS logic
2. If lists misclassified        → check LIST_PREFIXES pattern
3. If everything is PARAGRAPH    → structurer might not have been called
"""

import re

import structlog

from dirty_app.models import BlockType, Document, TextBlock

logger = structlog.get_logger()

# Patterns that indicate list items
# REF: BLU-001 §7 (line starting with bullet/number prefixes)
LIST_PREFIXES = re.compile(
    r"^\s*(?:[-•*]|\d+[.)]\s)",
)

# Font size above which text is considered a heading candidate (digital PDFs)
# DECISION: 14pt chosen because most body text is 10-12pt. Headings are
# typically 14pt+ in standard document formatting.
HEADING_FONT_SIZE_MIN = 14.0

# Maximum length for a line to be considered a heading
# DECISION: 120 chars. Headings are short; paragraphs are long.
HEADING_MAX_LENGTH = 120


def detect_structure(document: Document) -> Document:
    """Analyze and reclassify text blocks based on structural patterns.

    Mutates the document in-place by updating block_type on each TextBlock.
    Also sets Document.title to the first H1 heading found.

    Args:
        document: Document with PARAGRAPH-typed blocks from extraction.

    Returns:
        The same Document with refined block type classifications.
    """
    for page in document.pages:
        for block in page.blocks:
            block.block_type = _classify_block(block)

    # Set document title from first H1
    document.title = _find_title(document)

    heading_count = sum(
        1
        for page in document.pages
        for block in page.blocks
        if block.block_type in (BlockType.HEADING_1, BlockType.HEADING_2, BlockType.HEADING_3)
    )

    logger.info(
        "structurer.complete",
        pages=len(document.pages),
        headings_found=heading_count,
        title=document.title,
    )

    return document


def _classify_block(block: TextBlock) -> BlockType:
    """Classify a single text block based on content and metadata.

    Applies heuristics in priority order:
    1. List detection (bullet/number prefixes)
    2. Heading detection (ALL CAPS or large font size)
    3. Default to paragraph

    Args:
        block: TextBlock to classify.

    Returns:
        The detected BlockType.
    """
    content = block.content.strip()
    if not content:
        return BlockType.PARAGRAPH

    # Check for list items first — they're the most distinct pattern
    if _is_list_item(content):
        return BlockType.LIST_ITEM

    # Check for headings
    heading_type = _detect_heading(block)
    if heading_type is not None:
        return heading_type

    return BlockType.PARAGRAPH


def _is_list_item(content: str) -> bool:
    """Check if content starts with a list prefix pattern.

    Args:
        content: Text content to check.

    Returns:
        True if the content matches a list item pattern.
    """
    return bool(LIST_PREFIXES.match(content))


def _detect_heading(block: TextBlock) -> BlockType | None:
    """Detect if a block is a heading based on font size or ALL CAPS.

    Heuristics from BLU-001 §7:
    - ALL CAPS line, short (<80 chars) → HEADING_1
    - Large font size (>14pt) → HEADING_1 or HEADING_2
    - Short line followed by content → HEADING_2

    Args:
        block: TextBlock with content and metadata.

    Returns:
        BlockType.HEADING_1, HEADING_2, or None if not a heading.
    """
    content = block.content.strip()

    # Too long to be a heading
    if len(content) > HEADING_MAX_LENGTH:
        return None

    # Multi-line blocks are unlikely headings
    if "\n" in content:
        return None

    # ALL CAPS detection — strong heading signal
    # DECISION: Also check that content has actual letters (not just numbers/symbols)
    has_letters = any(c.isalpha() for c in content)
    if has_letters and content.isupper() and len(content) < 80:
        return BlockType.HEADING_1

    # Font size detection (digital PDFs only — metadata has font_size)
    font_size = block.metadata.get("font_size", 0.0)
    if isinstance(font_size, (int, float)) and font_size >= HEADING_FONT_SIZE_MIN:
        if font_size >= 18.0:
            return BlockType.HEADING_1
        return BlockType.HEADING_2

    # Short standalone text can be HEADING_3
    # Only if it looks title-case-ish (starts with uppercase, no trailing period)
    if len(content) < 60 and has_letters and content[0].isupper() and not content.endswith("."):
        return BlockType.HEADING_3

    return None


def _find_title(document: Document) -> str | None:
    """Find the document title from the first H1 heading.

    Args:
        document: Document with classified blocks.

    Returns:
        Title string or None if no H1 heading found.
    """
    for page in document.pages:
        for block in page.blocks:
            if block.block_type == BlockType.HEADING_1:
                return block.content.strip()
    return None
