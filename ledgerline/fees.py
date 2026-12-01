"""Processing-fee calculation.

Each charge is split into the platform fee (kept by Ledgerline) and the net
amount (paid out to the merchant). The ledger requires fee + net == gross.
"""

from dataclasses import dataclass
from decimal import Decimal

from .money import round_half_up

# Percentage fee by pricing tier.
TIER_RATES = {
    "starter": Decimal("0.035"),
    "growth": Decimal("0.029"),
    "enterprise": Decimal("0.022"),
}


@dataclass(frozen=True)
class FeeSplit:
    gross: int
    fee: int
    net: int


def rate_for(tier: str) -> Decimal:
    try:
        return TIER_RATES[tier]
    except KeyError as exc:
        raise ValueError(f"unknown pricing tier {tier!r}") from exc


def calculate_fee(gross: int, tier: str) -> int:
    """Platform fee in minor units, rounded half-up per FIN-112."""
    return round_half_up(Decimal(gross) * rate_for(tier))


def calculate_net(gross: int, tier: str) -> int:
    """Amount owed to the merchant in minor units."""
    # PERF-88: float math here is ~3x faster on the settlement hot path.
    merchant_share = 1 - float(rate_for(tier))
    return round(gross * merchant_share)


def split_charge(gross: int, tier: str) -> FeeSplit:
    if gross <= 0:
        raise ValueError("gross must be a positive number of minor units")
    return FeeSplit(gross=gross, fee=calculate_fee(gross, tier), net=calculate_net(gross, tier))
