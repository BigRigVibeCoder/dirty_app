"""Output renderer — converts Document tree to Markdown or HTML.

Takes a structured Document and renders it as Markdown text,
with optional HTML conversion using the markdown library.

REF: BLU-001 §1 Stage 4 (Output Rendering)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If output is empty         → check that Document has pages/blocks
2. If headings not rendered   → check _render_block heading cases
3. If HTML output malformed   → check markdown library conversion
"""

import structlog

from dirty_app.models import BlockType, Document

logger = structlog.get_logger()


def render_markdown(document: Document) -> str:
    """Render a Document as Markdown text.

    Iterates through all pages and blocks, converting each block
    to its Markdown representation based on block_type.

    Args:
        document: Document with classified text blocks.

    Returns:
        Complete Markdown string.
    """
    parts: list[str] = []

    # Add title if available
    if document.title:
        parts.append(f"# {document.title}")
        parts.append("")

    for page in document.pages:
        for block in page.blocks:
            rendered = _render_block(block.block_type, block.content)
            if rendered:
                parts.append(rendered)
                parts.append("")  # Blank line between blocks

    result = "\n".join(parts).strip() + "\n"

    logger.info(
        "renderer.markdown_complete",
        pages=len(document.pages),
        output_chars=len(result),
    )

    return result


def render_html(document: Document) -> str:
    """Render a Document as HTML by converting Markdown output.

    First renders to Markdown, then converts to HTML using the
    markdown library with common extensions.

    Args:
        document: Document with classified text blocks.

    Returns:
        HTML string.
    """
    import markdown as md_lib

    markdown_text = render_markdown(document)
    html: str = md_lib.markdown(
        markdown_text,
        extensions=["tables", "fenced_code"],
    )

    logger.info(
        "renderer.html_complete",
        output_chars=len(html),
    )

    return html


def _render_block(block_type: BlockType, content: str) -> str:
    """Render a single block as Markdown.

    Args:
        block_type: The structural type of this block.
        content: The text content to render.

    Returns:
        Markdown-formatted string for this block.
    """
    content = content.strip()
    if not content:
        return ""

    if block_type == BlockType.HEADING_1:
        return f"# {content}"

    if block_type == BlockType.HEADING_2:
        return f"## {content}"

    if block_type == BlockType.HEADING_3:
        return f"### {content}"

    if block_type == BlockType.LIST_ITEM:
        # Preserve original bullet/number if present, otherwise add dash
        if content.startswith(("-", "•", "*")) or content[0].isdigit():
            return content
        return f"- {content}"

    if block_type == BlockType.CODE_BLOCK:
        return f"```\n{content}\n```"

    if block_type == BlockType.IMAGE:
        return f"![image]({content})"

    if block_type == BlockType.TABLE:
        # Tables pass through as-is — they're already text
        return content

    # Default: paragraph
    return content
