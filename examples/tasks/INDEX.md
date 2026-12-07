# 任务索引（示例节选）

| ID | 任务与交付物 | 优先级 | 状态 | Owner | 依赖 |
|---|---|---|---|---|---|
| T-001 | 整理导师邮件与会议，提取要求与约束 | P0 | Done | Codex | 原始记录 |
| T-002 | 精读两篇核心论文 | P0 | Done | Claude Code | 文献索引 |
| [T-003](T-003-sensor-fusion/plan.md) | 图像与音频融合路线 → [对照](T-003-sensor-fusion/artifacts/comparison.md)、[D-001](../docs/decisions/D-001-fusion-strategy.md) | P0 | Done | Claude Code；Reviewer Codex | T-001、T-002 |
| T-004 | 按 D-001 实现按地点划分并验证无泄漏 | P1 | Backlog | 待分配 | D-001 |
