# Payments on-call runbook

1. Acknowledge the page in PagerDuty.
2. Open the Sentry issue and note the charge IDs involved.
3. Replay the batch locally (`python scripts/replay_incident.py`).
4. Do not hand-edit ledger postings. Fix the cause, add a regression test, and rerun settlement.
5. Finance (FIN-112) requires half-up rounding for all customer money.
