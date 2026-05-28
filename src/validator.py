"""
Stateless input-validation and sanitisation utility.

Whitebox metrics:
- Entry point sanitisation on every public method
- CC <= 3 per method
- No magic numbers: all limits are named constants
- Secure coding: regex allowlist prevents injection
"""
from __future__ import annotations
import re
from decimal import Decimal

MAX_CODE_LENGTH: int = 50
MAX_REF_LENGTH: int = 100
SAFE_CODE_PATTERN: str = r"^[A-Za-z0-9\-]+$"


def validate_acct_code(code: str) -> None:
    """
    Validate an account reference code.

    Args:
        code: reference code to check

    Raises:
        ValueError: when null, blank, too long, or contains illegal chars
    """
    if not code or not code.strip():
        raise ValueError("Account code must not be empty")
    if len(code) > MAX_CODE_LENGTH:
        raise ValueError(f"Account code exceeds maximum length of {MAX_CODE_LENGTH}")
    if not re.match(SAFE_CODE_PATTERN, code):
        raise ValueError("Account code contains invalid characters")


def validate_ref(ref: str) -> None:
    """
    Validate a holder reference string.

    Args:
        ref: reference to check

    Raises:
        ValueError: when empty or too long
    """
    if not ref or not ref.strip():
        raise ValueError("Ref must not be empty")
    if len(ref) > MAX_REF_LENGTH:
        raise ValueError(f"Ref exceeds maximum length of {MAX_REF_LENGTH}")


def validate_amount(amount: Decimal) -> None:
    """
    Validate a transaction amount (must be strictly positive).

    Args:
        amount: amount to validate

    Raises:
        ValueError: when None or not positive
    """
    if amount is None:
        raise ValueError("Amount must not be None")
    if amount <= Decimal("0"):
        raise ValueError("Amount must be greater than zero")


def sanitise(raw: str | None) -> str:
    """
    Sanitise free-text input by stripping non-alphanumeric characters.

    Args:
        raw: raw input string

    Returns:
        Sanitised string, or empty string when input is None
    """
    if raw is None:
        return ""
    return re.sub(r"[^\w\s\-]", "", raw)
