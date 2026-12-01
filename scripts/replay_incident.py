"""Replay the charges from the failed 2026-11-30 settlement run (incident SENTRY-4821).

Usage: python scripts/replay_incident.py
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ledgerline.settlement import Charge, run_settlement  # noqa: E402

batch = json.loads((pathlib.Path(__file__).parent / "settlement_batch_2026-11-30.json").read_text())
charges = [Charge(**c) for c in batch["charges"]]
print(f"Replaying {len(charges)} charges from settlement batch {batch['batch_id']}...")
payouts = run_settlement(charges)
print("Settlement succeeded:", payouts)
