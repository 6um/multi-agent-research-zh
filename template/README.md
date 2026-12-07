# __PROJECT__

<一句话描述研究课题、所属机构或学位项目，以及仓库可见性。>

从 [当前进度](STATUS.md) 查看下一步，按 [研究目标](PROJECT.md) 和 [任务索引](tasks/INDEX.md) 找到工作。跨设备接手先看任务 execution.md 的最新交接条目。本地恢复可参考当前工作树根目录的 TASK_STATE.md。

| 目的 | Codex | Claude Code |
|---|---|---|
| 接手 | `$__PREFIX__-start T-001` | `/__PREFIX__-start T-001` |
| 规划 | `$__PREFIX__-plan T-001` | `/__PREFIX__-plan T-001` |
| 审查 | `$__PREFIX__-review T-001` | `/__PREFIX__-review T-001` |
| 实验 | `$__PREFIX__-experiment E-001` | `/__PREFIX__-experiment E-001` |
| 交接 | `$__PREFIX__-handoff T-001` | `/__PREFIX__-handoff T-001` |

新会话从仓库根目录打开。参见 [可复制指令](workflow/prompts.md)、[共享规则](workflow/RULES.md) 和 [模板](workflow/templates/)。用 `python3 scripts/check_workflow.py` 检查链接、任务索引与技能入口。

- [原始资料](docs/) 按日期保存邮件与会议。决策、提案、阶段汇报分别写入 docs/decisions、docs/proposals、docs/reports。
- [文献](literature/INDEX.md) 连接 PDF、笔记和 [BibTeX](literature/references.bib)。
- [实验](experiments/INDEX.md) 引用 [数据清单](data/README.md)。代码按需建立 src、scripts、tests、configs、notebooks，运行产物放 outputs。
- 论文或报告按写作进度建立 thesis/（或 paper/）下的 outline.md、chapters、figures、tables。
