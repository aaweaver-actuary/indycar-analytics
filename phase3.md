# Phase 3 — Historical Strategy Modeling

## Objective

Estimate how race outcomes depend on strategy decisions under uncertainty.

## Modeling Targets

```text
caution probability by lap
pit timing expected value
restart position volatility
green-flag overtake probability
fuel window constraints
tire degradation impact
track position value
```

## Candidate Models

```text
survival model for caution timing
Bayesian hierarchical model for degradation
ordinal/logit model for restart position changes
Monte Carlo race simulator
pit-window optimizer
track-specific strategy model
```

## Useful Outputs

```text
expected finish distribution
probability of top 5 / top 10
expected position gain from pit timing
caution-adjusted strategy value
driver-specific restart risk
track-specific undercut/overcut strength
```

## Definition of Success

```text
Before a race,
I can simulate plausible race paths
and compare candidate pit strategies
under caution, tire, fuel, and restart uncertainty.
```