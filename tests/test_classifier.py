"""Unit tests for PDF classifier.

Refs: BLU-001 §1 Stage 1, GOV-002 §5
"""

from pathlib import Path

import pytest

from dirty_app.classifier import classify
from dirty_app.errors import PdfProcessingError
from dirty_app.models import PdfType


class TestClassifier:
    """Tests for classify() function."""

    @pytest.mark.unit
    def test_digital_pdf(self, fixtures_dir: Path) -> None:
        """Digital PDF with selectable text is classified as DIGITAL."""
        result = classify(str(fixtures_dir / "sample_digital.pdf"))
        assert result == PdfType.DIGITAL
        assert isinstance(result, PdfType)

    @pytest.mark.unit
    def test_nonexistent_file_raises(self) -> None:
        """Non-existent PDF raises PdfProcessingError."""
        with pytest.raises(PdfProcessingError) as exc_info:
            classify("/nonexistent/file.pdf")
        assert "Cannot open PDF" in str(exc_info.value)
        assert exc_info.value.source_path == "/nonexistent/file.pdf"

    @pytest.mark.unit
    def test_returns_pdf_type_enum(self, fixtures_dir: Path) -> None:
        """Classifier always returns a PdfType enum member."""
        result = classify(str(fixtures_dir / "sample_digital.pdf"))
        assert result in (PdfType.DIGITAL, PdfType.SCANNED, PdfType.MIXED)
        assert hasattr(result, "value")
