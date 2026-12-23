---
name: nanolize
description: Slim down an existing repo or module (项目瘦身、精简代码). Audit dead paths, simplify redundant layers, or rewrite around selected features.
---

# Nanolize

Reduce what maintainers must understand. Preserve observable behavior by default.

- **Audit** for advice or unclear scope. Rank concrete cuts by benefit and risk, citing paths, evidence and uncertain callers. Stop without edits.
- **Simplify** in place when asked to slim down code.
- **Rewrite** only on request. Rebuild in isolation from retained interfaces, defaults, outputs, errors and side effects. Drop features only with explicit authorization.

Trace affected entry points to implementations and checks. Before declaring code dead, check exports, config-driven loading, registries and saved formats. A local search alone cannot prove disuse. Leave uncertain paths intact.

Delete proven dead paths, merge equivalent logic and inline pass-through layers. Check subtle differences before merging. Keep meaningful boundaries and tuned kernels. Avoid dense syntax or new abstractions just to save lines.

Before editing, run focused checks on the original. Cover gaps with representative and boundary inputs. For risky changes, verify that a targeted fault in a disposable copy fails for the intended reason.

Replay unchanged checks under matched conditions. Use established tolerances for noisy outputs and performance. Narrow or withdraw only your own unverified or regressing edits. Preserve unrelated work.

Report changes, same-scope source size before and after, checks and gaps. Separate feature removal from implementation savings. Stop when further cuts cost clarity or confidence.
