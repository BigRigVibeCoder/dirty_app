"""Integration tests for the conversion pipeline.

Tests the full pipeline from PDF to output, validating that
all stages work together correctly.

Refs: BLU-001 §1, GOV-002 §9 (Integration Tests)
"""

from pathlib import Path

import pytest

from dirty_app.errors import PdfProcessingError
from dirty_app.pipeline import convert


class TestPipeline:
    """Integration tests for convert() pipeline."""

    @pytest.mark.integration
    def test_digital_pdf_to_markdown(self, fixtures_dir: Path) -> None:
        """Full pipeline converts a digital PDF to Markdown."""
        result_text, document = convert(
            pdf_path=str(fixtures_dir / "sample_digital.pdf"),
            output_format="md",
        )
        assert len(result_text) > 0
        assert len(document.pages) >= 1

    @pytest.mark.integration
    def test_digital_pdf_to_html(self, fixtures_dir: Path) -> None:
        """Full pipeline converts a digital PDF to HTML."""
        result_text, document = convert(
            pdf_path=str(fixtures_dir / "sample_digital.pdf"),
            output_format="html",
        )
        assert "<" in result_text  # Contains HTML tags
        assert document.pdf_type.value == "digital"

    @pytest.mark.integration
    def test_invalid_format_raises(self, fixtures_dir: Path) -> None:
        """Invalid output format raises ValueError."""
        with pytest.raises(ValueError, match="Invalid output format"):
            convert(
                pdf_path=str(fixtures_dir / "sample_digital.pdf"),
                output_format="docx",
            )
        # Also verify it doesn't accept empty string
        with pytest.raises(ValueError):
            convert(
                pdf_path=str(fixtures_dir / "sample_digital.pdf"),
                output_format="",
            )

    @pytest.mark.integration
    def test_nonexistent_pdf_raises(self) -> None:
        """Non-existent PDF raises PdfProcessingError."""
        with pytest.raises(PdfProcessingError):
            convert(pdf_path="/nonexistent/test.pdf")
        assert True  # Confirms we get here after the exception
