# Planning Artifact

## Objective

- Deliver a local-first IndyCar analytics platform in four ordered phases: build a reproducible historical data pipeline, derive strategy-ready race features, add historical strategy simulation, and then extend the system into lap-by-lap live race probability updates with explainable outputs.

## Source Documents

- `phase1.md`
- `phase2.md`
- `phase3.md`
- `phase4.md`

## Assumptions

- The current repository is still near the beginning of Phase 1 and does not yet contain the full ingestion, warehouse, dbt, CLI, test, or notebook structure described in the docs.
- Historical race/session data is the required foundation for every later phase; live updating work should not begin until the historical warehouse and simulator are trustworthy.
- DuckDB, Parquet, and Python remain the core implementation stack unless a later technical constraint forces a change.
- Phase outputs should be incremental and usable on their own; each phase should leave behind executable commands, tests, and analysis artifacts rather than only code.
- The first production-quality success criterion is local reproducibility, not cloud deployment, distributed systems, or dashboards.

## Non-Goals

- Building a full telemetry platform in Phase 1.
- Implementing commercial API integrations, radio transcription, video parsing, or distributed compute before the historical warehouse is stable.
- Starting live Bayesian race updating before historical strategy features and simulations exist.
- Optimizing for polished visualization or dashboard delivery before model correctness and reproducibility are validated.

## Constraints

- Work must respect the phase order implied by the source documents: Phase 1 enables Phase 2, Phase 2 enables Phase 3, and Phase 3 enables Phase 4.
- Each phase must have a concrete user-visible success condition, not just internal model completion.
- The plan should favor local, reproducible workflows and artifact generation over infrastructure-heavy solutions.
- Modeling work must remain explainable enough to support the final Phase 4 requirement of showing why drivers gained or lost strategic equity.
- Live-race outputs must refresh every lap, which creates latency and operational simplicity constraints on the eventual simulation/update loop.

## Plan Summary

- Build a durable historical data backbone first: ingestion, normalized storage, DuckDB access, dbt marts, and CLI entry points.
- Add race-structure reconstruction next: pit stops, cautions, restarts, stints, and pace features that describe strategy context at lap and stint level.
- Use those features to build a historical simulator and decision models for pit timing, cautions, restarts, degradation, and expected finish distributions.
- Only after the simulator is credible should the system move into live updates, posterior race-state estimation, per-lap probability refresh, and strategic explanation outputs.
- Treat testing, documentation, and benchmark datasets as continuous cross-phase work so later modeling is grounded in repeatable evidence.

## Execution Plan

### Step 1: Establish the Phase 1 project skeleton

- Objective: Create the directory layout, package structure, dependency baseline, and development workflow described in the pipeline sketch.
- Source evidence: `phase1.md` project layout, suggested stack, environment setup, and CLI design sections.
- Actions:
  - Add the missing source modules for ingestion, normalization, storage, models, and CLI.
  - Create the `data/`, `dbt/`, `tests/`, and `notebooks/` directories described by the Phase 1 layout.
  - Align `pyproject.toml` dependencies with the required stack: pandas, pyarrow, duckdb, pydantic, typer, rich, pytest, and `indycarpy`.
  - Define a repeatable local setup flow in the README or make targets.
- Dependencies: Existing repository root, Python environment, and package manager setup.
- Expected output: A runnable local project skeleton matching the intended architecture.
- Validation: Fresh setup succeeds locally; the package imports cleanly; placeholder CLI commands exist and return help output.
- Risks or blockers: `indycarpy` interface uncertainty, missing dependency constraints, or mismatch between doc layout and current repo state.

### Step 2: Define stable raw ingestion contracts

- Objective: Create typed interfaces and raw-storage rules for ingesting historical IndyCar session data into Parquet.
- Source evidence: `phase1.md` data sources, raw layer partitioning, Pydantic model example, and ingestion sketch.
- Actions:
  - Define Pydantic models for raw session records, session metadata, and ingestion provenance.
  - Implement an ingestion interface that isolates the external data-source adapter from internal storage contracts.
  - Implement raw Parquet writers with partitioning by season, event, and session type.
  - Capture ingest timestamps, source identifiers, and file naming conventions consistently.
  - Seed fixture inputs or mocks for development and tests in case live scraping is unstable.
- Dependencies: Step 1 package structure and dependency installation.
- Expected output: Raw historical session files persisted in a predictable Parquet layout.
- Validation: Ingesting one known session produces a partitioned Parquet file with required columns and metadata.
- Risks or blockers: External source inconsistency, undocumented fields, and event naming normalization issues.

