"""Unit tests for OCR pipeline.

Tests OCR dependency checking and data parsing using mocks
(we don't require a scanned PDF fixture for unit tests).

Refs: BLU-001 §1 Stage 2b, GOV-002 §5
"""

from unittest.mock import patch

import pytest

from dirty_app.errors import DependencyMissingError
from dirty_app.models import BlockType, TextBlock
from dirty_app.ocr import (
    _calculate_avg_confidence,
    _parse_ocr_data,
    check_dependencies,
)


class TestCheckDependencies:
    """Tests for check_dependencies() function."""

    @pytest.mark.unit
    def test_passes_when_installed(self) -> None:
        """No exception when both tesseract and pdftoppm are available."""
        with patch("shutil.which", return_value="/usr/bin/tesseract"):
            # Should not raise
            check_dependencies()
        assert True  # Reached here without exception

    @pytest.mark.unit
    def test_raises_when_tesseract_missing(self) -> None:
        """Raises DependencyMissingError when tesseract is not found."""
        with patch("shutil.which", side_effect=lambda cmd: None if cmd == "tesseract" else "/usr/bin/pdftoppm"):
            with pytest.raises(DependencyMissingError) as exc_info:
                check_dependencies()
            assert "Tesseract" in str(exc_info.value)
            assert "apt install" in exc_info.value.install_command

    @pytest.mark.unit
    def test_raises_when_poppler_missing(self) -> None:
        """Raises DependencyMissingError when pdftoppm is not found."""
        with patch("shutil.which", side_effect=lambda cmd: "/usr/bin/tesseract" if cmd == "tesseract" else None):
            with pytest.raises(DependencyMissingError) as exc_info:
                check_dependencies()
            assert "poppler" in str(exc_info.value)
            assert "apt install" in exc_info.value.install_command


class TestParseOcrData:
    """Tests for _parse_ocr_data() internal function."""

    @pytest.mark.unit
    def test_parses_valid_data(self) -> None:
        """Valid OCR data produces text blocks."""
        ocr_data = {
            "text": ["Hello", "World", "", "Next block"],
            "conf": [95.0, 90.0, -1.0, 88.0],
            "block_num": [1, 1, 2, 3],
        }
        blocks = _parse_ocr_data(ocr_data)
        assert len(blocks) >= 1
        assert all(isinstance(b, TextBlock) for b in blocks)

    @pytest.mark.unit
    def test_empty_data_returns_empty(self) -> None:
        """Empty OCR data returns no blocks."""
        ocr_data: dict[str, list[str | int]] = {
            "text": [],
            "conf": [],
            "block_num": [],
        }
        blocks = _parse_ocr_data(ocr_data)
        assert blocks == []
        assert len(blocks) == 0

    @pytest.mark.unit
    def test_groups_by_block_number(self) -> None:
        """Words with same block_num are grouped into one TextBlock."""
        ocr_data = {
            "text": ["Hello", "World"],
            "conf": [95.0, 90.0],
            "block_num": [1, 1],
        }
        blocks = _parse_ocr_data(ocr_data)
        assert len(blocks) == 1
        assert "Hello" in blocks[0].content
        assert "World" in blocks[0].content

    @pytest.mark.unit
    def test_confidence_normalized(self) -> None:
        """Confidence is normalized from 0-100 to 0.0-1.0."""
        ocr_data = {
            "text": ["test"],
            "conf": [80.0],
            "block_num": [1],
        }
        blocks = _parse_ocr_data(ocr_data)
        assert blocks[0].confidence <= 1.0
        assert blocks[0].confidence >= 0.0

    @pytest.mark.unit
    def test_skips_negative_confidence(self) -> None:
        """Words with negative confidence are skipped."""
        ocr_data = {
            "text": ["real", "fake"],
            "conf": [90.0, -1.0],
            "block_num": [1, 1],
        }
        blocks = _parse_ocr_data(ocr_data)
        assert len(blocks) == 1
        assert "fake" not in blocks[0].content


class TestCalculateAvgConfidence:
    """Tests for _calculate_avg_confidence() helper."""

    @pytest.mark.unit
    def test_empty_returns_zero(self) -> None:
        """Empty block list returns 0.0."""
        result = _calculate_avg_confidence([])
        assert result == 0.0
        assert isinstance(result, float)

    @pytest.mark.unit
    def test_single_block(self) -> None:
        """Single block returns its own confidence."""
        blocks = [TextBlock(block_type=BlockType.PARAGRAPH, content="x", confidence=0.9)]
        result = _calculate_avg_confidence(blocks)
        assert abs(result - 0.9) < 0.001
        assert isinstance(result, float)

    @pytest.mark.unit
    def test_multiple_blocks_averaged(self) -> None:
        """Multiple blocks returns average confidence."""
        blocks = [
            TextBlock(block_type=BlockType.PARAGRAPH, content="a", confidence=0.8),
            TextBlock(block_type=BlockType.PARAGRAPH, content="b", confidence=1.0),
        ]
        result = _calculate_avg_confidence(blocks)
        assert abs(result - 0.9) < 0.001
        assert result > 0.0
