"""
Immutable-identity bank account model.

Whitebox constraints:
- CC <= 2 per method
- No PII stored: holder_ref is an opaque reference code
- Input validation on every mutating method
"""
from __future__ import annotations
from decimal import Decimal
from enum import Enum


class AccountStatus(Enum):
    """Account lifecycle states."""
    ACTIVE = "ACTIVE"
    CLOSED = "CLOSED"


class Account:
    """
    Bank account entity.

    Attributes:
        acct_code: unique opaque account reference
        ref_code:  opaque holder reference (non-PII)
        balance:   current balance (non-negative)
        status:    ACTIVE or CLOSED
    """

    def __init__(self, acct_code: str, ref_code: str, balance: Decimal) -> None:
        if not acct_code:
            raise ValueError("acct_code must not be empty")
        if not ref_code:
            raise ValueError("ref_code must not be empty")
        if balance < Decimal("0"):
            raise ValueError("balance must not be negative")
        self._acct_code = acct_code
        self._ref_code = ref_code
        self._balance = balance
        self._status = AccountStatus.ACTIVE

    @property
    def acct_code(self) -> str:
        """Return account code."""
        return self._acct_code

    @property
    def ref_code(self) -> str:
        """Return holder reference code."""
        return self._ref_code

    @property
    def balance(self) -> Decimal:
        """Return current balance."""
        return self._balance

    @property
    def status(self) -> AccountStatus:
        """Return account status."""
        return self._status

    def is_active(self) -> bool:
        """Return True when account is ACTIVE."""
        return self._status == AccountStatus.ACTIVE

    def set_balance(self, amount: Decimal) -> None:
        """Set balance to amount (non-negative)."""
        if amount < Decimal("0"):
            raise ValueError("balance must not be negative")
        self._balance = amount

    def close(self) -> None:
        """Mark account as CLOSED."""
        self._status = AccountStatus.CLOSED

    def __repr__(self) -> str:
        return f"Account(acct_code={self._acct_code!r}, balance={self._balance}, status={self._status.value})"
