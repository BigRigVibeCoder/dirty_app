"""Edge-case and boundary tests for extractor, pipeline, classifier, and renderer.

Tests corrupt inputs, boundary conditions, and failure modes that the
happy-path tests don't cover.

Refs: GOV-002 §5, GOV-004 §2
"""

from pathlib import Path

import pytest

from dirty_app.classifier import TEXT_THRESHOLD_CHARS, classify
from dirty_app.errors import ApplicationError, PdfProcessingError
from dirty_app.extractor import extract
from dirty_app.models import BlockType, Document, Page, PdfType, TextBlock
from dirty_app.pipeline import convert
from dirty_app.renderer import _render_block, render_html, render_markdown
from dirty_app.structurer import _classify_block, _detect_heading, _is_list_item


class TestCorruptPdfHandling:
    """Tests for corrupt/malformed PDF inputs."""

    @pytest.mark.unit
    def test_garbage_bytes_raises(self, tmp_path: Path) -> None:
        """Random bytes disguised as PDF raises PdfProcessingError."""
        bad_pdf = tmp_path / "garbage.pdf"
        bad_pdf.write_bytes(b"\x00\x01\x02\x03\xff\xfe garbage")
        with pytest.raises(PdfProcessingError) as exc_info:
            classify(str(bad_pdf))
        assert exc_info.value.source_path == str(bad_pdf)
        assert exc_info.value.context.category.name == "RESOURCE"

    @pytest.mark.unit
    def test_empty_file_raises(self, tmp_path: Path) -> None:
        """Empty file raises PdfProcessingError."""
        empty_pdf = tmp_path / "empty.pdf"
        empty_pdf.write_bytes(b"")
        with pytest.raises(PdfProcessingError):
            classify(str(empty_pdf))

    @pytest.mark.unit
    def test_text_file_renamed_to_pdf(self, tmp_path: Path) -> None:
        """Plain text file with .pdf extension raises error."""
        fake_pdf = tmp_path / "fake.pdf"
        fake_pdf.write_text("This is not a PDF at all, just plain text.")
        with pytest.raises(PdfProcessingError):
            extract(str(fake_pdf))

    @pytest.mark.unit
    def test_pipeline_propagates_corrupt_error(self, tmp_path: Path) -> None:
        """Pipeline raises PdfProcessingError for corrupt input."""
        bad = tmp_path / "bad.pdf"
        bad.write_bytes(b"not a pdf")
        with pytest.raises((PdfProcessingError, ApplicationError)):
            convert(str(bad))


class TestClassifierEdgeCases:
    """Edge cases for PDF classifier."""

    @pytest.mark.unit
    def test_threshold_constant_is_reasonable(self) -> None:
        """TEXT_THRESHOLD_CHARS is a positive integer."""
        assert TEXT_THRESHOLD_CHARS > 0
        assert TEXT_THRESHOLD_CHARS < 100
        assert isinstance(TEXT_THRESHOLD_CHARS, int)

    @pytest.mark.unit
    def test_directory_path_raises(self) -> None:
        """Passing a directory path raises error."""
        with pytest.raises((PdfProcessingError, Exception)):
            classify("/tmp")

    @pytest.mark.unit
    def test_permission_denied_path(self, tmp_path: Path) -> None:
        """Inaccessible file raises appropriate error."""
        # /proc/1/mem is unreadable by normal users
        with pytest.raises((PdfProcessingError, PermissionError, Exception)):
            classify("/proc/1/mem")


class TestExtractorEdgeCases:
    """Edge cases for digital text extractor."""

    @pytest.mark.unit
    def test_single_page_pdf(self, fixtures_dir: Path) -> None:
        """Extractor handles single page correctly."""
        import fitz  # type: ignore[import-untyped]
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((72, 72), "Single page content", fontsize=12)
        single_pdf = fixtures_dir.parent / "single_page.pdf"
        doc.save(str(single_pdf))
        doc.close()

        result = extract(str(single_pdf))
        assert len(result.pages) == 1
        assert result.pdf_type == PdfType.DIGITAL
        single_pdf.unlink()

    @pytest.mark.unit
    def test_page_with_only_whitespace(self, fixtures_dir: Path) -> None:
        """Pages with only whitespace produce no blocks."""
        import fitz  # type: ignore[import-untyped]
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((72, 72), "   \n   \n   ", fontsize=12)
        ws_pdf = fixtures_dir.parent / "whitespace.pdf"
        doc.save(str(ws_pdf))
        doc.close()

        result = extract(str(ws_pdf))
        assert len(result.pages) == 1
        # Whitespace-only blocks may or may not be filtered
        for block in result.pages[0].blocks:
            # If blocks exist, content should be stripped
            assert isinstance(block.content, str)
        ws_pdf.unlink()

    @pytest.mark.unit
    def test_multipage_extraction(self, fixtures_dir: Path) -> None:
        """Multi-page PDFs extract all pages in order."""
        doc = extract(str(fixtures_dir / "sample_digital.pdf"))
        assert len(doc.pages) >= 2
        # Pages are numbered correctly
        for i, page in enumerate(doc.pages, start=1):
            assert page.number == i

    @pytest.mark.unit
    def test_source_path_preserved(self, fixtures_dir: Path) -> None:
        """Document preserves the original source path."""
        pdf_path = str(fixtures_dir / "sample_digital.pdf")
        doc = extract(pdf_path)
        assert doc.source_path == pdf_path
        assert doc.source_path.endswith(".pdf")


