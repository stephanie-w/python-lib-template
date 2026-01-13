"""Tests for the example module."""

import pytest

from mypackage.example import validate_email


# ============================================================================
# Test Fixtures
# ============================================================================


@pytest.fixture
def valid_email_cases() -> list[str]:
    return [
        "user@example.com",
        "first.last@domain.co.uk",
        "name+tag@sub.domain.org",
        "user123@test-domain.com",
    ]


@pytest.fixture
def invalid_email_cases() -> list[str]:
    return [
        "invalid",
        "missing@domain",
        "@nodomain.com",
        "spaces in@email.com",
        "user@.com",
        "user@domain.",
    ]


# ============================================================================
# Test Functions - Organized by Function
# ============================================================================


class TestValidateEmail:
    """Tests for validate_email function."""

    def test_validate_email_valid(self, valid_email_cases: list[str]) -> None:
        for email in valid_email_cases:
            assert validate_email(email) is True

    def test_validate_email_invalid(self, invalid_email_cases: list[str]) -> None:
        for email in invalid_email_cases:
            assert validate_email(email) is False

    def test_validate_email_empty_string(self) -> None:
        with pytest.raises(ValueError, match="Email cannot be empty"):
            validate_email("")

    def test_validate_email_none(self) -> None:
        with pytest.raises(ValueError):
            validate_email(None)  # type: ignore
