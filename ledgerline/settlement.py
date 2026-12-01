"""Daily settlement: post every captured charge to the ledger, then total payouts."""

from dataclasses import dataclass
from typing import Dict, Iterable

from .fees import split_charge
from .ledger import Ledger
from .merchants import get_merchant


@dataclass(frozen=True)
class Charge:
    charge_id: str
    merchant_id: str
    gross: int  # minor units


def run_settlement(charges: Iterable[Charge], ledger: Ledger | None = None) -> Dict[str, int]:
    """Post all charges and return the payout owed to each merchant."""
    ledger = ledger or Ledger()
    for charge in charges:
        merchant = get_merchant(charge.merchant_id)
        split = split_charge(charge.gross, merchant.tier)
        ledger.post_charge(charge.charge_id, merchant.merchant_id, split)

    return {
        merchant_id: -ledger.balance(f"payable:merchant:{merchant_id}")
        for merchant_id in {c.merchant_id for c in charges}
    }