### Step 3: Implement normalization and warehouse loading

- Objective: Convert minimally transformed raw session data into normalized analytical tables that can support lap-level analysis and stint reconstruction.
- Source evidence: `phase1.md` core tables, DuckDB raw view, dbt staging model, and first useful analytics sections.
- Actions:
  - Define normalized schemas for laps, sessions, results, and stints.
  - Build storage helpers that register or query Parquet data through DuckDB.
  - Add dbt sources and staging models for raw laps and related session entities.
  - Build marts for `fact_laps`, `fact_stints`, `fact_sessions`, and dimension tables for drivers, teams, and tracks.
  - Implement data-quality checks for nulls, type casting, duplicate rows, and required keys.
- Dependencies: Step 2 raw ingestion outputs.
- Expected output: Queryable DuckDB and dbt-backed analytical tables for historical sessions.
- Validation: dbt models build successfully; analytical queries against `fact_laps` and `fact_stints` return expected results on at least one event.
- Risks or blockers: Missing raw fields needed for marts, schema drift across session types, and dbt source configuration gaps.

### Step 4: Deliver the Phase 1 end-to-end CLI milestone

- Objective: Make the historical pipeline executable through a single local command flow that ingests data, builds marts, and produces an initial report.
- Source evidence: `phase1.md` CLI design, first analytical queries, explicit non-goals, and recommended first milestone.
- Actions:
  - Implement CLI commands for `ingest`, `normalize`, `build-marts`, and `report`.
  - Add one report path that demonstrates the first useful analytics, such as Graham or RLL pace comparisons and rolling pace metrics.
  - Add tests around storage, normalization, and CLI argument validation.
  - Document the command sequence and expected outputs.
- Dependencies: Steps 1 through 3.
- Expected output: A single reproducible local workflow that ingests a season or event and emits an analytical report.
- Validation: The Phase 1 success condition is met: given a season and event, all sessions can be ingested, normalized, and reported via CLI.
- Risks or blockers: Large ingest times, inconsistent source coverage for all session types, and report requirements outrunning current marts.

### Step 5: Add race-structure reconstruction tables for Phase 2

- Objective: Transform historical lap/session data into strategy-ready tables that explicitly model stints, pit stops, cautions, restarts, and event summaries.
- Source evidence: `phase2.md` add tables, core features, first models, and definition of success.
- Actions:
  - Add marts or feature tables for `fact_pit_stops`, `fact_cautions`, `fact_restarts`, `fact_stints_enriched`, `driver_event_summary`, and `track_strategy_profile`.
  - Define interfaces and schemas for each table before implementing detection logic.
  - Extend normalization logic to retain enough raw signal for event detection and pace segmentation.
  - Establish canonical join keys across drivers, events, laps, and stints.
- Dependencies: Phase 1 warehouse completeness and clean lap/session history.
- Expected output: Persistent tables that describe race structure, not just raw lap times.
- Validation: For one race, the system can reconstruct each driver's stint sequence, pit timing, caution exposure, restart exposure, and green-flag pace profile.
- Risks or blockers: Ambiguous pit markers, inconsistent caution labeling, and difficult restart boundary detection.

### Step 6: Build Phase 2 feature engineering and baseline detectors

- Objective: Generate robust strategy features and baseline models that quantify green-flag pace, degradation, traffic effects, and pit-window context.
- Source evidence: `phase2.md` core features and first models sections.
- Actions:
  - Implement pit stop detection, caution segmentation, restart identification, and stint segmentation models or rules.
  - Compute `green_flag_lap_time`, `caution_lap_indicator`, `restart_lap_indicator`, `traffic_adjusted_pace`, rolling averages, and degradation features.
  - Derive undercut, overcut, pit-loss, and track-position gain/loss metrics from reconstructed race state.
  - Calibrate feature quality against manually reviewed race samples.
  - Persist feature generation in a repeatable pipeline, not only notebooks.
- Dependencies: Step 5 race-structure tables.
- Expected output: Strategy-ready driver/race features that can feed historical simulation and decision models.
- Validation: Feature outputs are internally consistent, match spot-checked race timelines, and show usable separation between green-flag and caution conditions.
- Risks or blockers: False positive pit/caution detections, noisy lap-time normalization, and poor generalization across track types.

### Step 7: Build benchmark datasets and evaluation harnesses

