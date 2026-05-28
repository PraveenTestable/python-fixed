"""Unit tests for Validator utility functions."""
import pytest
from decimal import Decimal
from src.validator import (
    validate_acct_code, validate_ref, validate_amount,
    sanitise, MAX_CODE_LENGTH, MAX_REF_LENGTH
)


class TestValidateAcctCode:
    def test_valid_code_passes(self):
        validate_acct_code("ACC-001")

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            validate_acct_code("")

    def test_none_raises(self):
        with pytest.raises(ValueError):
            validate_acct_code(None)

    def test_at_max_length_passes(self):
        validate_acct_code("A" * MAX_CODE_LENGTH)

    def test_over_max_length_raises(self):
        with pytest.raises(ValueError):
            validate_acct_code("A" * (MAX_CODE_LENGTH + 1))

    def test_special_chars_raises(self):
        with pytest.raises(ValueError):
            validate_acct_code("ACC 001!")


class TestValidateRef:
    def test_valid_ref_passes(self):
        validate_ref("REF-X")

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            validate_ref("")

    def test_at_max_length_passes(self):
        validate_ref("R" * MAX_REF_LENGTH)

    def test_over_max_length_raises(self):
        with pytest.raises(ValueError):
            validate_ref("R" * (MAX_REF_LENGTH + 1))


class TestValidateAmount:
    def test_positive_passes(self):
        validate_amount(Decimal("0.01"))

    def test_zero_raises(self):
        with pytest.raises(ValueError):
            validate_amount(Decimal("0"))

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            validate_amount(Decimal("-5"))

    def test_none_raises(self):
        with pytest.raises(ValueError):
            validate_amount(None)


class TestSanitise:
    def test_clean_string_unchanged(self):
        assert sanitise("Hello World") == "Hello World"

    def test_strips_special_chars(self):
        result = sanitise("Hello<script>")
        assert "<" not in result
        assert ">" not in result

    def test_none_returns_empty(self):
        assert sanitise(None) == ""
