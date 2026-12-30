# Writing for agents

Start with the decision that went wrong or a documented contradiction. Ask what the agent should do differently on that input and which adjacent input should stay unchanged.

## Edit at the point of failure

1. **Selection.** In the description, name the user's observable need and the closest confusing case. Separate user entry points from tools or workers that require a dispatcher. Inspect what the host actually makes available before recommending an invocation.
2. **Execution.** Give each consequential instruction a trigger, an action and a visible completion test. Place a prerequisite before the action it governs. Give an honest stop condition when the evidence, approval or input is missing.
3. **Context.** Keep common steps in the entry point. Link branch-specific material beside its trigger and specify when to read it. Keep the definition in one place. Check that each reference exists in the smallest supported installation.
4. **Pruning.** Merge repeated obligations. Remove generic encouragement when a concrete check covers it. For a suspected no-op, compare outcomes with and without the sentence before claiming it is redundant. Preserve permissions, evidence requirements and rare high-impact cases. Automate mechanical constraints where the project already runs checks.

For a standalone paper request, separate the two edits.

- **Selection in `description`** — “Use when a user wants a technical explanation of one paper.”
- **Action and completion in the body** — “Explain the method, evidence and limitations with source locations. Reserve the internal paper worker for a Coordinator task.”

## Verify the edit

Replay a sanitized failure and a neighboring legitimate request in separate fresh sessions. Hold model, tools, permissions and inputs constant between versions. For selection, omit skill hints and observe which entry was used. For execution, load the target directly and inspect the action or output that proves completion. A reference in prose alone cannot establish that a step ran.

For each case record the version, expected and observed action, source location, unnecessary side effects and verdict. Mark missing traces unknown. Include comparable token or time measurements only when available. If the change weakens a control or the original failure persists, narrow the edit and retest. Static checks establish structure only.
