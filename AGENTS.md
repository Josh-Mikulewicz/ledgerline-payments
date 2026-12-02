# AGENTS.md

Guidance for AI agents working in this repository.

Ledgerline's payments core calculates fees, posts them to a double-entry ledger, and runs the nightly settlement job. `docs/ARCHITECTURE.md` describes each module. `docs/ON_CALL.md` is the on-call runbook.

## Commands

```
pip install pytest                   # the only dependency; needs Python 3.10 or newer
python -m pytest                     # run the full test suite
python scripts/replay_incident.py    # replay the settlement batch from an incident
```

## Facts about the code

- Amounts are integers in minor units (cents for USD).
- Every ledger posting must sum to zero, so for each charge `fee + net == gross`.
- Finance policy FIN-112: every rounding of customer money is half-up. The helper is `round_half_up` in `ledgerline/money.py`.

## Handling a production incident

Incident reports are in `incidents/`. Work through these steps in order.

1. **Reproduce it first.** Run the reproduce command from the incident report and confirm that the error matches the report. If you cannot reproduce it, stop and report what you ran and what you saw.
2. **Find the root cause before changing code.** Follow the stack trace back to the code that produces the wrong value, not just to the line that raises. You should be able to state the cause in one or two sentences and say why the existing tests missed it.
3. **Never hand-edit ledger postings.** Do not change posted entries, the replay data, or the balance check to get a batch through. Fix the cause, and let settlement be rerun.
4. **Follow the FIN-112 rounding policy.** Round customer money half-up, using `round_half_up`. A fix that balances the ledger but rounds any other way is wrong.
5. **Add a regression test.** Put it under `tests/`, use the values from the incident, and confirm that it fails before the fix and passes after.
6. **Run the full test suite before opening a pull request.** `python -m pytest` must pass, and the reproduce command from step 1 must now succeed.

## Pull requests

- Never push to `main`. Work on a branch and open a pull request. A human reviews and merges it.
- Change only what the fix needs.
- In the description, give the root cause, the fix, and the commands you ran with their output.

When an issue gets the label `incident`, the incident responder applies these rules by following `docs/INCIDENT_RESPONDER.md`.
