# Project terms and decisions

Use this guide when a project needs shared terminology or an agreed decision recorded. A draft belongs in the response. Write files only within the requested scope. Reuse the project's glossary, protocol and decision records before introducing files. Create only the entries that have content.

## Resolve one ambiguity at a time

1. Find the term in the relevant project context. Compare the glossary, approved evaluation protocol, actual evaluator and result columns. Cite each source that changes the interpretation. The protocol defines the intended measure. The implementation and raw data show what was measured. A glossary names the concepts.
2. Try a boundary case that makes two definitions disagree. For example, does a timed-out episode remain in the denominator? Does a latency window start at observation capture or at model entry? Resolve factual questions from evidence. If a real policy choice remains, give the consequences and a recommendation and leave it open until decided.
3. Give distinct concepts qualified names. Keep accepted aliases, historical names and their applicable versions visible. Preserve historical results and locked contracts. If the evaluator disagrees with the protocol, label the mismatch and keep the results separate until reconciled.

## Place the entry

- **Glossary** — Use the existing domain document, otherwise `GLOSSARY.md` in the relevant project. Record the canonical term, short meaning, scope, confusing neighbor or alias, one boundary example and the authoritative source. For metrics include the statistical unit, denominator and failure handling or timing boundaries, units and aggregation as relevant. Link to the versioned specification for full calculation rules.
- **Decision** — Record a consequential trade-off, especially one that is expensive to reverse or hard to understand later. Use the project's decision log or a separate `docs/adr/<number>-<topic>.md` when needed. Include status, known date and decision owner, alternatives, rationale, consequences, affected results, evidence link and what would reopen it. Mark unknown metadata as unrecorded. Supersede an earlier decision by linking it, preserving the historical record.
- **Run** — Leave transient settings, observed values and experiments in the existing run record. Link it for evidence. Do not open a journal solely to maintain definitions.

## Example

**Glossary entry.** Task success rate (protocol v1) is the fraction of assigned episodes that succeed, including timeouts as failures. Completed-episode success rate excludes timeouts. In a batch of ten with eight successes, one ordinary failure and one timeout, these are 8/10 and 8/9 respectively.

**Decision entry.** New tables use protocol v1 so timeouts remain visible. The historical column labeled SR is retained and qualified as completed-episode success rate when quoted. A common ranking requires recomputing both from trial records under one protocol. Revisit if the treatment of timeouts changes.

Check that a reader can classify the boundary case, identify the applicable version and distinguish proposed changes from accepted ones. For saved edits, reopen the affected entries and check their source links.
