"""CLI entry point for DirtyApp PDF-to-Markdown converter.

Provides the `dirty-app convert` command for converting PDF files to Markdown.

REF: BLU-001 §5 (CLI Interface specification)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If CLI crashes on startup    → check click group registration and __init__.py
2. If conversion hangs          → check pipeline.py timeout settings
3. If output is empty           → check classifier.py and extractor.py
"""

import sys
from pathlib import Path

import click

from dirty_app.errors import ApplicationError, DependencyMissingError
from dirty_app.logging_config import configure_logging, get_logger
from dirty_app.pipeline import convert


@click.group()
@click.version_option(package_name="dirty-app")
def main() -> None:
    """DirtyApp — Convert PDFs to Markdown with OCR support."""


@main.command()
@click.argument("pdf_file", type=click.Path(exists=True))
@click.option("-o", "--output", type=click.Path(), default=None, help="Output file path")
@click.option("-f", "--format", "output_format", type=click.Choice(["md", "html"]), default="md", help="Output format")
@click.option("--images-dir", type=click.Path(), default="./images", help="Directory for extracted images")
@click.option("--dpi", type=int, default=300, help="DPI for OCR rendering")
@click.option("--no-images", is_flag=True, help="Skip image extraction")
@click.option("--verbose", is_flag=True, help="Enable verbose logging")
def convert_cmd(
    pdf_file: str,
    output: str | None,
    output_format: str,
    images_dir: str,
    dpi: int,
    no_images: bool,
    verbose: bool,
) -> None:
    """Convert a PDF file to Markdown (or HTML).

    Args:
        pdf_file: Path to the input PDF file.
        output: Path for the output file. Defaults to <input>.md.
        output_format: Output format ('md' or 'html').
        images_dir: Directory to save extracted images.
        dpi: DPI for rendering scanned pages.
        no_images: If True, skip image extraction.
        verbose: If True, enable DEBUG-level logging.
    """
    # Configure logging based on verbosity
    log_level = "DEBUG" if verbose else "WARN"
    configure_logging("dirty-app", level=log_level)
    logger = get_logger()

    # Determine output path
    if output is None:
        extension = "html" if output_format == "html" else "md"
        output = str(Path(pdf_file).with_suffix(f".{extension}"))

    try:
        result_text, document = convert(
            pdf_path=pdf_file,
            output_format=output_format,
            dpi=dpi,
        )

        # Write output file
        Path(output).write_text(result_text, encoding="utf-8")

        click.echo(f"Converted: {pdf_file}")
        click.echo(f"Output:    {output}")
        click.echo(f"Type:      {document.pdf_type.value}")
        click.echo(f"Pages:     {len(document.pages)}")

    except DependencyMissingError as exc:
        click.echo(f"Error: {exc}", err=True)
        click.echo(f"Install with: {exc.install_command}", err=True)
        sys.exit(1)

    except ApplicationError as exc:
        logger.error(
            "cli.conversion_failed",
            error=str(exc),
            error_id=exc.context.error_id,
            category=exc.context.category.name,
        )
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)

    except Exception as exc:
        logger.exception("cli.unexpected_error", error=str(exc))
        click.echo(f"Unexpected error: {exc}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
