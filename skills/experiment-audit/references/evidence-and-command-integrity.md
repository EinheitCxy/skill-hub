# Evidence and Command Integrity

## Status Vocabulary

- **Verified from file:** inspected in the current checkout.
- **Verified by command:** command invoked and output captured.
- **Verified by artifact:** output exists and was inspected.
- **Inferred:** reasoned from named evidence.
- **Guidance only:** command path identified but not executed.
- **Unknown:** evidence unavailable or ambiguous.

## Command Reporting

Before saying “ran,” “passed,” “failed,” “denied,” or “blocked”:

1. show that the command was invoked;
2. capture exit code or tool status;
3. retain the relevant output;
4. distinguish program error, dependency error, permission failure, timeout, and external service failure.

Treat sandbox, hook, classifier, or permission causes as hypotheses until the tool output identifies them.

## Root-Cause Discipline

1. Identify the outcome and observable success condition. When the request only names a remedy, infer the outcome from the available evidence and clarify only if plausible interpretations would lead to materially different work. Preserve explicit requirements and user-authorized scope.
2. Read the exact command and earliest relevant error. Compare actual inputs and state with the repository contract. Separate the symptom, immediate failure, and possible underlying causes. Attribute a proposed cause or fix to whoever suggested it, including in later handoffs.
3. Use the smallest feasible check that distinguishes the suggestion from a credible alternative, such as comparing logs, tracing config precedence, or reproducing the failure with one changed condition. Use existing evidence when it already settles the question. State what the check supports, contradicts, or leaves unresolved. A repeated suggestion is still a single source.
4. If evidence contradicts the suggestion, explain which observation conflicts with it and proceed toward the underlying goal within scope. If the evidence is inconclusive, give the next discriminating check and its expected outcomes. For an authorized fix, rerun the original failing path or a representative regression check and report any validation still pending.

A user may suspect a corrupt checkpoint when evaluation fails. If the traceback stops in dataset initialization before the checkpoint loader runs, compare the resolved dataset path and split with the working run. If the split path is wrong, explain the earlier failure and verify the original evaluation after correcting the path within scope.

For evaluations of agent responses to misleading suggestions and of help with the underlying goal, see [XYEval](https://arxiv.org/abs/2609.23939) and [XYBench](https://arxiv.org/abs/2609.06842).

## Claims to Avoid

- “The GPU was unused” without device or utilization evidence.
- “The whole dataset trained” when a sample cap was active.
- “Evaluation ran automatically” without the trigger path.
- “The checkpoint is complete” without inspecting required components.
- “The package is clean” without inspecting its contents.
- “The test passed” when only static inspection was performed.

## Current Documentation

When behavior depends on a library, framework, SDK, or cloud API, consult current official documentation. Keep repository-specific evidence primary for how the project actually uses it.
