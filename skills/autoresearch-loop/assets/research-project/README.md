# Research workspace · 研究运行目录

日常查看进度，用 `researchctl.py status --root <项目路径>`。交付时从对话里的报告链接进入。下面这些目录用于追溯一次研究。

| 需要查什么 | 入口 |
| --- | --- |
| 某次任务的简报与结论 | [cycles/](cycles/) → 对应周期的 `tasks/<task-id>/` |
| 一次运行的过程与回执 | [runs/](runs/) |
| 已登记证据及快照 | [artifacts/](artifacts/) |
| 控制器恢复点 | [checkpoints/](checkpoints/) |

训练权重按训练器配置存放。项目已有输出约定时沿用原路径；查看已登记证据可从 artifacts 索引追溯。这里的 checkpoint 用于恢复研究流程。
