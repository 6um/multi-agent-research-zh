# T-XXX · R1 独立调研分发清单

YYYY-MM-DD 由 Owner（客户端与模型）分发。本轮是 T-XXX 的第一轮独立调研，研究者为 <客户端>。按 [协作规范](../collaboration.md#两轮研究) 执行。复制到 tasks/T-XXX-slug/r1-dispatch.md 后，链接按新位置调整为 ../../workflow/collaboration.md#两轮研究。

## 现场

- 工作树：<绝对路径>
- 分支：research/T-XXX/r1-<客户端>
- 共同基线：<完整 SHA>
- 首次核对：`git rev-parse --show-toplevel`、`git branch --show-current`、`git rev-parse HEAD`（必须等于基线）、`git status --porcelain`（必须为空）

## 研究问题

<中性地陈述问题，编号列出需要回答的子问题。用户或 Owner 已有的思路只作为候选之一，不是预设答案，可以支持也可以反驳。>

## 允许读取

- 规则：`workflow/RULES.md`、`workflow/collaboration.md`、`workflow/research.md`、`workflow/git.md`、本客户端入口文件
- 目标与需求：`PROJECT.md` 及 <需求文档>
- 原件：<原始资料路径>
- 本分发清单
- 公开网络资料（论文、代码仓库、模型卡），只在线阅读

## 禁止读取

- 本工作树以外的任何内容：主工作树、其他 worktree、其他分支（`git log --all`、`git show <其他分支>` 等）、远端分支
- `tasks/` 下除本文件和 `tasks/INDEX.md` 以外的任务文件
- 客户端私有记忆或其他会话记录
- 如果意外看到了其他人的 T-XXX 结论，立即在稿件开头说明，本轮降级为知情复核

## 交付

- 唯一输出：`tasks/T-XXX-slug/artifacts/r1-<客户端>.md`
- 内容至少包括：可检验的假设、证据（附 URL、版本、访问日期）、反例与负面结果、2–3 个候选方案及其代价与风险、判别实验设计、需要用户决定的事项、超出本轮深度的待办
- 证据标注按 `workflow/research.md`：区分原文报告、推断、待验证；不得编造引用或数字
- 只写这份稿件和工作树根目录的 `TASK_STATE.md`（已被 Git 忽略）。不改索引、需求文档、文献库等共享文件；新 BibTeX 条目写在稿件末尾的代码块里

## 约束

- 深度上限：<例如足以支撑某日的 proposal 初稿>，<截止时间> 前交稿
- 不下载文件，不使用付费资源，不联系任何人
- 只在指定分支提交，提交说明只写动作，例如 `[T-XXX][R1] research: 撰写独立调研稿`，不写结论。不推送，不合并
- 完成时只回报交稿路径、最后一个提交的 SHA 和完成状态
