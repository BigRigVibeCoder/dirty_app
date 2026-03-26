"""Unit tests for data models.

Refs: BLU-001 §4, GOV-002 §5
"""

import pytest

from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock


class TestBlockType:
    """Tests for BlockType enum."""

    @pytest.mark.unit
    def test_heading_values(self) -> None:
        """Verify heading enum string values match spec."""
        assert BlockType.HEADING_1.value == "h1"
        assert BlockType.HEADING_2.value == "h2"
        assert BlockType.HEADING_3.value == "h3"

    @pytest.mark.unit
    def test_all_members_exist(self) -> None:
        """Verify all expected block types are defined."""
        expected = {"h1", "h2", "h3", "paragraph", "list_item", "table", "image", "code"}
        actual = {bt.value for bt in BlockType}
        assert actual == expected
        assert len(BlockType) == 8


class TestPdfType:
    """Tests for PdfType enum."""

    @pytest.mark.unit
    def test_all_types(self) -> None:
        """Verify all PDF classification types exist."""
        assert PdfType.DIGITAL.value == "digital"
        assert PdfType.SCANNED.value == "scanned"
        assert PdfType.MIXED.value == "mixed"


class TestTextBlock:
    """Tests for TextBlock dataclass."""

    @pytest.mark.unit
    def test_default_confidence(self) -> None:
        """Digital text blocks default to confidence 1.0."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="test")
        assert block.confidence == 1.0
        assert block.metadata == {}

    @pytest.mark.unit
    def test_custom_confidence(self) -> None:
        """OCR blocks can have custom confidence values."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="ocr text",
            confidence=0.85,
        )
        assert block.confidence == 0.85
        assert block.content == "ocr text"


class TestPage:
    """Tests for Page dataclass."""

    @pytest.mark.unit
    def test_empty_page(self) -> None:
        """New pages start with empty blocks and images."""
        page = Page(number=1)
        assert page.number == 1
        assert page.blocks == []
        assert page.images == []

    @pytest.mark.unit
    def test_page_with_blocks(self) -> None:
        """Pages can hold multiple text blocks."""
        blocks = [
            TextBlock(block_type=BlockType.HEADING_1, content="Title"),
            TextBlock(block_type=BlockType.PARAGRAPH, content="Body"),
        ]
        page = Page(number=1, blocks=blocks)
        assert len(page.blocks) == 2
        assert page.blocks[0].block_type == BlockType.HEADING_1


class TestDocument:
    """Tests for Document dataclass."""

    @pytest.mark.unit
    def test_empty_document(self) -> None:
        """New documents start with no pages and no title."""
        doc = Document(source_path="/test.pdf", pdf_type=PdfType.DIGITAL)
        assert doc.source_path == "/test.pdf"
        assert doc.pdf_type == PdfType.DIGITAL
        assert doc.pages == []
        assert doc.title is None

    @pytest.mark.unit
    def test_document_with_pages(self) -> None:
        """Documents can hold pages with blocks."""
        page = Page(number=1, blocks=[
            TextBlock(block_type=BlockType.PARAGRAPH, content="Hello"),
        ])
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.SCANNED,
            pages=[page],
            title="Test Doc",
        )
        assert len(doc.pages) == 1
        assert doc.title == "Test Doc"
