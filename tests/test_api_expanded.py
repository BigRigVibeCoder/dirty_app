"""Expanded API tests — negative cases, boundary conditions, error responses.

Tests file size limits, content type validation, format parameters,
and error response structure.

Refs: BLU-001 §6, GOV-002 §12
"""

from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

from dirty_app.api import MAX_UPLOAD_BYTES, app


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_health_returns_correct_schema() -> None:
    """GET /health returns exactly {status: ok}."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")
    data = response.json()
    assert data == {"status": "ok"}
    assert response.status_code == 200


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_convert_returns_metadata(fixtures_dir: Path) -> None:
    """POST /convert response includes metadata fields."""
    pdf_path = fixtures_dir / "sample_digital.pdf"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        with open(pdf_path, "rb") as f:
            response = await client.post(
                "/convert",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
    data = response.json()
    assert "metadata" in data
    assert "pages" in data["metadata"]
    assert "pdf_type" in data["metadata"]
    assert "processing_time_ms" in data["metadata"]
    assert data["metadata"]["pages"] >= 1


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_convert_html_format(fixtures_dir: Path) -> None:
    """POST /convert?format=html returns HTML content."""
    pdf_path = fixtures_dir / "sample_digital.pdf"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        with open(pdf_path, "rb") as f:
            response = await client.post(
                "/convert?format=html",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
    data = response.json()
    assert response.status_code == 200
    assert "<" in data["markdown"]  # Contains HTML tags


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_reject_non_pdf_extension() -> None:
    """POST /convert with .txt file returns 422."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/convert",
            files={"file": ("document.txt", b"not a pdf", "text/plain")},
        )
    assert response.status_code == 422
    assert "error" in response.json()
    assert "PDF" in response.json()["error"]


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_reject_no_extension() -> None:
    """POST /convert with no file extension returns 422."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/convert",
            files={"file": ("noext", b"data", "application/octet-stream")},
        )
    assert response.status_code == 422
    assert "error" in response.json()


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_reject_doc_extension() -> None:
    """POST /convert with .doc extension returns 422."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/convert",
            files={"file": ("document.doc", b"data", "application/msword")},
        )
    assert response.status_code == 422
    assert "error" in response.json()


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_corrupt_pdf_returns_500() -> None:
    """POST /convert with corrupt PDF returns 500."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/convert",
            files={"file": ("bad.pdf", b"not a real pdf", "application/pdf")},
        )
    assert response.status_code == 500
    assert "error" in response.json()
    assert len(response.json()["error"]) > 0


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_max_upload_constant() -> None:
    """MAX_UPLOAD_BYTES is 50MB per BLU-001 §8."""
    assert MAX_UPLOAD_BYTES == 50 * 1024 * 1024
    assert MAX_UPLOAD_BYTES > 0


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_convert_preserves_title(fixtures_dir: Path) -> None:
    """POST /convert response includes title in metadata."""
    pdf_path = fixtures_dir / "sample_digital.pdf"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        with open(pdf_path, "rb") as f:
            response = await client.post(
                "/convert",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
    data = response.json()
    assert "title" in data["metadata"]


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_images_key_in_response(fixtures_dir: Path) -> None:
    """POST /convert response includes images array."""
    pdf_path = fixtures_dir / "sample_digital.pdf"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        with open(pdf_path, "rb") as f:
            response = await client.post(
                "/convert",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
    data = response.json()
    assert "images" in data
    assert isinstance(data["images"], list)
