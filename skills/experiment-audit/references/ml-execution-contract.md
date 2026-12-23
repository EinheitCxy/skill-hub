# ML Execution Contract

## Repository Identity

Record:

- resolved code-bearing root;
- nested repository relationship;
- branch and HEAD;
- dirty paths;
- applicable instruction files;
- package and environment metadata.

Never use a parent archive or document workspace Git status as proof of a nested repository state.

## Configuration Precedence

Prefer:

1. explicit user command;
2. authoritative experiment protocol;
3. current config files;
4. source defaults;
5. README examples;
6. historical notes.

Report conflicts instead of silently choosing.

## Fixed, Editable, Generated

| Surface | Meaning |
| --- | --- |
| Fixed | Dataset, evaluator, metric, schema, infrastructure, or contract not authorized for change |
| Editable | Files or parameters the workflow permits changing |
| Generated | Checkpoints, reports, logs, caches, compiled artifacts, temporary outputs |

Changing a fixed surface changes the experiment, not merely the implementation.

## Checkpoint Contract

Identify:

- model-only or full training state;
- plain state dictionary or wrapped dictionary;
- required companion config;
- multi-file components;
- supported extension and discovery order;
- map location and dtype;
- strict versus non-strict loading;
- optimizer/scheduler/scaler requirements;
- output naming and overwrite behavior.

## Evaluation Contract

Identify:

- evaluator command;
- inputs and device;
- correctness metric;
- performance metric;
- warm-up and compile behavior;
- output files;
- pass threshold;
- automatic versus opt-in triggering.

Do not equate a generated metrics file with valid metrics when fields can remain `nan` or empty.

### Check whether the evaluator catches a known fault

For a disputed score or a changed evaluator, identify the failure it should
detect before inspecting candidate results. Use a valid development fixture and
a disposable copy with one controlled change. Keep the scorer, configuration
and input format fixed. Never edit official evidence. For example, replace an
episode with another of the same outcome to test identity checks independently
of the success total. For latency, inject a known delay inside the timed region
and compare interleaved clean and delayed trials against a predetermined bound.

Use existing evidence or run only within authorized scope. Report each expected
and observed outcome, its cause and log location. A clean pass plus rejection
for the intended reason supports that specific check. Report missed faults or
wrong reasons as failures. Separate unrun cases, import errors, timeouts and
unstable baselines as gaps. Withhold a release recommendation if a required
check fails or remains unverified. Keep held-out fixtures independent of the
implementation author. Ordinary command lookup needs no fault injection.

## Runtime Contract

Carry:

- hardware;
- precision;
- batch size;
- input size or horizon;
- data cap;
- number of steps;
- compilation state;
- competing processes;
- timing scope.

Explain theoretical scaling separately from measured runtime.
