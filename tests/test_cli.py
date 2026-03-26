"""Tests for CLI interface.

Tests the Click CLI using CliRunner.

Refs: BLU-001 §5, GOV-002 §5
"""

from pathlib import Path

import pytest
from click.testing import CliRunner

from dirty_app.cli import main


class TestCli:
    """Tests for the CLI interface."""

    @pytest.mark.unit
    def test_help(self) -> None:
        """--help flag shows usage information."""
        runner = CliRunner()
        result = runner.invoke(main, ["--help"])
        assert result.exit_code == 0
        assert "DirtyApp" in result.output

    @pytest.mark.unit
    def test_version(self) -> None:
        """--version flag shows version number."""
        runner = CliRunner()
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output

    @pytest.mark.unit
    def test_convert_help(self) -> None:
        """convert --help shows convert subcommand options."""
        runner = CliRunner()
        result = runner.invoke(main, ["convert", "--help"])
        assert result.exit_code == 0
        assert "--format" in result.output

    @pytest.mark.integration
    def test_convert_digital_pdf(self, fixtures_dir: Path, tmp_path: Path) -> None:
        """Convert a digital PDF via CLI produces output file."""
        output_file = tmp_path / "output.md"
        runner = CliRunner()
        result = runner.invoke(main, [
            "convert",
            str(fixtures_dir / "sample_digital.pdf"),
            "-o", str(output_file),
        ])
        assert result.exit_code == 0
        assert output_file.exists()
        assert "Converted:" in result.output

    @pytest.mark.integration
    def test_convert_html_format(self, fixtures_dir: Path, tmp_path: Path) -> None:
        """Convert with --format html produces HTML output."""
        output_file = tmp_path / "output.html"
        runner = CliRunner()
        result = runner.invoke(main, [
            "convert",
            str(fixtures_dir / "sample_digital.pdf"),
            "-o", str(output_file),
            "-f", "html",
        ])
        assert result.exit_code == 0
        assert output_file.exists()

    @pytest.mark.unit
    def test_convert_nonexistent_file(self) -> None:
        """Converting non-existent file fails gracefully."""
        runner = CliRunner()
        result = runner.invoke(main, ["convert", "/nonexistent/file.pdf"])
        assert result.exit_code != 0
        # Click catches the missing file before our code does
        assert result.exit_code != 0
