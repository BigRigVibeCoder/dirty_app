"""Structured logging configuration for DirtyApp.

Configures structlog for JSON-structured logging per GOV-006 §5.
Logs go to stderr (structured JSON) — suitable for CLI tool per GOV-006 §4.1.

REF: GOV-006 §5 (Python Logging Implementation)
REF: GOV-006 §3 (Structured Log Schema)

Usage:
    from dirty_app.logging_config import configure_logging, get_logger
    configure_logging("dirty-app", level="INFO")
    logger = get_logger()
    logger.info("conversion.started", source="test.pdf")
"""

import os
import sys

import structlog

# Map string level names to structlog numeric levels
_LEVEL_MAP: dict[str, int] = {
    "TRACE": 10,  # Maps to DEBUG — structlog doesn't have a native TRACE level
    "DEBUG": 10,
    "INFO": 20,
    "WARN": 30,
    "WARNING": 30,
    "ERROR": 40,
    "FATAL": 50,
    "CRITICAL": 50,
}


def configure_logging(service_name: str, level: str = "WARN") -> None:
    """Initialize structured logging for DirtyApp.

    Must be called at application startup BEFORE any logging calls.
    Level can be overridden via LOG_LEVEL environment variable.

    Args:
        service_name: Name of this service for log records.
        level: Minimum log level. Overridden by LOG_LEVEL env var.

    REF: GOV-006 §5.1
    """
    effective_level = os.environ.get("LOG_LEVEL", level).upper()
    numeric_level = _LEVEL_MAP.get(effective_level, 30)

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.stdlib.add_log_level,
            structlog.processors.TimeStamper(fmt="iso", utc=True),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            _add_service_name(service_name),
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(numeric_level),
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(file=sys.stderr),
        cache_logger_on_first_use=True,
    )


def _add_service_name(
    service_name: str,
) -> structlog.types.Processor:
    """Create a processor that adds service name to every log record.

    Args:
        service_name: The service name to inject.

    Returns:
        A structlog processor function.
    """

    def processor(
        logger: structlog.types.WrappedLogger,
        method_name: str,
        event_dict: structlog.types.EventDict,
    ) -> structlog.types.EventDict:
        event_dict["service"] = service_name
        return event_dict

    return processor


def get_logger() -> structlog.stdlib.BoundLogger:
    """Get a configured structlog logger instance.

    Returns:
        A bound logger that emits structured JSON records.
    """
    logger: structlog.stdlib.BoundLogger = structlog.get_logger()
    return logger
