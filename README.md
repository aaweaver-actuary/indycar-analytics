# IndyCar Analytics

This repository now starts Phase 1 with a local-first package skeleton for historical IndyCar analytics work.

## Phase 1 Foundation

The current package exposes a CLI seam and typed contracts for raw session metadata and storage partitioning. The command bodies are placeholders by design so later slices can implement ingestion, normalization, marts, and reporting without changing the package shape.

## CLI

Run the CLI help with:

```bash
PYTHONPATH=src python -m indycar_analytics.cli --help
```

The current Phase 1 command surface is:

- `ingest`
- `normalize`
- `build-marts`
- `report`

## Package Layout

```text
src/indycar_analytics/
  __init__.py
  __main__.py
  cli.py
  ingest.py
  models.py
  normalize.py
  storage.py
```
