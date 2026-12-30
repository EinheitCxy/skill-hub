# Skill Hub

学习、研究、开发与写作工作流 skills，包含完整的自动研究循环。默认只完成当前问题；完整课程、正式综述和决策包仅在明确需要时展开。

## 直接说任务

可以直接说“只讲这篇论文”“排查训练时的显存峰值”或“为什么这次成功率下降了”。模型按当前目标使用已安装的技能，同一句话里引用的命令或日志不会扩大授权范围。只查状态或问简单定义时可以直接回答。

[自动选择指引](https://github.com/EinheitCxy/skill-hub/blob/main/integrations/skill-selection.md)提供一份可复用的全局配置。需要加强自然语言匹配时，将其合并到 [Codex 的 `~/.codex/AGENTS.md`](https://developers.openai.com/codex/guides/agents-md/) 或 [Claude Code 的 `~/.claude/CLAUDE.md`](https://code.claude.com/docs/en/memory)，保留已有项目约定。插件安装不会自动修改个人配置。

[Codex](https://developers.openai.com/codex/skills/) 和 [Claude Code](https://code.claude.com/docs/en/skills) 均支持模型按需选择技能。指引按任务区分相近入口，未增加逐条读取提示的 Hook。技能可用性取决于本机安装和当前会话。若出现同名旧副本，优先使用 GitHub 来源的 Skill Hub 插件。

## 选择 skill

| 调用名称 | 用途 | 默认输出 |
| --- | --- | --- |
| `teacher` | 学习、练习、测验与源码讲解 | 按请求给学习练习，或源码调用链、形状变化和代码位置 |
| `experiment-audit` | 审计 ML 运行、评估、故障复现及性能 | 运行证据、复现条件、最小验证或耗时与内存峰值口径 |
| `autoresearch-loop` | 从研究目标到实验、独立评估和迭代 | Coordinator 与 8 个内部 worker；含预算、证据注册、状态恢复和运行索引 |
| `literature-review` | 多篇文献的证据比较与正式综述 | 围绕问题的比较、来源和证据缺口 |
| `paper-review` | 按标题、链接或原文讲解论文；缺原文时主动联网获取 | 问题、方法、证据和局限 |
| `grad-app-writer` | 根据申请材料起草或修改研究生申请 SoP、PS、简答和补充说明 | 可直接粘贴的正文与独立核查；缺少关键事实时先澄清 |
| `choose-research` | 挑战研究假设、比较方向并作取舍 | 关键反例、会改变结论的问题、方向建议和首个证伪实验 |
| [`lan-report`](skills/lan-report/SKILL.md) | 发布与排查局域网只读报告和回放 | 内网链接、访问范围、媒体按需加载验证与未验证项 |
| [`nanolize`](skills/nanolize/SKILL.md) | 精简代码或整理项目目录 | 支持只读审计、目录整理、原地精简和按指定功能重写 |
| `commit-helper` | 将混杂改动整理为功能提交 | 逐提交核对、按授权 push；独立分支合并前确认，同步本地 main 并恢复 stash |
| `result-analyzer` | 分析已产生的反常实验结果 | 核对条件、重算统计、竞争解释及区分实验 |
| `humanizer` | 保留原意与作者语气，去除 AI 写作痕迹；中英文各走一套规则 | 默认返回核查后的终稿，按需提供对照或修改说明 |
| `research-figure-creator` | 从实验数据制作可重生成的论文图 | 科学问题、统计口径、图文一致性与重生成入口 |
| `work-journal` | 长任务交接，或维护项目术语、指标与决策 | 按需提供状态与事件日志，或独立的术语和决策条目 |
| [`retro`](skills/retro/SKILL.md) | 复盘 Agent 会话、审查 Skill 指令 | 失败证据、最小改法、原例与相邻用例的验证方法 |

入口均为 `skills/<调用名称>/SKILL.md`。详细计划、模板与专门检查项在各 skill 的 `references/` 中按条件加载，不默认逐项读取或调用其他 skills。

同样是评估问题，“为什么运行中断”用 `experiment-audit` 查日志和执行路径；“为什么成功率下降”用 `result-analyzer` 查试次、分母和对照条件。只问成功率怎么算时，直接给定义、分母和来源。

## 从真实问题开始

| 可以这样问 | 工作流和完成标准 |
| --- | --- |
| `复盘刚才的会话，为什么只读论文却开了实验计划？` | 定位首次偏离请求的事件，区分已知动作和原因猜测。给出最小改法，并用只读讲解与明确要求启动实验两种请求检查选路。 |
| `审一下这个 SKILL.md，哪些规则能删？` | 按[指令审查指南](skills/retro/references/writing-for-agents.md)区分触发条件、执行步骤和验收证据，建议精简重复指令。默认只提建议。 |
| `给我一套 INT4 偶发 CUDA 报错的复现方案。` | 依照[故障复现指南](skills/experiment-audit/references/reproducing-failures.md)确定目标异常、匹配对照和停止条件。单帧回放只用于定位，闭环结论需要原始评估。 |
| `统一 SR 的分母，旧表别动，只给草稿。` | 按[术语与决策指南](skills/work-journal/references/project-terms.md)区分规范、实际计算和旧表，给出边界例与决策依据。单独维护术语无需启动日志。 |
| `挑战动态调度这个选题，什么结果会推翻它？` | 先查已知约束，按[决策依赖](skills/choose-research/references/decision-questions.md)只问会影响取舍的问题。只要求质询时，给出反例和最低成本验证即可。 |

项目已有术语表和决策记录时直接沿用。需要新建且已授权写入时，默认用 `GLOSSARY.md` 和 `docs/adr/`。选题、运行审计、结果分析、作图和自动研究循环按需核对项目术语。指标含义以适用版本的评估规范为准，实际计算以代码和记录为证。二者不一致时分开标注，保留历史口径。

这些工作流借鉴了 [Matt Pocock 的 skills](https://github.com/mattpocock/skills) 中的 `writing-for-agents`、`retro`、`diagnosing-bugs`、`domain-modeling` 和 `grilling`，已按科研场景重写，可独立使用。

## 调用后去哪里找文件

项目已有约定或用户指定路径时优先沿用。下面是新项目的默认位置，按需创建。

| 想做什么 | 去哪里 |
| --- | --- |
| 阅读结论、取最终图 | 对话中的交付链接；要求导出的报告在 `reports/`，图在 `reports/figures/` |
| 重跑分析或绘图 | 项目已有代码入口，或 `scripts/` |
| 查一次实验的日志、配置快照、训练权重 | `outputs/<run-id>/`；训练权重在该次运行的 `checkpoints/` |
| 追溯 AutoResearch 的任务、注册证据或流程恢复点 | 新项目从 `.research/README.md` 进入 |
| 查看主动开启的工作日志 | 现有项目日志，或 `docs/work-journal/<task-id>/STATUS.md` |

## 按需能力

- [nanolize](skills/nanolize/SKILL.md) 借鉴 [NVlabs Nanolize](https://github.com/NVlabs/nanolize) 的按功能精简与行为对照方法，可独立使用。说“只审计”时列出可精简位置和风险，要求“给这个模块瘦身”时默认原地精简并保留行为。仅按明确要求重写或裁剪功能。无需安装上游工具或启动多代理。
  - 说“`$nanolize` 参考同类成熟库整理项目目录”，Organize 会说明参考依据，列出目标目录树、路径对照和受影响的入口。确认清单后再移动文件，同步修正引用并验证。只要建议时加上“只出方案”。整理目录时保留算法、数据和实验记录。
- `experiment-audit`：请求全流程耗时、显存或内存峰值时加载 `references/profiling.md`，覆盖代表输入、冷暖缓存、阶段边界、GPU 同步、统计窗口与峰值口径。诊断 trace 与最终性能测量分开。`profile` 是 skill 工作模式；现有 snapshot 脚本仅在需要项目盘点时用 `--mode orient`，不是 profiler。
- `teacher`：请求结合源码理解模型时，追踪真实调用链，解释输入输出、tensor shapes 与数学操作并链接代码位置；区分静态推导和运行观测，不强制先做课程规划或测验。

`autoresearch-loop` 及其 8 个内部 worker 已完整收录在本仓库的 `skills/` 中；Runtime Navigation 已内置，无需补丁或另一个仓库。详见 [自动研究循环](skills/autoresearch-loop/README.zh.md)。

新增三项独立工作流按需使用：结果诊断不自动切换研究方向，作图不替代数据验证，分功能提交不默认加入实验中间数据或缓存。`commit-helper` 按当前会话授权决定是否提交和 push，加载 skill 本身不代表发布授权。在独立分支上完成提交后，会确认是否直接合入 `main`；同意后先完成远端合并，再 fetch 并 fast-forward 本地 `main`。切换或同步前有未提交改动时先 stash，完成后在原分支及原 worktree 恢复；遇到分叉或恢复冲突时报告剩余处理。

## AutoResearch Loop

使用 `experiment-audit` 审计或诊断一个项目；使用 `autoresearch-loop` 开展持续的研究循环。
完整循环包含 Coordinator、8 个显式调用的 worker、内嵌 Planner/ScholarAPI、默认流程、
运行索引、controller 与测试。worker 存放在 `skills/autoresearch-loop/skills/`，目录以 `research-` 开头，职责见
[Worker Skills](skills/autoresearch-loop/references/worker-skills.md)。

Codex 完整安装可从本仓库复制技能集合：

```bash
git clone https://github.com/EinheitCxy/skill-hub.git
cd skill-hub
mkdir -p ~/.codex/skills
cp -R skills/* ~/.codex/skills/
mkdir -p ~/.codex/agents
cp skills/autoresearch-loop/agents/research-*.toml ~/.codex/agents/
```

也可通过内置 `$skill-installer` 安装 `autoresearch-loop`（已含 8 个 worker）
和已有的 `literature-review`；worker 不再单独安装。重启后调用
`$autoresearch-loop`。Claude Code 沿用本仓库的插件安装命令，插件已声明八个 persona。

默认流程仅引用随本仓库提供的 skills。全新 HOME 下的包解压、Codex 和 Claude 目录
布局均需通过初始化与状态校验。真实执行仍要求宿主工具、项目依赖和用户已批准的范围
与预算。安装和初始化本身不是一次研究实验成功的证据。

## 安装到 ChatGPT 网页版

仓库提供 `plugin.json` 与可移植打包器：

```bash
uv run python scripts/package_openai_plugin.py
```

输出 `dist/skill-hub-0.5.0.zip`。通过支持自定义插件上传的 ChatGPT 插件界面导入。
包包含所有技能及其运行资源，排除缓存和本地研究状态。运行能力仍取决于宿主提供的
代码执行、网络与 subagent 工具；打包不自动提供这些工具。

## 安装到 Codex

使用内置安装器，按需安装：

```text
$skill-installer install https://github.com/EinheitCxy/skill-hub/tree/main/skills/teacher
```

将 `teacher` 替换为表中其他名称。安装后重启 Codex。本地修改不会自动更新远程仓库或已安装副本。

## 安装到 Claude Code

在 Claude Code 中执行：

```text
/plugin marketplace add EinheitCxy/skill-hub
/plugin install skill-hub@skill-hub
```

终端也可执行：

```bash
claude plugin marketplace add EinheitCxy/skill-hub && claude plugin install skill-hub@skill-hub --scope user
```

重新加载插件或重启后，使用 `skill-hub:teacher` 等带命名空间的名称。私有仓库需要相应 GitHub 读取权限。

## Work Journal

长任务开始时使用：`用 work-journal 持续记录这项任务：每次实验、结果、决策依据和下一步都留下记录，并在关键变化时向我简报。`

尚未安装时，可让 agent 读取本地 `skills/work-journal/SKILL.md` 并按其执行。安装方式沿用上文，将名称替换为 `work-journal`；远程安装需先将新增目录发布到仓库。Claude Code 插件安装后使用 `skill-hub:work-journal`。

默认在任务项目的 `docs/work-journal/<task-id>/` 保存 `STATUS.md` 和 `JOURNAL.md`；已有日志则复用。前者回答当前进展，后者保留实验、失败、证据、决策更正和接续入口。“中间思考”记录为简短的假设、证据与取舍摘要。运行完成和假设得到支持分别标记，不混为一谈。

可随时问：`现在做过哪些实验？哪些结论有证据，下一步验证什么？` 技能不包含后台定时器或宿主 hooks；更新依赖 agent 在当前任务中执行，未进行实际长任务效果评测。

## Humanizer

调用 `humanizer`（Claude Code 中为 `skill-hub:humanizer`），提供待改写文本或文件路径；可附写作样本以匹配个人语气。例如：`用 humanizer 润色这段文字，保留全部事实和引用：……`。

技能按语种分流。英文走 `SKILL.md` 的 25 类模式，基于 [blader/humanizer](https://github.com/blader/humanizer) 的 3.0.0 版本，固定上游提交 `9862685f575c65a8247f90369951df1b3416e3d6`。完整保留 25 类模式、示例、例外及来源说明；仅合并识别、改写、核验流程。技能目录含 `SKILL.md`、上游 MIT `LICENSE` 与 `references/`，独立项目的 README、发布配置、CI、校验脚本及可选 UI 元数据不随包导入。安装沿用本仓库统一入口，将上述 Codex 安装路径末尾替换为 `humanizer` 即可。

中文走 `references/chinese-rules.md`，11 条规则改编自 Moxt Hub 的[「去AI味 / Lieflat Less AI Tone」](https://moxt.ai/hub?type=skill&id=lieflat-less-ai-tone)，其依据是 5 个模型输出与 329 篇人类文章、283 万字的对比实测。两套规则的契约不同，不能混用：英文侧允许为表达合并、拆分、重排段落，中文侧是白名单式改写，只动命中触发标记的句子，段落顺序、句长、段长和文章结构一律不改。中文侧还显式排除了一批"看着像 AI 味但实测站不住"的特征——三联排比、被动句、名词化、长句、问句、比喻，人类中文作者用得不比模型少，按英文模式去改反而更不像人写。

## 名称迁移

| 原名称 | 当前名称 |
| --- | --- |
| `learning-loop-coach` | `teacher` |
| `audit-ml-project` | `experiment-audit` |
| `autoresearch` | `experiment-audit` |
| `results-validator` | `result-analyzer` |
| `build-evidence-review` | `literature-review` |
| `paper-review` | `paper-review` |
| `narrow-research-direction` | `choose-research` |

不提供旧名称别名。已有安装需单独更新并移除不再使用的旧副本；本仓库不自动修改全局安装。其他插件可能也提供 `literature-review`，调用时优先明确 skill 路径或插件命名空间。

## 精简原则

- 保留来源、实验条件、事实与推断区分，以及可证伪性要求。
- 完整课程、七章论文报告、语料台账和方向决策包按请求展开。
- HTML 在文档交付需要公式渲染或明确要求时生成，普通讲解不自动导出。
- 打包按任务检查内容清单和来源状态，采用最小充分验证。
- 不把文件缩短比例视为实际 token 节省；真实成本需同任务对照运行测量。

`paper-review` 的 HTML 渲染脚本依赖 Pandoc，仅在需要公式文档交付时使用。

## 验证

[行为回放用例](skills/retro/tests/regression.md)覆盖会话复盘、指令审查、异步故障、选题和指标口径。每例独立运行，记录动作与输出。指定入口可验证执行行为，自动选路需另用未指定 Skill 的请求观察。下面的结构测试会拒绝把用户入口直接指向内部 worker 的样例，不能证明模型实际选对了入口。

```bash
uv run --with pytest --with pyyaml python -m pytest -q skills/autoresearch-loop/tests/test_coordinator_skill.py skills/autoresearch-loop/tests/test_skill_suite.py
```

安装了 Codex 官方 skill validator 时，可对各目录执行：

```bash
uv run --with pyyaml python /Users/ahs/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/teacher
```

脚本回归测试：

```bash
uv run python -m unittest discover -s skills/experiment-audit/scripts -p 'test_*.py'
uv run --with bibtexparser python -m unittest discover -s skills/literature-review/scripts -p 'test_*.py'
uv run python -m unittest discover -s skills/choose-research/scripts -p 'test_*.py'
```

Claude Code 可用时，运行 `claude plugin validate .` 检查插件清单。正式报告的内容与渲染仍需按对应 skill 的交付要求验证。

`grad-app-writer` 提供三条可独立运行的[回归用例](skills/grad-app-writer/tests/regression.md)，覆盖数值来源、课程状态和未经确认的经历。

完整 loop 测试：

```bash
uv run --with pytest --with 'pyyaml>=6,<7' python -m pytest skills/autoresearch-loop/tests -q
uv run --with pytest --with 'pyyaml>=6,<7' python -m pytest scripts/tests -q
```
