# IndyCar Analytics — Phase 1 Pipeline Sketch

## Objective

Create a repeatable local analytics pipeline for IndyCar session data:

```text
Python ingestion → raw Parquet → DuckDB → dbt transforms → analysis notebooks
```

Core goals:

- Historical session ingestion
- Reproducible warehouse
- Lap-level analytics
- Stint reconstruction
- Strategy modeling foundation

This is intentionally NOT a full telemetry platform yet.

---

# Data Sources

## Initial Source

- `indycarpy`
  - Scrapes official IndyCar timing/session data
  - Includes races, practices, qualifying, warmups

Potential later additions:

- Official IndyCar leaderboard endpoints
- Sportradar API
- Timing/scanner/radio feeds
- Live telemetry streams

---

# Suggested Stack

## Core

```text
Python
DuckDB
Parquet
dbt
Pandas
PyArrow
```

## Optional Later

```text
Polars
Dagster
Prefect
Streamlit
Grafana
Monte Carlo simulation engine
Live Bayesian updater
```

---

# Project Layout

```text
indycar-analytics/
  pyproject.toml
  README.md

  data/
    raw/
    normalized/
    warehouse.duckdb

  src/
    indycar_analytics/
      __init__.py
      ingest.py
      models.py
      storage.py
      normalize.py
      cli.py

  dbt/
    dbt_project.yml

    models/
      staging/
        stg_laps.sql
        stg_sessions.sql
        stg_results.sql

      marts/
        fact_laps.sql
        fact_stints.sql
        fact_sessions.sql
        dim_drivers.sql
        dim_teams.sql
        dim_tracks.sql

  notebooks/
    01_lap_pace_eda.ipynb
    02_stint_detection.ipynb

  tests/
    test_normalize.py
    test_storage.py
```

---

# Environment Setup

## Create Project

```bash
uv init indycar-analytics
```

## Install Dependencies

```bash
uv add pandas pyarrow duckdb pydantic typer rich pytest
uv add indycarpy
```

---

# Phase 1 Warehouse Design

## Raw Layer

Raw layer should remain minimally transformed.

Partition by:

```text
season
event
session_type
```

Example:

```text
data/raw/
  season=2026/
    event=Indy_500/
      session_type=practice/
        records.parquet
```

---

# Core Tables

## fact_laps

```text
season
event_name
track
session_type
session_date
driver
car_number
team
lap_number
lap_time_seconds
lap_speed_mph
position
gap_to_leader
interval_to_ahead
flag_state
pit_lap_indicator
source
ingested_at
```

---

## fact_stints

```text
season
event_name
session_type
driver
car_number
stint_number
start_lap
end_lap
stint_laps
avg_lap_time_seconds
best_lap_time_seconds
lap_time_degradation_slope
pit_in_lap
pit_out_lap
caution_laps_in_stint
```

---

## fact_sessions

```text
season
event_name
track
session_type
session_start_time
session_end_time
total_laps
green_laps
caution_laps
winner_or_p1
source
```

---

# CLI Design

## Commands

```bash
indycar ingest --season 2026

indycar normalize --season 2026

indycar build-marts

indycar report --event "Sonsio Grand Prix"
```

---

# Pydantic Models

## Example

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


SessionType = Literal[
    "race",
    "qualifying",
    "practice",
    "warmup",
]


class RawSessionRecord(BaseModel):
    season: int
    event_name: str
    session_type: SessionType
    source: str

    ingested_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
```

---

# Raw Parquet Writer

```python
from pathlib import Path

import pandas as pd


def write_raw_parquet(
    df: pd.DataFrame,
    path: Path,
) -> None:
    """
    Persist dataframe to Parquet.
    """

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_parquet(
        path,
        index=False,
    )
```

---

# Session Ingestion Sketch

```python
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def ingest_session(
    season: int,
    event_name: str,
    session_type: str,
    output_dir: Path,
) -> Path:
    """
    Fetch one IndyCar session and persist it as raw Parquet.

    Replace placeholder logic with actual indycarpy integration.
    """

    ingested_at = datetime.now(timezone.utc)

    #
    # Placeholder for actual indycarpy fetch.
    #
    # Example intent:
    #
    # df = indycarpy.get_session_records(
    #     season=season,
    #     event=event_name,
    #     session=session_type,
    # )
    #

    df = pd.DataFrame()

    df["season"] = season
    df["event_name"] = event_name
    df["session_type"] = session_type
    df["source"] = "indycarpy"
    df["ingested_at"] = ingested_at

    out_path = (
        output_dir
        / f"season={season}"
        / f"event={event_name.replace(' ', '_')}"
        / f"session_type={session_type}"
        / "records.parquet"
    )

    write_raw_parquet(
        df=df,
        path=out_path,
    )

    return out_path
```

---

# DuckDB Raw View

```sql
CREATE OR REPLACE VIEW raw_laps AS

SELECT *
FROM read_parquet(
    'data/raw/**/*.parquet',
    union_by_name = true
);
```

---

# dbt Staging Model Example

## stg_laps.sql

```sql
select
    cast(season as integer) as season,

    event_name,

    lower(session_type) as session_type,

    driver,

    car_number,

    cast(lap_number as integer) as lap_number,

    cast(lap_time_seconds as double)
        as lap_time_seconds,

    cast(lap_speed_mph as double)
        as lap_speed_mph,

    source,

    ingested_at

from {{ source('raw', 'laps') }}

where lap_time_seconds is not null
```

---

# Initial Analytical Queries

## Graham Pace vs Field

```sql
select
    event_name,
    session_type,
    lap_number,
    lap_time_seconds,

    lap_time_seconds
      - min(lap_time_seconds) over (
          partition by
              event_name,
              session_type,
              lap_number
        ) as delta_to_best_same_lap

from fact_laps

where driver ilike '%Rahal%'

order by
    event_name,
    session_type,
    lap_number
```

---

# First Useful Analytics

## Initial Metrics

```text
driver pace by lap
rolling 5-lap pace
lap degradation by stint
pit-stop detection
green-flag pace
caution-adjusted pace
RLL intra-team comparisons
```

---

# Explicit Non-Goals for Phase 1

Do NOT build yet:

```text
live telemetry ingestion
real-time race simulation
radio transcription
video parsing
distributed compute
dashboarding
Bayesian live updating
commercial API integrations
```

The goal is a stable reproducible historical warehouse first.

---

# Recommended First Milestone

## Definition of Success

```text
Given a season and event,
I can ingest all sessions,
build normalized lap/stint tables,
and generate a Graham/RLL pace report
with a single CLI command.
```
