"""Double-entry ledger. Every posting must balance to zero."""

from dataclasses import dataclass, field
from typing import List

from .fees import FeeSplit
from .money import format_minor


class LedgerImbalanceError(Exception):
    """Raised when the entries of a posting do not sum to zero."""


@dataclass(frozen=True)
class Entry:
    account: str
    amount: int  # positive = debit, negative = credit


@dataclass
class Ledger:
    postings: List[List[Entry]] = field(default_factory=list)

    def post(self, entries: List[Entry], reference: str) -> None:
        total = sum(e.amount for e in entries)
        if total != 0:
            raise LedgerImbalanceError(
                f"posting {reference} is out of balance by {format_minor(total)}: "
                + ", ".join(f"{e.account}={e.amount}" for e in entries)
            )
        self.postings.append(entries)

    def post_charge(self, charge_id: str, merchant_id: str, split: FeeSplit) -> None:
        self.post(
            [
                Entry("cash:clearing", split.gross),
                Entry(f"payable:merchant:{merchant_id}", -split.net),
                Entry("revenue:processing_fees", -split.fee),
            ],
            reference=charge_id,
        )

    def balance(self, account: str) -> int:
        return sum(e.amount for p in self.postings for e in p if e.account == account)
