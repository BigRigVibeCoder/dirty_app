"""Unit tests for Markdown/HTML renderer.

Refs: BLU-001 §1 Stage 4, GOV-002 §5
"""

import pytest

from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock
from dirty_app.renderer import _render_block, render_html, render_markdown


class TestRenderBlock:
    """Tests for _render_block() helper."""

    @pytest.mark.unit
    def test_heading1_prefix(self) -> None:
        """H1 blocks render with # prefix."""
        result = _render_block(BlockType.HEADING_1, "Title")
        assert result == "# Title"
        assert result.startswith("#")

    @pytest.mark.unit
    def test_heading2_prefix(self) -> None:
        """H2 blocks render with ## prefix."""
        result = _render_block(BlockType.HEADING_2, "Section")
        assert result == "## Section"
        assert result.startswith("##")

    @pytest.mark.unit
    def test_list_item_preserved(self) -> None:
        """List items preserve original bullet prefix."""
        result = _render_block(BlockType.LIST_ITEM, "- item one")
        assert result == "- item one"
        assert "-" in result

    @pytest.mark.unit
    def test_paragraph_unchanged(self) -> None:
        """Paragraphs render as plain text."""
        result = _render_block(BlockType.PARAGRAPH, "Just text.")
        assert result == "Just text."
        assert not result.startswith("#")

    @pytest.mark.unit
    def test_empty_content(self) -> None:
        """Empty content returns empty string."""
        result = _render_block(BlockType.PARAGRAPH, "")
        assert result == ""
        assert len(result) == 0


class TestRenderMarkdown:
    """Tests for render_markdown() function."""

    @pytest.mark.unit
    def test_renders_document(self) -> None:
        """Complete document renders as Markdown string."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(block_type=BlockType.HEADING_1, content="TITLE"),
                    TextBlock(block_type=BlockType.PARAGRAPH, content="body text"),
                ]),
            ],
            title="TITLE",
        )
        result = render_markdown(doc)
        assert "# TITLE" in result
        assert "body text" in result

    @pytest.mark.unit
    def test_empty_document(self) -> None:
        """Empty document produces minimal output."""
        doc = Document(source_path="/test.pdf", pdf_type=PdfType.DIGITAL)
        result = render_markdown(doc)
        assert isinstance(result, str)
        assert len(result) >= 1  # At least a newline


class TestRenderHtml:
    """Tests for render_html() function."""

    @pytest.mark.unit
    def test_produces_html_tags(self) -> None:
        """HTML output contains actual HTML tags."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(block_type=BlockType.HEADING_1, content="Title"),
                    TextBlock(block_type=BlockType.PARAGRAPH, content="body"),
                ]),
            ],
            title="Title",
        )
        result = render_html(doc)
        assert "<h1>" in result
        assert isinstance(result, str)