- Objective: Create the reference datasets and evaluation routines needed before heavier Phase 3 modeling begins.
- Source evidence: Implied by Phase 2 success criteria and Phase 3 need for trustworthy strategy modeling inputs.
- Actions:
  - Curate a benchmark set of races across track types, caution profiles, and strategic archetypes.
  - Define evaluation reports for event detection accuracy, stint reconstruction quality, degradation fit quality, and feature sanity ranges.
  - Establish reproducible notebook or script outputs that compare derived features against known race narratives.
  - Decide pass/fail thresholds for moving from feature engineering into simulation modeling.
- Dependencies: Steps 5 and 6.
- Expected output: A verified historical benchmark pack and go/no-go criteria for simulation work.
- Validation: Benchmark reports run automatically and show acceptable detection and feature quality on representative events.
- Risks or blockers: Ground-truth scarcity and overfitting to a small set of manually reviewed races.

### Step 8: Implement Phase 3 race-outcome modeling components

- Objective: Model the uncertain events that drive race outcomes: cautions, tire degradation, restart volatility, overtakes, and fuel-window feasibility.
- Source evidence: `phase3.md` modeling targets and candidate models sections.
- Actions:
  - Implement a survival model for caution timing by lap and race context.
  - Implement a Bayesian hierarchical degradation model by driver, team, track, stint age, and session context.
  - Implement restart volatility and green-flag overtake probability models.
  - Model fuel windows, track-position value, and pit-loss tradeoffs as explicit simulator inputs.
  - Build model training and evaluation flows around the benchmark datasets from Step 7.
- Dependencies: Verified strategy features and benchmark datasets.
- Expected output: Reusable probabilistic submodels that can power race simulation.
- Validation: Backtests show reasonable calibration and ranking quality for the modeled race events and state transitions.
- Risks or blockers: Sparse data for certain tracks or caution regimes, model complexity outrunning available data, and calibration instability.

### Step 9: Build the Monte Carlo race simulator and strategy comparer

- Objective: Combine Phase 3 submodels into a forward simulator that compares candidate pit strategies and predicts finish distributions.
- Source evidence: `phase3.md` candidate models, useful outputs, and definition of success.
- Actions:
  - Define an explicit race-state object for simulation inputs and transitions.
  - Implement Monte Carlo path generation over caution timing, pit decisions, restart outcomes, tire/fuel evolution, and overtakes.
  - Add a pit-window optimizer or strategy evaluation layer that can compare pit now, stay out, undercut, and overcut scenarios.
  - Produce outputs for expected finish distribution, top-5 and top-10 probabilities, expected position gain from pit timing, and caution-adjusted strategy value.
  - Add explainability outputs that decompose which assumptions drive each strategy edge.
- Dependencies: Step 8 probabilistic submodels.
- Expected output: A pre-race strategy simulation engine and comparison workflow.
- Validation: Before a race, the system can simulate plausible race paths and compare candidate strategies under caution, fuel, tire, and restart uncertainty.
- Risks or blockers: State-space explosion, slow simulations, and weak coupling between independently trained submodels.

### Step 10: Harden the simulator for live update readiness

- Objective: Refactor the Phase 3 simulator into a form that can accept live race-state updates and return probabilities quickly enough for lap-by-lap use.
- Source evidence: Transition implied between `phase3.md` useful outputs and `phase4.md` core process and modeling pattern.
- Actions:
  - Separate historical prior estimation from live posterior updates.
  - Introduce a race-state update API that accepts current order, lap number, pit status, caution status, stint age, and pace observations.
  - Add caching, incremental recomputation, and bounded simulation settings so each lap refresh can complete in operational time.
  - Define latency budgets and minimum output set for live use.
- Dependencies: Step 9 simulator correctness and explainability.
- Expected output: A simulation service or module that is structurally ready for live snapshots.
- Validation: Replaying historical races lap by lap produces stable updates within the target refresh window.
- Risks or blockers: Simulation latency, too much coupling between model training code and runtime code, and unstable posterior updates.

### Step 11: Implement Phase 4 live race-state updating

- Objective: Update win/top-5/top-10 probabilities and expected finish every lap during a live race using both historical priors and live observations.
- Source evidence: `phase4.md` live inputs, core process, modeling pattern, outputs, and definition of success.
- Actions:
  - Build ingestion for live timing snapshots covering running order, lap number, lap times, pit status, stint age, caution state, fuel window estimates, push-to-pass remaining, and track position.
  - Update driver pace estimates and stint degradation estimates from live lap data.
  - Recompute pit-window feasibility and remaining race-path simulations after each snapshot.
  - Publish current win probability, top-5 probability, top-10 probability, expected finish, pit now versus stay out comparisons, caution sensitivity, and restart risk.
  - Persist each lap snapshot and prediction output for replay, debugging, and post-race analysis.
