"""E2E tests for the FastAPI service.

Tests the API endpoints using httpx test client.

Refs: BLU-001 §6, GOV-002 §12 (E2E Tests)
"""

from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

from dirty_app.api import app


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_health_check() -> None:
    """GET /health returns 200 with status ok."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_convert_digital_pdf(fixtures_dir: Path) -> None:
    """POST /convert with a digital PDF returns Markdown."""
    pdf_path = fixtures_dir / "sample_digital.pdf"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        with open(pdf_path, "rb") as f:
            response = await client.post(
                "/convert",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
    assert response.status_code == 200
    data = response.json()
    assert "markdown" in data
    assert len(data["markdown"]) > 0


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_convert_rejects_non_pdf() -> None:
    """POST /convert with non-PDF file returns 422."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/convert",
            files={"file": ("test.txt", b"not a pdf", "text/plain")},
        )
    assert response.status_code == 422
    assert "error" in response.json()
