"""Unit tests for AccountService — covers statement, branch, loop, and exception paths."""
import pytest
from decimal import Decimal
from src.service import AccountService

ACCT_A = "SVC-001"
ACCT_B = "SVC-002"
REF_A = "CODE-A"
REF_B = "CODE-B"


class TestCreateAccount:
    def setup_method(self):
        self.svc = AccountService()

    def test_create_returns_active_account(self):
        a = self.svc.create_account(ACCT_A, REF_A, Decimal("500"))
        assert a.acct_code == ACCT_A
        assert a.is_active()

    def test_duplicate_raises(self):
        self.svc.create_account(ACCT_A, REF_A, Decimal("100"))
        with pytest.raises(ValueError):
            self.svc.create_account(ACCT_A, REF_B, Decimal("50"))

    def test_invalid_code_raises(self):
        with pytest.raises(ValueError):
            self.svc.create_account("", REF_A, Decimal("100"))


class TestDeposit:
    def setup_method(self):
        self.svc = AccountService()
        self.svc.create_account(ACCT_A, REF_A, Decimal("100"))

    def test_deposit_increases_balance(self):
        self.svc.deposit(ACCT_A, Decimal("50"))
        assert self.svc.find_account(ACCT_A).balance == Decimal("150")

    def test_zero_amount_raises(self):
        with pytest.raises(ValueError):
            self.svc.deposit(ACCT_A, Decimal("0"))

    def test_unknown_account_raises(self):
        with pytest.raises(KeyError):
            self.svc.deposit("NONE", Decimal("10"))


class TestWithdraw:
    def setup_method(self):
        self.svc = AccountService()
        self.svc.create_account(ACCT_A, REF_A, Decimal("100"))

    def test_withdraw_decreases_balance(self):
        self.svc.withdraw(ACCT_A, Decimal("40"))
        assert self.svc.find_account(ACCT_A).balance == Decimal("60")

    def test_overdraft_raises(self):
        with pytest.raises(ValueError):
            self.svc.withdraw(ACCT_A, Decimal("200"))

    def test_withdraw_from_closed_raises(self):
        self.svc.close_account(ACCT_A)
        with pytest.raises(ValueError):
            self.svc.withdraw(ACCT_A, Decimal("10"))


class TestTransfer:
    def setup_method(self):
        self.svc = AccountService()
        self.svc.create_account(ACCT_A, REF_A, Decimal("200"))
        self.svc.create_account(ACCT_B, REF_B, Decimal("50"))

    def test_transfer_moves_funds(self):
        self.svc.transfer(ACCT_A, ACCT_B, Decimal("100"))
        assert self.svc.find_account(ACCT_A).balance == Decimal("100")
        assert self.svc.find_account(ACCT_B).balance == Decimal("150")

    def test_insufficient_funds_raises(self):
        with pytest.raises(ValueError):
            self.svc.transfer(ACCT_A, ACCT_B, Decimal("500"))


class TestBatchDeposit:
    def setup_method(self):
        self.svc = AccountService()
        self.svc.create_account(ACCT_A, REF_A, Decimal("100"))
        self.svc.create_account(ACCT_B, REF_B, Decimal("50"))

    def test_empty_dict_no_change(self):
        self.svc.batch_deposit({})
        assert self.svc.find_account(ACCT_A).balance == Decimal("100")

    def test_single_deposit(self):
        self.svc.batch_deposit({ACCT_A: Decimal("25")})
        assert self.svc.find_account(ACCT_A).balance == Decimal("125")

    def test_multiple_deposits(self):
        self.svc.batch_deposit({ACCT_A: Decimal("10"), ACCT_B: Decimal("20")})
        assert self.svc.find_account(ACCT_A).balance == Decimal("110")
        assert self.svc.find_account(ACCT_B).balance == Decimal("70")

    def test_unknown_key_skipped(self):
        self.svc.batch_deposit({"UNKNOWN": Decimal("99")})


class TestGetTotalBalance:
    def setup_method(self):
        self.svc = AccountService()

    def test_empty_service_returns_zero(self):
        assert self.svc.get_total_balance() == Decimal("0")

    def test_sums_active_only(self):
        self.svc.create_account(ACCT_A, REF_A, Decimal("300"))
        self.svc.create_account(ACCT_B, REF_B, Decimal("150"))
        self.svc.close_account(ACCT_B)
        assert self.svc.get_total_balance() == Decimal("300")


class TestFindActiveCodes:
    def setup_method(self):
        self.svc = AccountService()

    def test_empty_returns_empty_list(self):
        assert self.svc.find_active_codes() == []

    def test_returns_only_active(self):
        self.svc.create_account(ACCT_A, REF_A, Decimal("100"))
        self.svc.create_account(ACCT_B, REF_B, Decimal("50"))
        self.svc.close_account(ACCT_B)
        codes = self.svc.find_active_codes()
        assert ACCT_A in codes
        assert ACCT_B not in codes
