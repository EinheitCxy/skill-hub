---
name: nanolize
description: Simplify existing code or organize a project's directory structure using conventions from mature libraries (项目瘦身、精简代码、整理项目目录、规范仓库结构). Use for audits, focused simplification, layout changes or explicit rewrites.
---

# Nanolize

Reduce what maintainers must understand. Preserve observable behavior by default.

- **Audit** for advice or unclear scope. Rank concrete cuts by benefit and risk, citing paths, evidence and uncertain callers. Stop without edits.
- **Organize** for project layout and file placement. Use the workflow below for both proposals and moves. Directory work alone never authorizes code cleanup.
- **Simplify** in place when asked to slim down code.
- **Rewrite** only on request. Rebuild in isolation from retained interfaces, defaults, outputs, errors and side effects. Drop features only with explicit authorization.

## Organize

1. Identify the project type, language, build and package boundaries, entry points and existing conventions. Trace path consumers, including dynamic imports, resource loaders, working-directory assumptions, CI and deployment scripts.
2. Inspect the user's chosen reference or a mature library with a similar stack, distribution model and scale. Cite the relevant repository paths or official layout guidance, explain which conventions fit, and flag any unverified assumptions. If sources are unavailable, label the proposal as based on local evidence.
3. Show a compact target tree and an old → new path map with reasons, affected callers and checks. Group files by responsibility. Keep a working flat package when appropriate. Avoid empty scaffolding and unnecessary nesting. If no move improves navigation, say so.
4. Stay read-only for advice. For a general reorganization request, get confirmation of the map before moving files. Honor an already approved map. Flag collisions, uncertain consumers and changes to public paths separately. Leave unresolved items in place.
5. Move only approved files in small batches. Update imports, package discovery, configs, commands and documentation together. Preserve public imports, CLI behavior, algorithms and numerical settings. Leave datasets, checkpoints, run history, environments and unrelated edits untouched. Never delete, overwrite or add compatibility shims as part of a move.

Use the shared checks below. Exercise affected imports, CLI commands, resource loading and test discovery from supported launch locations. For distributed packages, check the installed artifact outside the checkout when feasible. Report actual moves, skipped paths, verification gaps and how to reverse the moves. Source-size reduction is irrelevant to layout changes.

## Simplify and Rewrite

Trace affected entry points to implementations and checks. Before declaring code dead, check exports, config-driven loading, registries and saved formats. A local search alone cannot prove disuse. Leave uncertain paths intact.

Delete proven dead paths, merge equivalent logic and inline pass-through layers. Check subtle differences before merging. Keep meaningful boundaries and tuned kernels. Avoid dense syntax or new abstractions just to save lines.

## Shared checks for edits

Before editing, run focused checks on the original. Cover gaps with representative and boundary inputs. For risky changes, verify that a targeted fault in a disposable copy fails for the intended reason.

Replay unchanged checks under matched conditions. Use established tolerances for noisy outputs and performance. Narrow or withdraw only your own unverified or regressing edits. Preserve unrelated work.

For Simplify and Rewrite, report changes, same-scope source size before and after, checks and gaps. Separate feature removal from implementation savings. Stop when further cuts cost clarity or confidence.
