# Phase 4 — Live Race Updating

## Objective

Update race outcome probabilities during a live event.

## Live Inputs

```text
current running order
lap number
lap times
pit status
stint age
caution status
fuel window estimate
push-to-pass remaining
track position
```

## Core Process

```text
ingest live timing snapshot
update driver pace estimates
update stint degradation estimates
update pit window feasibility
simulate remaining race paths
publish expected finish distribution
```

## Modeling Pattern

```text
prior from historical track/session model
likelihood from live lap data
posterior race-state estimate
Monte Carlo forward simulation
```

## Outputs

```text
current win probability
top 5 probability
top 10 probability
expected finish position
pit now vs stay out comparison
caution sensitivity
restart risk
```

## Definition of Success

```text
During a race,
I can refresh probabilities every lap
and explain which drivers gained or lost strategic equity.
```