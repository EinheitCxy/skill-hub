---
name: experiment-audit
description: "Use when inspecting ML execution, training, checkpoint recovery, evaluation or packaging, tracing artifacts, profiling latency and memory peaks, or reproducing runtime failures and performance regressions in CUDA, PyTorch or VLA workloads."
---

# Experiment Audit

## Outcome

Give a repository-specific answer grounded in inspected files, commands, logs, or artifacts. Label facts, inference, guidance, and unknowns separately. Keep the response limited to the user's operational mode: `orient`, `train`, `resume`, `evaluate`, `debug`, `profile`, or `package`.

The snapshot collector writes to stdout. Inspect it there for a one-off audit. If a saved diagnostic is requested, use the existing run directory or `outputs/<run-id>/`. Use the trainer’s existing weight path for resume and link it directly.

## Start Small

1. Identify the requested outcome and scope. For diagnosis alone, inspect existing evidence and propose checks. Run or modify only as authorized.
2. Read local instructions and inspect the relevant code, config, log, checkpoint or evaluator. When a metric matters, compare the project's glossary and decisions with the evaluation protocol and the implementation. Name conflicting definitions separately.
3. Use `uv run python <skill-dir>/scripts/collect_repo_snapshot.py <path> --mode <mode>` only when the repository root, Git state, or likely entrypoints are unclear. It inventories names; it does not prove behavior. For `profile`, use the helper’s existing `orient` mode only if this inventory is needed.
4. Report the answer for the selected mode. Do not turn an orientation request into a runbook or a diagnosis into a fix unless asked.

Use the mode table below for a narrow operational question. Consult [operation-modes.md](references/operation-modes.md) when the operation requires a fuller procedure. Read the following only when their topic is in scope:

- [reproducing-failures.md](references/reproducing-failures.md) before diagnosing an intermittent, asynchronous, stateful or performance fault, or when asked for a reproducer. For simple errors already explained by the log, cite the decisive evidence;
- [profiling.md](references/profiling.md) for representative inputs, cache states, stage boundaries, GPU synchronization, end-to-end timing, and memory peak definitions;
- [ml-execution-contract.md](references/ml-execution-contract.md) for commands, configuration, checkpoints, evaluation, or runtime;
- [evidence-and-command-integrity.md](references/evidence-and-command-integrity.md) before reporting a result, failure, or cause;
- [validation-and-handoff.md](references/validation-and-handoff.md) before running checks or building a package;
- [subskills-and-tools.md](references/subskills-and-tools.md) only when a specific framework, current documentation, or debugging method is needed.

## Mode Output

Return only the fields needed to make the next action safe.

| Mode | Default answer |
| --- | --- |
| `orient` | What the project does, relevant execution chain, key files, and unknowns. |
| `train` / `resume` | Authoritative command, required state, outputs, and overwrite or compatibility risks. |
| `evaluate` | Loader and evaluator contract, metric meaning, result path, and release condition. |
| `debug` | Exact symptom, reproduction status, earliest supported divergence, one distinguishing check and the result or remaining gap. |
| `profile` | Measured scope and inputs, cold/warm timing, stage attribution, GPU/host peaks with explicit definitions, and evidence limits. |
| `package` | Selected source state, inclusions and exclusions, artifact check, and reproduction record. |

For a full operational handoff, also include repository identity, fixed/editable/generated boundaries, prerequisites, evidence status, validation results, unrun checks, and the next safe action.

For disputed scores or changed evaluators, use the [known-fault check](references/ml-execution-contract.md#check-whether-the-evaluator-catches-a-known-fault) and distinguish failed controls from verification gaps.

For a suggested cause or fix, follow [Root-Cause Discipline](references/evidence-and-command-integrity.md#root-cause-discipline). Explain which evidence supports or contradicts the suggestion and how it changes the next action.

## Non-Negotiable Evidence

- Prefer current source and config over stale README examples; report conflicts.
- Attach material claims to a file location, command output, log, Git fact, artifact, or primary documentation.
- Do not say a command passed, failed, or was blocked without its actual result.
- Keep correctness, performance, and end-to-end evidence distinct; keep hardware, precision, data cap, and timing scope with runtime claims.
- Diagnose the earliest evidence-backed divergence before changing parameters. Preserve unrelated working-tree changes.

When a requested change alters operational behavior, update the repository README, record checks actually run, and remove temporary fixtures.
