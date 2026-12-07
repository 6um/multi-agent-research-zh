# 示例：BirdSense 的一次路线决策

> 本目录是**虚构**的示例项目。课题、论文、数据集、数字、URL 均为编造，只用于演示文件格式和流程，不要引用。

**BirdSense** 是一个假想的硕士课题：在野外相机陷阱的图像之外，加入同步录制的音频，能否提升鸟类物种分类的准确率？技能前缀为 `bs`。

本示例展示任务 T-003“如何融合图像与音频”从分发到决策的完整过程，对应 [模式三：双 Agent 独立研究](../guide/02-collaboration-modes.md#模式三双-agent-独立研究)。

## 时间线

| 日期 | 谁 | 做了什么 | 文件 |
|---|---|---|---|
| 03-02 | 用户 | `/bs-plan T-003`，要求两端独立调研 | — |
| 03-02 | Claude Code（Owner） | 写中性 spec、计划，检查基线泄漏，建两个 worktree，写分发清单 | [spec](tasks/T-003-sensor-fusion/spec.md)、[plan](tasks/T-003-sensor-fusion/plan.md)、[分发清单](tasks/T-003-sensor-fusion/r1-dispatch.md) |
| 03-02 → 03-04 | Codex、Claude Code 新会话 | 各自在独立 worktree 中调研并交稿，互不可见 | [r1-codex](tasks/T-003-sensor-fusion/artifacts/r1-codex.md)、[r1-claude](tasks/T-003-sensor-fusion/artifacts/r1-claude.md) |
| 03-04 | Owner | 核对两分支差异、合并、写对照 | [对照](tasks/T-003-sensor-fusion/artifacts/comparison.md) |
| 03-05 | Codex（Reviewer） | 知情复核，发现 1 条 Blocking | [REV-01](tasks/T-003-sensor-fusion/reviews/REV-01-codex-evidence.md) |
| 03-05 | Owner | 逐条处理，复验 Blocking，提出决策清单 | REV-01 的“Owner 处理”栏 |
| 03-06 | 用户 | 逐项确认 | [D-001](docs/decisions/D-001-fusion-strategy.md) |
| 03-06 | Owner | 更新 PROJECT.md、索引，任务 Done | [执行日志](tasks/T-003-sensor-fusion/execution.md)、[任务索引](tasks/INDEX.md) |

## 值得注意的地方

1. **分发清单的“禁止读取”** 写得很具体，包括其他分支、私有记忆，以及“看到了怎么办”。
2. **两份稿件推荐不同**：Codex 推荐晚期融合，Claude 推荐中期交叉注意力。对照没有简单投票，而是找出分歧的根源（对数据量的假设不同），并设计判别实验。
3. **Blocking 来自数据，而不是方法**：Reviewer 发现同一录音点的样本同时出现在训练集与测试集。两份稿件都漏掉了这一点——两轮研究不能替代审查。
4. **决策记录**写了重评触发条件。
5. **提交摘要**全程只写动作，例如 `[T-003][R1] research: 撰写独立调研稿`。
