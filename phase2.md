# Phase 2 — Strategy Feature Engineering

## Objective

Turn normalized lap/session data into strategy-ready features.

## Add Tables

```text
fact_pit_stops
fact_cautions
fact_restarts
fact_stints_enriched
driver_event_summary
track_strategy_profile
```

## Core Features

```text
green_flag_lap_time
caution_lap_indicator
restart_lap_indicator
pit_loss_seconds
undercut_delta
overcut_delta
track_position_gain_loss
traffic_adjusted_pace
rolling_5_lap_avg
rolling_10_lap_avg
stint_degradation_slope
stint_degradation_curve
```

## First Models

```text
pit stop detection
caution segment detection
restart identification
stint segmentation
green-flag pace normalization
driver/team/session baselines
```

## Definition of Success

```text
Given one race,
I can reconstruct each driver’s stint sequence,
pit timing,
caution exposure,
restart exposure,
and green-flag pace profile.
```