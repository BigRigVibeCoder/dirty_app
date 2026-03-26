"""Unit tests for structure detection.

Refs: BLU-001 §7, GOV-002 §5
"""

import pytest

from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock
from dirty_app.structurer import _classify_block, _is_list_item, detect_structure


class TestClassifyBlock:
    """Tests for _classify_block() internal function."""

    @pytest.mark.unit
    def test_all_caps_is_heading1(self) -> None:
        """ALL CAPS short text is classified as HEADING_1."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="INTRODUCTION")
        result = _classify_block(block)
        assert result == BlockType.HEADING_1
        assert result != BlockType.PARAGRAPH

    @pytest.mark.unit
    def test_large_font_is_heading1(self) -> None:
        """Text with font_size >= 18 is HEADING_1."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="Big Title",
            metadata={"font_size": 20.0},
        )
        result = _classify_block(block)
        assert result == BlockType.HEADING_1
        assert result != BlockType.HEADING_2

    @pytest.mark.unit
    def test_medium_font_is_heading2(self) -> None:
        """Text with font_size 14-17 is HEADING_2."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="Section Title",
            metadata={"font_size": 16.0},
        )
        result = _classify_block(block)
        assert result == BlockType.HEADING_2
        assert result != BlockType.HEADING_1

    @pytest.mark.unit
    def test_bullet_is_list_item(self) -> None:
        """Text starting with bullet is LIST_ITEM."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="- first item")
        result = _classify_block(block)
        assert result == BlockType.LIST_ITEM
        assert result != BlockType.PARAGRAPH

    @pytest.mark.unit
    def test_numbered_is_list_item(self) -> None:
        """Text starting with number prefix is LIST_ITEM."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="1. numbered item")
        result = _classify_block(block)
        assert result == BlockType.LIST_ITEM
        assert result != BlockType.PARAGRAPH

    @pytest.mark.unit
    def test_long_text_is_paragraph(self) -> None:
        """Long text without heading indicators stays PARAGRAPH."""
        long_text = "This is a regular paragraph of text that is long enough to not be confused with a heading. " * 3
        block = TextBlock(block_type=BlockType.PARAGRAPH, content=long_text)
        result = _classify_block(block)
        assert result == BlockType.PARAGRAPH
        assert result != BlockType.HEADING_1


class TestIsListItem:
    """Tests for _is_list_item() helper."""

    @pytest.mark.unit
    def test_dash_prefix(self) -> None:
        """Dash-prefixed text is a list item."""
        assert _is_list_item("- item")
        assert not _is_list_item("regular text")

    @pytest.mark.unit
    def test_bullet_prefix(self) -> None:
        """Bullet-prefixed text is a list item."""
        assert _is_list_item("• item")
        assert _is_list_item("* item")


class TestDetectStructure:
    """Tests for detect_structure() main function."""

    @pytest.mark.unit
    def test_sets_title_from_first_h1(self) -> None:
        """Document title is set from the first H1 heading."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(block_type=BlockType.PARAGRAPH, content="DOCUMENT TITLE"),
                    TextBlock(block_type=BlockType.PARAGRAPH, content="some paragraph"),
                ]),
            ],
        )
        result = detect_structure(doc)
        assert result.title == "DOCUMENT TITLE"
        assert result.pages[0].blocks[0].block_type == BlockType.HEADING_1

    @pytest.mark.unit
    def test_no_title_when_no_h1(self) -> None:
        """Document title is None when no H1 exists."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(
                        block_type=BlockType.PARAGRAPH,
                        content="just a regular paragraph that is long enough to not be a heading at all.",
                    ),
                ]),
            ],
        )
        result = detect_structure(doc)
        assert result.title is None
        assert result.pages[0].blocks[0].block_type == BlockType.PARAGRAPH
