"""FastAPI REST API for DirtyApp PDF-to-Markdown conversion.

Provides POST /convert and GET /health endpoints for converting
PDF files to Markdown or HTML via HTTP.

REF: BLU-001 §6 (API Interface specification)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If uploads fail         → check MAX_UPLOAD_BYTES and python-multipart
2. If 500 on conversion    → check pipeline.py and dependency installation
3. If health check fails   → the service process is probably dead
"""

import time

from fastapi import FastAPI, File, Query, UploadFile
from fastapi.responses import JSONResponse

from dirty_app.errors import ApplicationError, DependencyMissingError
from dirty_app.logging_config import configure_logging, get_logger
from dirty_app.pipeline import convert

# Configure logging at module load for API server
configure_logging("dirty-app-api", level="INFO")
logger = get_logger()

# Maximum upload file size (50MB per BLU-001 §8)
MAX_UPLOAD_BYTES = 50 * 1024 * 1024

app = FastAPI(
    title="DirtyApp PDF Converter",
    description="Convert PDF files to Markdown with OCR support",
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint.

    Returns:
        JSON with status "ok".
    """
    return {"status": "ok"}


@app.post("/convert")
async def convert_pdf(
    file: UploadFile = File(..., description="PDF file to convert"),
    format: str = Query("md", description="Output format: 'md' or 'html'"),
    dpi: int = Query(300, description="DPI for OCR rendering"),
    extract_images: bool = Query(True, description="Extract images from PDF"),
) -> JSONResponse:
    """Convert an uploaded PDF file to Markdown or HTML.

    REF: BLU-001 §6 (API Interface specification)

    Args:
        file: Uploaded PDF file.
        format: Output format — 'md' or 'html'.
        dpi: DPI for rendering scanned pages for OCR.
        extract_images: Whether to extract embedded images.

    Returns:
        JSON response with converted content and metadata.
    """
    start_time = time.perf_counter()

    # Validate file type
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        return JSONResponse(
            status_code=422,
            content={"error": "File must be a PDF"},
        )

    # Read and validate file size
    content = await file.read()
    if len(content) > MAX_UPLOAD_BYTES:
        return JSONResponse(
            status_code=413,
            content={"error": f"File too large. Maximum: {MAX_UPLOAD_BYTES // (1024 * 1024)}MB"},
        )

    # Write to temp file for processing
    import tempfile
    from pathlib import Path

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        tmp.write(content)
        tmp_path = tmp.name

    try:
        result_text, document = convert(
            pdf_path=tmp_path,
            output_format=format,
            dpi=dpi,
        )

        elapsed_ms = (time.perf_counter() - start_time) * 1000

        return JSONResponse(
            status_code=200,
            content={
                "markdown": result_text,
                "images": [],  # Image extraction in future sprint
                "metadata": {
                    "pages": len(document.pages),
                    "pdf_type": document.pdf_type.value,
                    "processing_time_ms": round(elapsed_ms, 1),
                    "title": document.title,
                },
            },
        )

    except DependencyMissingError as exc:
        logger.error(
            "api.dependency_missing",
            dependency=exc.dependency,
            error_id=exc.context.error_id,
        )
        return JSONResponse(
            status_code=500,
            content={"error": str(exc)},
        )

    except ApplicationError as exc:
        logger.error(
            "api.processing_error",
            error=str(exc),
            error_id=exc.context.error_id,
            category=exc.context.category.name,
        )
        return JSONResponse(
            status_code=500,
            content={"error": str(exc)},
        )

    finally:
        # Clean up temp file
        Path(tmp_path).unlink(missing_ok=True)
