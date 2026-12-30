# Reproducing a runtime failure

The test must detect the reported symptom. A different crash, a missing dependency or an incomplete replay leaves that test unresolved. With read-only scope, give the protocol and mark it unrun. Use existing evidence when sufficient.

## Establish the signal

1. Record the original command or entry point, failing input or episode, expected behavior, exact error or measured regression, and log location. Identify a known-good comparison and the conditions it actually covers. Flag missing commands or inputs instead of guessing flags.
2. Define a check before changing anything. For a crash, match the error class and affected path. For a numerical error, specify the reference output, unit and justified tolerance. For performance, fix the input, measurement window, cache state and comparison rule using [profiling](profiling.md).
3. Use the cheapest existing test or saved replay that reaches this path. Keep checkpoint, precision scope, software, device, seed, shapes and relevant state fixed except for the variable tested. Establish the original failure first when execution is authorized. For intermittent faults, choose a bounded trial budget in advance and report matches / attempts per condition, including invalid attempts separately. A clean retry alone does not clear a rare failure.
4. Remove one component, input or history segment at a time while the signal survives. If it disappears, restore the last reproducing case. If reproduction is unavailable, report the last verified boundary, the missing evidence and the next affordable check. Do not infer a cause from the substitute symptom.

## Choose a discriminating probe

Name the leading explanation, a credible alternative and what each predicts. Change one variable per comparison. Retain the first differing observation and its source. Stop when the planned budget is exhausted or the next probe needs broader access.

| Symptom | Probe and interpretation |
| --- | --- |
| CUDA error reported on a host copy | Preserve an asynchronous run. For a separate diagnostic process, prefix the same command with `CUDA_LAUNCH_BLOCKING=1` to localize an earlier operation. A shifted stack or a disappearing error is a clue about timing. Verify the suspect operation with the original execution settings. After an illegal address, start a fresh process for each new attempt. |
| PyTorch OOM or numerical divergence | Match batch and sequence shapes, dtype, model mode, device and checkpoint. Compare allocation peaks at the same boundary or locate the first nonfinite tensor using targeted summaries. Separate persistent growth from a one-off peak. Remove probes before measuring again. |
| VLA action or task failure | Match episode ID, initial state and seed. Replay the same observations with matching preprocessing, policy history, cache, action chunk and randomness where applicable. Inspect the first differing action. If an isolated frame loses the failure, restore the shortest relevant history or the original rollout. Later observations may legitimately diverge in closed loop. |
| Slowdown | Interleave matched baseline and candidate runs. Locate the change with a short trace, then repeat the original timing without instrumentation. Keep kernel, forward and end-to-end claims separate. |

For example, if INT4 fails only on two late episodes, a BF16 run of the first ten supplies no matched control for them. Compare the same failing inputs across precisions under original timing. Vary synchronization separately. A precision-specific failure implicates a path but does not identify a particular kernel.

## Verify a requested fix

Preserve the failing case before editing. After a scoped fix, repeat the minimized check, a nearby good control and the original scenario with diagnostics removed. For intermittent failures compare rates under the same protocol and state uncertainty. Report uncovered paths explicitly. Only the intended closed-loop evaluation can establish task success under its declared denominator. A successful offline replay cannot supply it.

For runtime details consult [PyTorch CUDA semantics](https://docs.pytorch.org/docs/stable/notes/cuda.html#asynchronous-execution) and [NVIDIA CUDA error definitions](https://docs.nvidia.com/cuda/cuda-runtime-api/cuda_runtime_api/group__CUDART__TYPES.html) for the installed versions.
