"""Generate a simple digital PDF fixture for testing.

Creates a multi-page PDF with selectable text, headings, and lists.
Uses PyMuPDF (fitz) to generate the PDF programmatically.
"""

from pathlib import Path

import fitz  # type: ignore[import-untyped]


def create_digital_pdf(output_path: Path) -> None:
    """Create a sample digital PDF with various content types."""
    doc = fitz.open()

    # Page 1: Title and paragraph
    page1 = doc.new_page()
    # Large heading
    page1.insert_text(
        (72, 72),
        "SAMPLE DOCUMENT TITLE",
        fontsize=24,
        fontname="helv",
    )
    # Paragraph
    page1.insert_text(
        (72, 120),
        "This is a sample paragraph of text in a digital PDF document.\n"
        "It contains multiple sentences that should be detected as a\n"
        "paragraph block by the structure detection module.",
        fontsize=12,
        fontname="helv",
    )
    # List items
    page1.insert_text(
        (72, 200),
        "- First item in a list\n"
        "- Second item in a list\n"
        "- Third item in a list",
        fontsize=12,
        fontname="helv",
    )

    # Page 2: Subheading and more text
    page2 = doc.new_page()
    page2.insert_text(
        (72, 72),
        "Section Two Heading",
        fontsize=18,
        fontname="helv",
    )
    page2.insert_text(
        (72, 120),
        "More paragraph content on the second page. This demonstrates\n"
        "multi-page document handling in the conversion pipeline.",
        fontsize=12,
        fontname="helv",
    )

    doc.save(str(output_path))
    doc.close()


if __name__ == "__main__":
    fixture_dir = Path(__file__).parent / "fixtures"
    fixture_dir.mkdir(exist_ok=True)
    create_digital_pdf(fixture_dir / "sample_digital.pdf")
    print(f"Created: {fixture_dir / 'sample_digital.pdf'}")
