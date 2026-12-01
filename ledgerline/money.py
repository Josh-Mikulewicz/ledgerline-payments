"""Money helpers. All amounts are integers in minor units (cents for USD)."""

from decimal import Decimal, ROUND_HALF_UP

MINOR_UNITS = {"USD": 2, "EUR": 2, "GBP": 2, "CAD": 2}


def round_half_up(value: Decimal) -> int:
    """Round a Decimal amount of minor units to a whole number, half away from zero.

    Finance policy (FIN-112): every rounding of customer money uses half-up.
    """
    return int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def format_minor(amount_minor: int, currency: str = "USD") -> str:
    places = MINOR_UNITS[currency]
    major = Decimal(amount_minor) / (Decimal(10) ** places)
    return f"{major:.{places}f} {currency}"
