---
name: spec-to-plan
description: 'Read project documentation, spec documents, phase plans, or design notes and turn them into a detailed implementation plan. Use for planning from README/specs, producing step-by-step execution guidance, reconciling gaps between docs, and writing the result to .github/planning.md.'
argument-hint: 'Docs, spec files, or planning goal to convert into .github/planning.md'
user-invocable: true
---

# Spec To Plan

## What This Skill Does

This skill converts a set of project documents into a detailed, execution-ready planning artifact.

The output is a workspace artifact at `.github/planning.md` unless the caller explicitly requests a different filename in `.github/`.

Use this when a repo has requirements scattered across files such as `README.md`, `phase*.md`, `spec.md`, design notes, or issue summaries and you need one concrete plan that explains how to deliver the work.

## When To Use

- The repo already has documentation or specs, but no execution-ready plan.
- A high-level plan exists, but it needs more depth, ordering, and completion criteria.
- Multiple documents describe the work and need to be reconciled into one plan.
- You want a planning artifact that another agent or engineer can execute without re-reading every source document.

## Inputs

The caller should provide one or more of the following:

- specific files or folders to analyze
- the planning goal or desired outcome
- constraints, deadlines, or sequencing rules
- any required output filename in `.github/`

If the caller does not specify sources, infer the most relevant planning documents from the workspace, starting with the repository root docs and obvious spec or phase files.

## Required Output

Create or update `.github/planning.md` using the structure in [planning template](./assets/planning-template.md).

The artifact must be detailed enough that an implementer can execute from it directly.

## Procedure

1. Identify the planning sources.
   Prefer explicit user-provided documents first.
   If none are provided, inspect the repository for likely planning inputs such as `README.md`, `phase*.md`, `spec*.md`, architecture notes, or request-planning artifacts.

2. Read only the documents needed to define the plan.
   Focus on goals, scope, constraints, sequencing, dependencies, acceptance criteria, and unresolved ambiguities.

3. Normalize the requested outcome.
   State the user-visible goal, delivery shape, assumptions, non-goals, and any constraints implied by the docs.

4. Reconcile conflicts and gaps.
   If sources disagree, prefer the most specific and latest-looking source.
   If a real contradiction remains, record it explicitly in the plan under open questions or decisions needed.

5. Decompose the work.
   Break the goal into phases, workstreams, or milestones with a clear dependency order.
   Each step should be small enough to execute and validate.

6. For each step, define execution details.
   Include:
   - objective
   - source evidence
   - concrete actions
   - dependencies
   - expected output or artifact
   - validation or completion check
   - risks or blockers

7. Add sequencing guidance.
   Mark what must happen first, what can run in parallel, and what should be deferred.

8. Add completion gates.
   Define how the overall plan will be considered complete and what evidence should exist at the end.

9. Write the final artifact to `.github/planning.md`.
   The result should be specific, actionable, and consistent with the source docs.

10. Sanity-check the plan before finishing.
    Confirm that every major goal in the source documents is represented, every major dependency is placed in order, and each step has a validation method.

## Quality Bar

- Do not stop at a summary. Produce an execution plan.
- Do not leave major goals unmapped to steps.
- Do not invent requirements that are unsupported by the source docs.
- Prefer explicit assumptions over silent guesses.
- Prefer ordered steps with validation criteria over vague milestone names.
- Make the artifact useful to both humans and other agents.

## Decision Rules

- If the docs are broad and strategic, create a phased plan with milestones and deliverables.
- If the docs are already implementation-oriented, produce a more granular task plan with validations.
- If the source material is incomplete, still produce the best bounded plan possible and isolate unknowns in an open-questions section.
- If an output file already exists in `.github/`, update it in place rather than creating duplicates unless the caller asks for a separate plan.

## Suggested Output Characteristics

- concise summary at the top
- explicit assumptions and non-goals
- ordered work packages or milestones
- concrete completion criteria
- open questions that block high-confidence execution

## Example Prompts

- `/spec-to-plan Use README.md and phase1.md through phase4.md to create .github/planning.md.`
- `/spec-to-plan Turn the project documentation into a step-by-step delivery plan with validation gates.`
- `/spec-to-plan Read the spec docs in this repo and write a detailed implementation roadmap in .github/planning.md.`