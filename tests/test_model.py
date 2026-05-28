"""Unit tests for Account model and AccountStatus."""
import pytest
from decimal import Decimal
from src.model import Account, AccountStatus


class TestAccountConstructor:
    def test_valid_args_creates_active_account(self):
        a = Account("T-01", "REF-A", Decimal("100"))
        assert a.acct_code == "T-01"
        assert a.ref_code == "REF-A"
        assert a.balance == Decimal("100")
        assert a.status == AccountStatus.ACTIVE
        assert a.is_active()

    def test_empty_code_raises(self):
        with pytest.raises(ValueError):
            Account("", "REF-A", Decimal("100"))

    def test_empty_ref_raises(self):
        with pytest.raises(ValueError):
            Account("T-01", "", Decimal("100"))

    def test_negative_balance_raises(self):
        with pytest.raises(ValueError):
            Account("T-01", "REF-A", Decimal("-1"))

    def test_zero_balance_allowed(self):
        a = Account("T-01", "REF-A", Decimal("0"))
        assert a.balance == Decimal("0")


class TestAccountMutations:
    def setup_method(self):
        self.account = Account("T-01", "REF-A", Decimal("200"))

    def test_set_balance_positive(self):
        self.account.set_balance(Decimal("300"))
        assert self.account.balance == Decimal("300")

    def test_set_balance_negative_raises(self):
        with pytest.raises(ValueError):
            self.account.set_balance(Decimal("-10"))

    def test_close_changes_status(self):
        self.account.close()
        assert self.account.status == AccountStatus.CLOSED
        assert not self.account.is_active()

    def test_repr_contains_code(self):
        assert "T-01" in repr(self.account)
