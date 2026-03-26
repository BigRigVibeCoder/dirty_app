"""Unit tests for error handling infrastructure.

Tests ApplicationError hierarchy, ErrorContext, and domain-specific errors.
This module had ZERO dedicated tests before hardening.

Refs: GOV-004 §3, GOV-002 §5
"""

import pytest

from dirty_app.errors import (
    ApplicationError,
    DependencyMissingError,
    ErrorCategory,
    ErrorContext,
    PdfProcessingError,
)


class TestErrorContext:
    """Tests for ErrorContext dataclass."""

    @pytest.mark.unit
    def test_default_error_id_generated(self) -> None:
        """Each ErrorContext gets a unique auto-generated error ID."""
        ctx1 = ErrorContext()
        ctx2 = ErrorContext()
        assert ctx1.error_id.startswith("err-")
        assert ctx2.error_id.startswith("err-")
        assert ctx1.error_id != ctx2.error_id

    @pytest.mark.unit
    def test_error_id_format(self) -> None:
        """Error ID follows err-{hex12} format."""
        ctx = ErrorContext()
        assert ctx.error_id.startswith("err-")
        hex_part = ctx.error_id[4:]
        assert len(hex_part) == 12
        # Verify it's valid hex
        int(hex_part, 16)

    @pytest.mark.unit
    def test_default_category(self) -> None:
        """Default error category is UNKNOWN."""
        ctx = ErrorContext()
        assert ctx.category == ErrorCategory.UNKNOWN
        assert ctx.retryable is False

    @pytest.mark.unit
    def test_custom_context(self) -> None:
        """ErrorContext accepts all custom fields."""
        ctx = ErrorContext(
            category=ErrorCategory.VALIDATION,
            operation="test_op",
            component="test_component",
            correlation_id="req-abc123",
            retryable=True,
        )
        assert ctx.category == ErrorCategory.VALIDATION
        assert ctx.operation == "test_op"
        assert ctx.component == "test_component"
        assert ctx.correlation_id == "req-abc123"
        assert ctx.retryable is True

    @pytest.mark.unit
    def test_none_defaults(self) -> None:
        """Optional fields default to None."""
        ctx = ErrorContext()
        assert ctx.operation is None
        assert ctx.component is None
        assert ctx.correlation_id is None


class TestErrorCategory:
    """Tests for ErrorCategory enum."""

    @pytest.mark.unit
    def test_all_categories_exist(self) -> None:
        """All expected error categories are defined."""
        expected = {"VALIDATION", "RESOURCE", "CONFIGURATION",
                    "INFRASTRUCTURE", "EXTERNAL_SERVICE", "UNKNOWN"}
        actual = {c.name for c in ErrorCategory}
        assert actual == expected
        assert len(ErrorCategory) == 6

    @pytest.mark.unit
    def test_categories_are_unique(self) -> None:
        """Each category has a unique value."""
        values = [c.value for c in ErrorCategory]
        assert len(values) == len(set(values))


class TestApplicationError:
    """Tests for ApplicationError base class."""

    @pytest.mark.unit
    def test_basic_creation(self) -> None:
        """ApplicationError carries a message."""
        err = ApplicationError("something broke")
        assert str(err) == "something broke"
        assert err.context is not None

    @pytest.mark.unit
    def test_default_context(self) -> None:
        """ApplicationError creates a default ErrorContext if none provided."""
        err = ApplicationError("test")
        assert isinstance(err.context, ErrorContext)
        assert err.context.category == ErrorCategory.UNKNOWN
        assert err.context.error_id.startswith("err-")

    @pytest.mark.unit
    def test_custom_context(self) -> None:
        """ApplicationError accepts a custom ErrorContext."""
        ctx = ErrorContext(
            category=ErrorCategory.RESOURCE,
            operation="read_file",
        )
        err = ApplicationError("file error", context=ctx)
        assert err.context.category == ErrorCategory.RESOURCE
        assert err.context.operation == "read_file"

    @pytest.mark.unit
    def test_cause_chaining(self) -> None:
        """ApplicationError preserves the original cause exception."""
        original = ValueError("bad value")
        err = ApplicationError("wrapped error", cause=original)
        assert err.__cause__ is original
        assert isinstance(err.__cause__, ValueError)

    @pytest.mark.unit
    def test_is_exception(self) -> None:
        """ApplicationError is a proper Exception subclass."""
        err = ApplicationError("test")
        assert isinstance(err, Exception)
        with pytest.raises(ApplicationError):
            raise err


class TestDependencyMissingError:
    """Tests for DependencyMissingError."""

    @pytest.mark.unit
    def test_message_includes_dependency_name(self) -> None:
        """Error message includes the missing dependency name."""
        err = DependencyMissingError(
            dependency="Tesseract OCR",
            install_command="sudo apt install tesseract-ocr",
        )
        assert "Tesseract OCR" in str(err)
        assert "not installed" in str(err)

    @pytest.mark.unit
    def test_install_command_stored(self) -> None:
        """Install command is accessible on the error object."""
        err = DependencyMissingError(
            dependency="poppler",
            install_command="sudo apt install poppler-utils",
        )
        assert err.install_command == "sudo apt install poppler-utils"
        assert err.dependency == "poppler"

    @pytest.mark.unit
    def test_context_category(self) -> None:
        """DependencyMissingError uses CONFIGURATION category."""
        err = DependencyMissingError("test", "test-cmd")
        assert err.context.category == ErrorCategory.CONFIGURATION
        assert err.context.operation == "dependency_check"
        assert err.context.component == "startup"

    @pytest.mark.unit
    def test_is_application_error(self) -> None:
        """DependencyMissingError extends ApplicationError."""
        err = DependencyMissingError("test", "test-cmd")
        assert isinstance(err, ApplicationError)
        assert isinstance(err, Exception)


class TestPdfProcessingError:
    """Tests for PdfProcessingError."""

    @pytest.mark.unit
    def test_stores_source_path(self) -> None:
        """Error preserves the path of the failing PDF."""
        err = PdfProcessingError("corrupt file", source_path="/tmp/bad.pdf")
        assert err.source_path == "/tmp/bad.pdf"
        assert "corrupt file" in str(err)

    @pytest.mark.unit
    def test_context_category(self) -> None:
        """PdfProcessingError uses RESOURCE category."""
        err = PdfProcessingError("test", source_path="/test.pdf")
        assert err.context.category == ErrorCategory.RESOURCE
        assert err.context.operation == "pdf_processing"
        assert err.context.component == "pipeline"

    @pytest.mark.unit
    def test_is_application_error(self) -> None:
        """PdfProcessingError extends ApplicationError."""
        err = PdfProcessingError("test", source_path="/test.pdf")
        assert isinstance(err, ApplicationError)
        assert isinstance(err, Exception)

    @pytest.mark.unit
    def test_can_catch_as_base(self) -> None:
        """PdfProcessingError is catchable as ApplicationError."""
        with pytest.raises(ApplicationError):
            raise PdfProcessingError("fail", source_path="/x.pdf")
