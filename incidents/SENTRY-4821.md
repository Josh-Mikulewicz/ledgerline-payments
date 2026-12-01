# SENTRY-4821: LedgerImbalanceError in daily settlement

- **Project:** ledgerline-settlement (production)
- **First seen:** 2026-11-30 02:14 UTC  **Last seen:** 2026-11-30 02:14 UTC
- **Events:** 1  **Users affected:** 1 merchant (m_1001, Northwind Analytics)
- **Impact:** The nightly US settlement batch `stl_2026-11-30_us` aborted. No merchant payouts were sent for 41 charges.
- **Paged:** payments on-call (PagerDuty P2)

## Exception

```
ledgerline.ledger.LedgerImbalanceError: posting ch_90417 is out of balance by -0.01 USD:
cash:clearing=2500, payable:merchant:m_1001=-2428, revenue:processing_fees=-73
```

## Stack trace

```
File "scripts/replay_incident.py", line 17, in <module>
    payouts = run_settlement(charges)
File "ledgerline/settlement.py", line 24, in run_settlement
    ledger.post_charge(charge.charge_id, merchant.merchant_id, split)
File "ledgerline/ledger.py", line 34, in post_charge
    self.post(
File "ledgerline/ledger.py", line 27, in post
    raise LedgerImbalanceError(
```

## Breadcrumbs

- 02:14:03 settlement started, batch=stl_2026-11-30_us, charges=41
- 02:14:03 posted 27 charges
- 02:14:03 ERROR posting ch_90417 (merchant m_1001, tier growth, gross 2500)
- 02:14:03 settlement aborted

## Reproduce

```
python scripts/replay_incident.py
```