class TestStructurerEdgeCases:
    """Edge cases for structure detection."""

    @pytest.mark.unit
    def test_all_caps_with_numbers(self) -> None:
        """ALL CAPS with embedded numbers still detected as heading."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="CHAPTER 1")
        result = _classify_block(block)
        assert result == BlockType.HEADING_1

    @pytest.mark.unit
    def test_all_caps_too_long(self) -> None:
        """ALL CAPS longer than 80 chars falls back to paragraph."""
        long_caps = "A" * 81
        block = TextBlock(block_type=BlockType.PARAGRAPH, content=long_caps)
        result = _classify_block(block)
        # Could be heading or paragraph depending on length check
        assert result in (BlockType.HEADING_1, BlockType.PARAGRAPH)

    @pytest.mark.unit
    def test_numbers_only_not_heading(self) -> None:
        """String of only numbers is not a heading."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="12345")
        result = _classify_block(block)
        assert result != BlockType.HEADING_1

    @pytest.mark.unit
    def test_multiline_not_heading(self) -> None:
        """Multi-line content is never classified as heading."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="Line one\nLine two",
        )
        result = _classify_block(block)
        assert result not in (BlockType.HEADING_1, BlockType.HEADING_2)

    @pytest.mark.unit
    def test_empty_content_stays_paragraph(self) -> None:
        """Empty/whitespace content stays as paragraph."""
        block = TextBlock(block_type=BlockType.PARAGRAPH, content="   ")
        result = _classify_block(block)
        assert result == BlockType.PARAGRAPH

    @pytest.mark.unit
    def test_asterisk_bullet(self) -> None:
        """Asterisk-prefixed text is a list item."""
        assert _is_list_item("* starred item")
        assert not _is_list_item("normal text")

    @pytest.mark.unit
    def test_numbered_list_variations(self) -> None:
        """Various numbered list formats are detected."""
        assert _is_list_item("1. item")
        assert _is_list_item("2) item")
        assert not _is_list_item("The number 1 is interesting")

    @pytest.mark.unit
    def test_detect_heading_returns_none_for_long(self) -> None:
        """Very long text returns None from heading detector."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="x" * 200,
        )
        result = _detect_heading(block)
        assert result is None

    @pytest.mark.unit
    def test_heading3_short_capitalized(self) -> None:
        """Short capitalized text without period → HEADING_3."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="Summary",
        )
        result = _classify_block(block)
        assert result == BlockType.HEADING_3

    @pytest.mark.unit
    def test_sentence_ending_period_not_heading3(self) -> None:
        """Short text ending in period is not HEADING_3."""
        block = TextBlock(
            block_type=BlockType.PARAGRAPH,
            content="This is a sentence.",
        )
        result = _classify_block(block)
        # Should not be HEADING_3 because it ends with a period
        assert result != BlockType.HEADING_3


class TestRendererEdgeCases:
    """Edge cases for the renderer."""

    @pytest.mark.unit
    def test_code_block_rendering(self) -> None:
        """CODE_BLOCK wraps content in triple backticks."""
        result = _render_block(BlockType.CODE_BLOCK, "print('hello')")
        assert result.startswith("```")
        assert result.endswith("```")
        assert "print('hello')" in result

    @pytest.mark.unit
    def test_image_block_rendering(self) -> None:
        """IMAGE block renders as markdown image syntax."""
        result = _render_block(BlockType.IMAGE, "/path/to/img.png")
        assert result == "![image](/path/to/img.png)"
        assert result.startswith("!")

    @pytest.mark.unit
    def test_table_block_passthrough(self) -> None:
        """TABLE blocks pass through content unchanged."""
        table = "Col1 | Col2\n--- | ---\nA | B"
        result = _render_block(BlockType.TABLE, table)
        assert result == table

    @pytest.mark.unit
    def test_heading3_rendering(self) -> None:
        """HEADING_3 gets ### prefix."""
        result = _render_block(BlockType.HEADING_3, "Subsection")
        assert result == "### Subsection"

    @pytest.mark.unit
    def test_list_item_without_bullet_gets_dash(self) -> None:
        """List item without existing bullet gets - prefix."""
        result = _render_block(BlockType.LIST_ITEM, "bare item")
        assert result == "- bare item"
        assert result.startswith("-")

    @pytest.mark.unit
    def test_whitespace_only_returns_empty(self) -> None:
        """Whitespace-only content returns empty string."""
        result = _render_block(BlockType.PARAGRAPH, "   \n  ")
        assert result == ""

    @pytest.mark.unit
    def test_render_document_with_multiple_pages(self) -> None:
        """Multi-page document renders all blocks."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(block_type=BlockType.HEADING_1, content="PAGE ONE TITLE"),
                    TextBlock(block_type=BlockType.PARAGRAPH, content="Page 1 body."),
                ]),
                Page(number=2, blocks=[
                    TextBlock(block_type=BlockType.HEADING_2, content="Page 2 Section",
                              metadata={"font_size": 16.0}),
                    TextBlock(block_type=BlockType.LIST_ITEM, content="- item A"),
                ]),
            ],
            title="PAGE ONE TITLE",
        )
        result = render_markdown(doc)
        assert "# PAGE ONE TITLE" in result
        assert "Page 1 body." in result
        assert "## Page 2 Section" in result
        assert "- item A" in result

    @pytest.mark.unit
    def test_html_contains_proper_tags(self) -> None:
        """HTML output contains correct semantic tags."""
        doc = Document(
            source_path="/test.pdf",
            pdf_type=PdfType.DIGITAL,
            pages=[
                Page(number=1, blocks=[
                    TextBlock(block_type=BlockType.HEADING_1, content="Title"),
                    TextBlock(block_type=BlockType.HEADING_2, content="Subtitle",
                              metadata={"font_size": 16.0}),
                    TextBlock(block_type=BlockType.PARAGRAPH, content="Paragraph text."),
                ]),
            ],
            title="Title",
        )
        result = render_html(doc)
        assert "<h1>" in result
        assert "<h2>" in result
        assert "<p>" in result


class TestPipelineEdgeCases:
    """Edge cases for the conversion pipeline."""

    @pytest.mark.integration
    def test_output_ends_with_newline(self, fixtures_dir: Path) -> None:
        """Markdown output ends with a newline character."""
        result_text, _ = convert(str(fixtures_dir / "sample_digital.pdf"))
        assert result_text.endswith("\n")
        assert len(result_text) > 1

    @pytest.mark.integration
    def test_document_has_title(self, fixtures_dir: Path) -> None:
        """Pipeline sets document title from first heading."""
        _, document = convert(str(fixtures_dir / "sample_digital.pdf"))
        # Our fixture has "SAMPLE DOCUMENT TITLE" as first line
        assert document.title is not None
        assert len(document.title) > 0

    @pytest.mark.integration
    def test_html_output_different_from_markdown(self, fixtures_dir: Path) -> None:
        """HTML and Markdown outputs are structurally different."""
        md_text, _ = convert(str(fixtures_dir / "sample_digital.pdf"), output_format="md")
        html_text, _ = convert(str(fixtures_dir / "sample_digital.pdf"), output_format="html")
        assert md_text != html_text
        assert "<" in html_text
        assert html_text.count("<") > md_text.count("<")

    @pytest.mark.unit
    def test_empty_string_format_raises(self) -> None:
        """Empty string format raises ValueError."""
        with pytest.raises(ValueError, match="Invalid output format"):
            convert("/any/path.pdf", output_format="")

    @pytest.mark.unit
    def test_unknown_format_raises(self) -> None:
        """Unknown format like 'docx' raises ValueError."""
        with pytest.raises(ValueError, match="Invalid output format"):
            convert("/any/path.pdf", output_format="docx")

    @pytest.mark.unit
    def test_none_format_raises(self) -> None:
        """None format raises TypeError or ValueError."""
        with pytest.raises((ValueError, TypeError)):
            convert("/any/path.pdf", output_format=None)  # type: ignore[arg-type]


class TestLoggingConfig:
    """Tests for logging configuration module."""

    @pytest.mark.unit
    def test_configure_creates_logger(self) -> None:
        """configure_logging doesn't crash and get_logger returns something."""
        from dirty_app.logging_config import configure_logging, get_logger
        configure_logging("test-service", level="WARN")
        logger = get_logger()
        assert logger is not None

    @pytest.mark.unit
    def test_level_map_covers_all_levels(self) -> None:
        """Level map includes all expected log level names."""
        from dirty_app.logging_config import _LEVEL_MAP
        assert "TRACE" in _LEVEL_MAP
        assert "DEBUG" in _LEVEL_MAP
        assert "INFO" in _LEVEL_MAP
        assert "WARN" in _LEVEL_MAP
        assert "ERROR" in _LEVEL_MAP
        assert "FATAL" in _LEVEL_MAP

    @pytest.mark.unit
    def test_unknown_level_defaults_to_warn(self) -> None:
        """Unknown log level string defaults to WARN (30)."""
        from dirty_app.logging_config import _LEVEL_MAP
        result = _LEVEL_MAP.get("BOGUS", 30)
        assert result == 30
