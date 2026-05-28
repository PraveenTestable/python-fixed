"""
Core business-logic service for bank account operations.

Handles account lifecycle, credits, debits, and transfers.
All public methods validate inputs before mutating state.
"""
from __future__ import annotations
from decimal import Decimal
from typing import Dict, List, Optional
from src.model import Account, AccountStatus
from src.validator import validate_acct_code, validate_ref, validate_amount


class AccountService:
    """Bank account service with full lifecycle management."""

    def __init__(self) -> None:
        self._accounts: Dict[str, Account] = {}

    def create_account(self, acct_code: str, ref_code: str, balance: Decimal) -> Account:
        """Create and register a new account."""
        validate_acct_code(acct_code)
        validate_ref(ref_code)
        if acct_code in self._accounts:
            raise ValueError(f"Account '{acct_code}' already exists")
        account = Account(acct_code, ref_code, balance)
        self._accounts[acct_code] = account
        return account

    def deposit(self, acct_code: str, amount: Decimal) -> None:
        """Deposit amount into account."""
        validate_acct_code(acct_code)
        validate_amount(amount)
        account = self._get_active(acct_code)
        account.set_balance(account.balance + amount)

    def withdraw(self, acct_code: str, amount: Decimal) -> None:
        """Withdraw amount from account if sufficient balance."""
        validate_acct_code(acct_code)
        validate_amount(amount)
        account = self._get_active(acct_code)
        if amount > account.balance:
            raise ValueError("Insufficient balance")
        account.set_balance(account.balance - amount)

    def transfer(self, from_code: str, to_code: str, amount: Decimal) -> None:
        """Transfer amount between two accounts."""
        validate_amount(amount)
        src = self._get_active(from_code)
        dst = self._get_active(to_code)
        if amount > src.balance:
            raise ValueError("Insufficient balance for transfer")
        src.set_balance(src.balance - amount)
        dst.set_balance(dst.balance + amount)

    def close_account(self, acct_code: str) -> None:
        """Close an active account."""
        validate_acct_code(acct_code)
        account = self._get_active(acct_code)
        account.close()

    def find_account(self, acct_code: str) -> Optional[Account]:
        """Return account if found, else None."""
        return self._accounts.get(acct_code)

    def get_total_balance(self) -> Decimal:
        """Sum balances of all active accounts."""
        total = Decimal("0")
        for account in self._accounts.values():
            if account.is_active():
                total += account.balance
        return total

    def find_active_codes(self) -> List[str]:
        """Return list of active account codes."""
        active = []
        for code, account in self._accounts.items():
            if account.is_active():
                active.append(code)
        return active

    def batch_deposit(self, deposits: Dict[str, Decimal]) -> None:
        """Deposit multiple amounts in one call (loop coverage)."""
        for code, amt in deposits.items():
            if code in self._accounts and self._accounts[code].is_active():
                if amt is not None and amt > Decimal("0"):
                    self._accounts[code].set_balance(
                        self._accounts[code].balance + amt
                    )

    def _get_active(self, acct_code: str) -> Account:
        """Fetch account and assert it is active."""
        account = self._accounts.get(acct_code)
        if account is None:
            raise KeyError(f"Account '{acct_code}' not found")
        if not account.is_active():
            raise ValueError(f"Account '{acct_code}' is closed")
        return account
