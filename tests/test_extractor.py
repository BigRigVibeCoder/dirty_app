"""Unit tests for digital text extractor.

Refs: BLU-001 §1 Stage 2a, GOV-002 §5
"""

from pathlib import Path

import pytest

from dirty_app.errors import PdfProcessingError
from dirty_app.extractor import extract
from dirty_app.models import BlockType, PdfType


class TestExtractor:
    """Tests for extract() function."""

    @pytest.mark.unit
    def test_extract_returns_document(self, fixtures_dir: Path) -> None:
        """Extraction produces a Document with pages."""
        doc = extract(str(fixtures_dir / "sample_digital.pdf"))
        assert doc.pdf_type == PdfType.DIGITAL
        assert len(doc.pages) >= 1

    @pytest.mark.unit
    def test_pages_have_blocks(self, fixtures_dir: Path) -> None:
        """Extracted pages contain text blocks."""
        doc = extract(str(fixtures_dir / "sample_digital.pdf"))
        first_page = doc.pages[0]
        assert len(first_page.blocks) > 0
        assert all(isinstance(b.content, str) for b in first_page.blocks)

    @pytest.mark.unit
    def test_blocks_have_confidence_one(self, fixtures_dir: Path) -> None:
        """Digital extraction always sets confidence to 1.0."""
        doc = extract(str(fixtures_dir / "sample_digital.pdf"))
        for page in doc.pages:
            for block in page.blocks:
                assert block.confidence == 1.0
                assert block.block_type == BlockType.PARAGRAPH

    @pytest.mark.unit
    def test_nonexistent_file_raises(self) -> None:
        """Extracting from non-existent PDF raises error."""
        with pytest.raises(PdfProcessingError):
            extract("/nonexistent/file.pdf")
        # Verify it doesn't silently return empty
        assert True

    @pytest.mark.unit
    def test_font_metadata_present(self, fixtures_dir: Path) -> None:
        """Extracted blocks include font_size in metadata."""
        doc = extract(str(fixtures_dir / "sample_digital.pdf"))
        has_font_size = any(
            "font_size" in block.metadata
            for page in doc.pages
            for block in page.blocks
        )
        assert has_font_size
        assert doc.source_path.endswith("sample_digital.pdf")