- Dependencies: Step 10 live-ready simulator and stable live input interfaces.
- Expected output: A lap-refreshing live race probability engine.
- Validation: During replay or live operation, probabilities refresh every lap and the outputs remain internally consistent with observed race-state changes.
- Risks or blockers: Live feed latency, missing live fields such as push-to-pass or fuel window estimates, and race-state synchronization errors.

### Step 12: Add strategic explanation and operator-facing review outputs

- Objective: Satisfy the final user-facing requirement that the system can explain which drivers gained or lost strategic equity during the race.
- Source evidence: `phase4.md` definition of success and output list.
- Actions:
  - Add a delta explanation layer that compares consecutive lap updates and attributes major probability changes to pace, pit window shifts, cautions, restart exposure, or track position changes.
  - Define concise textual or structured reasons for probability movement.
  - Add a review artifact for post-race analysis showing the largest strategic swings and their modeled causes.
  - Ensure explanations are derived from modeled components rather than hand-written heuristics where possible.
- Dependencies: Step 11 live outputs and Step 9 simulator decomposition.
- Expected output: Explainable strategy equity changes alongside live probability updates.
- Validation: On historical replay, major race swings produce plausible and traceable explanations that match race context.
- Risks or blockers: Explanations becoming too heuristic, hidden model interactions obscuring causality, and operator overload from noisy reasons.

### Step 13: Maintain cross-phase testing, documentation, and release checkpoints

- Objective: Keep each phase stable and reviewable so the project can advance without accumulating hidden data or modeling debt.
- Source evidence: All phase definitions of success and the dependency chain across the docs.
- Actions:
  - Add unit tests for schemas, normalization rules, feature engineering, and simulation state transitions.
  - Add regression tests or golden datasets for representative events.
  - Maintain notebooks or reports that demonstrate phase-specific outcomes.
  - Record assumptions, known limitations, and benchmark results as part of the repo documentation.
  - Gate entry into each later phase on the prior phase's validation evidence.
- Dependencies: All prior steps.
- Expected output: A maintainable development and verification workflow across the entire roadmap.
- Validation: Each phase has explicit pass criteria, automated checks where practical, and reproducible evidence artifacts.
- Risks or blockers: Test fixture maintenance cost, lack of stable benchmark ground truth, and pressure to skip validation during model iteration.

## Parallel Work

- Documentation, make targets, and environment reproducibility work can proceed in parallel with Phase 1 implementation so long as the storage and CLI contracts remain stable.
- Benchmark dataset curation can begin during late Phase 2 while feature engineering is being finalized.
- Explainability design can begin during Phase 3 so the simulator exposes the right intermediate signals before live updating starts.
- Notebook-based exploratory analysis can run alongside most implementation work, but production data contracts should not be defined only in notebooks.

## Deferred Work

- Live telemetry streams beyond the core timing snapshot.
- Commercial API integrations and external feed expansion.
- Dashboarding, Streamlit apps, or Grafana views until the live engine outputs are stable.
- Distributed compute or orchestration systems such as Dagster or Prefect unless local workflows become a proven bottleneck.
- Any non-IndyCar expansion or multi-series generalization.

## Completion Gates

- Phase 1 gate: Given a season and event, the system ingests all sessions, builds normalized lap/stint tables, and produces a pace report through a CLI workflow.
- Phase 2 gate: For one race, the system reconstructs stint sequence, pit timing, caution exposure, restart exposure, and green-flag pace profile at driver level.
- Phase 3 gate: Before a race, the system simulates plausible race paths and compares candidate pit strategies under caution, tire, fuel, and restart uncertainty.
- Phase 4 gate: During a race or historical replay, the system refreshes probabilities every lap and explains which drivers gained or lost strategic equity.
- Final roadmap gate: All phase gates are met with reproducible commands, persistent artifacts, and enough documented evidence that another engineer can rerun the workflow without reconstructing the design intent from the source docs.

## Open Questions

- Which historical seasons and events should be used as the initial benchmark set for model development and validation?
- How complete and stable is the `indycarpy` source coverage across races, practices, qualifying, and warmups?
- What is the intended latency budget for Phase 4 lap refreshes, and what simulation fidelity tradeoffs are acceptable to hit it?
- How should fuel-window estimation and push-to-pass availability be sourced if they are not directly available from the chosen live input feed?
- Should Phase 3 and Phase 4 outputs remain CLI/notebook oriented initially, or is a lightweight service interface expected as part of the roadmap?