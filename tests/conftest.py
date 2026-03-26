"""Test configuration and shared fixtures.

REF: GOV-002 §28 (pytest markers and test setup)
REF: GOV-006 §14 (TRACE-level logging in tests)
"""

import os

# GOV-006 §14.1: Tests run at TRACE level
os.environ["LOG_LEVEL"] = "TRACE"

from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def fixtures_dir() -> Path:
    """Return path to the test fixtures directory."""
    return FIXTURES_DIR
