"""Structured error handling for DirtyApp.

Implements GOV-004 ApplicationError base class with ErrorContext for
structured error classification, correlation IDs, and recovery strategies.

REF: GOV-004 §3 (Structured Error Context)
REF: GOV-004 §2 (Error Taxonomy)

READING GUIDE FOR INCIDENT RESPONDERS:
1. If errors lack context          → check that callers pass ErrorContext
2. If correlation IDs are empty    → check get_correlation_id() in caller
3. If wrong error category         → check ErrorCategory enum mapping
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from uuid import uuid4


class ErrorCategory(Enum):
    """Classification of error type for recovery strategy selection.

    REF: GOV-004 §2 (Error Taxonomy)
    """

    VALIDATION = auto()
    RESOURCE = auto()
    CONFIGURATION = auto()
    INFRASTRUCTURE = auto()
    EXTERNAL_SERVICE = auto()
    UNKNOWN = auto()


@dataclass
class ErrorContext:
    """Structured context attached to every application error.

    REF: GOV-004 §3

    Args:
        error_id: Unique identifier for this error instance.
        category: Error classification for recovery decisions.
        operation: What operation was being attempted.
        component: Which module/service generated the error.
        correlation_id: Request trace ID for cross-boundary tracing.
        retryable: Whether the operation can be retried.
    """

    error_id: str = field(default_factory=lambda: f"err-{uuid4().hex[:12]}")
    category: ErrorCategory = ErrorCategory.UNKNOWN
    operation: str | None = None
    component: str | None = None
    correlation_id: str | None = None
    retryable: bool = False


class ApplicationError(Exception):
    """Base exception for all DirtyApp application errors.

    All custom exceptions MUST extend this class to ensure structured
    error context is always available for logging and diagnostics.

    REF: GOV-004 §3 (every error carries structured context)

    Args:
        message: Human-readable error description.
        context: Structured error context with category and metadata.
        cause: The original exception that triggered this error.
    """

    def __init__(
        self,
        message: str,
        context: ErrorContext | None = None,
        cause: Exception | None = None,
    ) -> None:
        super().__init__(message)
        self.context = context or ErrorContext()
        self.__cause__ = cause


class DependencyMissingError(ApplicationError):
    """Raised when a required system dependency is not installed.

    Used for Tesseract OCR and poppler-utils detection.

    FAILURE MODE: Pipeline cannot proceed. User gets install instructions.
    BLAST RADIUS: Entire conversion blocked for the affected path.
    """

    def __init__(self, dependency: str, install_command: str) -> None:
        super().__init__(
            f"{dependency} is not installed. Install with: {install_command}",
            context=ErrorContext(
                category=ErrorCategory.CONFIGURATION,
                operation="dependency_check",
                component="startup",
            ),
        )
        self.dependency = dependency
        self.install_command = install_command


class PdfProcessingError(ApplicationError):
    """Raised when PDF processing fails (corrupt file, unsupported format).

    FAILURE MODE: Single file conversion fails. Other files unaffected.
    BLAST RADIUS: One conversion request.
    MITIGATION: Return partial result if possible.
    """

    def __init__(self, message: str, source_path: str) -> None:
        super().__init__(
            message,
            context=ErrorContext(
                category=ErrorCategory.RESOURCE,
                operation="pdf_processing",
                component="pipeline",
            ),
        )
        self.source_path = source_path
