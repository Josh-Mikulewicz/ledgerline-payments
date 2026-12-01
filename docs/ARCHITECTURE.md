# Architecture

- `ledgerline/fees.py`: splits each charge into the platform fee and the merchant's net amount.
- `ledgerline/ledger.py`: double-entry ledger; every posting must sum to zero.
- `ledgerline/settlement.py`: nightly job that posts captured charges and totals merchant payouts.
- `ledgerline/money.py`: rounding and formatting helpers. Amounts are integers in minor units.
- `ledgerline/merchants.py`: merchants and their pricing tiers.
