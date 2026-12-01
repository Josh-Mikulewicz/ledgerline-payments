"""Merchant records and pricing tiers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Merchant:
    merchant_id: str
    name: str
    tier: str  # "starter" | "growth" | "enterprise"
    currency: str = "USD"


# A tiny in-memory directory so the demo has no external dependencies.
MERCHANTS = {
    "m_1001": Merchant("m_1001", "Northwind Analytics", "growth"),
    "m_1002": Merchant("m_1002", "Bluebird Clinics", "starter"),
    "m_1003": Merchant("m_1003", "Contoso Logistics", "enterprise"),
}


def get_merchant(merchant_id: str) -> Merchant:
    try:
        return MERCHANTS[merchant_id]
    except KeyError as exc:
        raise LookupError(f"unknown merchant {merchant_id}") from exc
