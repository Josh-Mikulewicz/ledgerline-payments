# Ledgerline payments core

Ledgerline is a **fictional** B2B payments company. This repository is a small, self-contained demo codebase used to show an AI agent taking a production incident from alert to a reviewed fix.

```
pip install pytest
python -m pytest          # all tests pass
python scripts/replay_incident.py   # reproduces incident SENTRY-4821
```

See `docs/ARCHITECTURE.md` and `docs/ON_CALL.md`. The open incident is in `incidents/SENTRY-4821.md`. The agent that responds to incidents is described in `docs/INCIDENT_RESPONDER.md`.
