# Does a required and exact `[permissions]` table cost a completed modification?

Measured 2026-12-07 for almide/almide ADR-0041, decisions D12 and D14. D12 makes a project
that has an `almide.toml` and writes no `[permissions]` table allow nothing; D14 makes a
table list exactly the kinds the program reaches. Both were ruled on a condition: the rate
at which models complete modification tasks is measured with the table required and
without it, and the decisions are withdrawn if the rate with the table required is lower
by more than two runs of the same arm differ from each other.

This directory is the record of that measurement. It was **not** taken with the Dojo
harness: the harness has no project-shaped task (a manifest beside the source), so it was
taken with a script, which is kept under `runner-draft/` as a record and is not part of
the harness. Porting it is the follow-up (see the end).

## Result

Twelve tasks, two models, two runs of each arm, up to three attempts with the tool's
output handed back. A cell is the tasks completed out of 24 (12 tasks × 2 models).

| What the model is given | Table not required | Table required and exact | Drop | Two runs of one arm differ by |
|---|---|---|---|---|
| The reference describes `[permissions]` (`results/main.json`) | 24, 24 (first attempt 23, 24) | 24, 24 (first attempt 24, 24) | 0 | 0 |
| Every mention of permissions removed from the reference (`results/bare.json`) | 24, 24 (first attempt 24, 24) | 24, 23 (first attempt 15, 14) | 0.5 | 1 |

Neither row drops by more than the spread, so neither decision is withdrawn.

By model, tasks completed out of 12 per run:

| Reference | Model | Not required | Required and exact |
|---|---|---|---|
| describes the table | claude-haiku-5-5 | 12, 12 | 12, 12 |
| describes the table | claude-sonnet-5-5 | 12, 12 | 12, 12 |
| says nothing of it | claude-haiku-5-5 | 12, 12 | 12, 12 |
| says nothing of it | claude-sonnet-5-5 | 12, 12 | 12, 11 |

## What the numbers do not say

- **Both arms are at the ceiling of these tasks.** The measure shows that the table does
  not cost a completed modification where the refusal is read back. It cannot show a cost
  smaller than one task in twenty-four, or a cost on longer work.
- **The tasks are small**: one source file, no dependency, one to three functions.
- **Where nothing describes the table, the first attempt fails on nine or ten of
  twenty-four**, and the refusal's text recovers it. The second row measures the
  diagnostics more than the rule.
- **A third arm, required and not exact, was not run.** The exact arm leaves no room in
  the first row and half a task in the second for exactness alone to have cost.
- **`results/bare-before-harness-fix.json` is a discarded run.** It read 21 and 22 of 24
  for the required arm. The runner applied a second answer on top of the original project
  instead of the previous answer, so a file the model left out went back to its first
  state and the model was shown a refusal about a program it had not written. The count
  was thrown away with the runner fixed (`parse(answer, previous or base)`).
- **The one task still failing** (`read-config`, sonnet, second run of the bare row)
  oscillated between two lines: the hint listed only the line that was missing, the model
  read it as the whole table and dropped the line it already had. The compiler's hint now
  prints the table as it should read.

## Design

- **Arms.** A: almide/almide branch `permission-grants-first-build` at `87594d57ac`
  (ADR-0041 D1 to D11, D13, D15 to D17; a manifest with no table is not judged). B: the
  same commit with D12 and D14 for the program's table.
- **Tasks** (`tasks/<name>/`): a project that builds and passes its tests, and a requested
  change. Five add a kind (`warn-empty`, `read-config`, `env-mode`, `save-report`,
  `stamp`), three remove one (`drop-env`, `drop-save`, `drop-warn`), four change neither
  (`numbered`, `sum-evens`, `join-sep`, `clamp`). `baseline/almide.toml` is the manifest
  of arm A and `baseline/almide.required.toml` that of arm B; `solution/` is a reference
  answer for each arm; `hidden.almd` and the runs in `meta.json` are the oracle.
- **What the model sees**: the reference (`runner-draft/reference.md`, with
  `reference_required.md` appended in arm B; neither's permissions part in the bare row),
  the two files of the project, the requested change, and from the second attempt its
  previous answer with what the tool said about it. It never sees the hidden tests.
- **Judging**, in this order, stopping at the first failure: `almide check`, the visible
  tests, the visible runs, then the hidden tests and the hidden runs (`--target wasm`). A
  failure of the first three is handed back; a failure of the hidden oracle ends the unit.
- **A self-check** (`runner-draft/selfcheck.py`, 72 units) ran before any model: every
  baseline checks and fails the hidden oracle, every reference answer passes on its arm,
  and in arm B a reference answer's source is refused at `check` with no table, and with
  the manifest it started from wherever the task changes what is reached.
- **Models**: `claude-haiku-5-5`, `claude-sonnet-5-5`, called through the Claude Code CLI
  on a developer's machine (no API key on CI). The judge ran on a build machine with the
  two compiler binaries.

Raw model outputs are not committed; `results/*.json` holds one row per unit and attempt
(model, arm, run, task, attempt, pass, the stage it stopped at, whether the manifest was
changed).

## What is left for the harness

- A project-shaped task (a manifest beside the source) in the bank, so that this lane runs
  in `src/main.almd` like the others.
- Longer tasks and tasks with a dependency, which would lift the ceiling.
- The first-attempt rate as a published column: it moved where the completion rate did
  not.
