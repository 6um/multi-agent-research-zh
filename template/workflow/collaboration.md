# 协作与任务

## 分配

用户手动调度，两个客户端（Codex、Claude Code）均可接任。下表为默认分工，按实际表现调整，并在此记录各客户端当前使用的模型。执行者在记录中写明实际客户端和可知的模型信息。

| 场景 | 主力 | 复核 |
|---|---|---|
| 日常项目管理、开发、数据和排错 | <Agent A> | 按需 |
| 架构与实验设计、结果分析 | <Agent A 或 B> | 另一方 |
| 文献检索与独立研究 | <Agent B> | 另一方 |
| 精读、写作、学术逻辑审查 | 两端互换 | 另一方 |
| 方向性问题、创新点探索 | 两端独立进行 | 用户 |

每项任务由唯一 Owner 维护计划、正式成果并整合提交。并行时由用户指定一位 Owner 兼任整合者，在主工作树串行维护共享索引和里程碑，其余 Owner 向其回报变更。并行开发者各用独立分支与 worktree 提交代码。Researcher 仅写指定 artifacts 稿件，Reviewer 仅写指定 reviews 稿件，由任务 Owner 审核入库。

## 生命周期

- 每个独立交付物一个 T-XXX-slug，Owner 先查索引与磁盘并预留编号。小修归入相关任务。任务目录按需建 reviews/ 和 artifacts/。
- Backlog → Planning（建 spec、plan、execution）→ Ready（验收、依赖、必要授权明确）→ In Progress → Review → Done。审查退回 In Progress。受阻转 Blocked，写解除条件，再回 Planning 或 In Progress。Cancelled 保留原因与成果。
- tasks/INDEX.md 唯一登记任务状态和 Owner。plan.md 维护步骤勾选、验收与修订。execution.md 追加实际命令、输出、失败、偏差和持久交接记录。STATUS.md 仅记录阶段和里程碑。重大修订保留旧依据、日期及确认记录。
- Done 需要逐项验证 spec、记录交付路径、处理审查意见、解除 Blocking、更新索引，阶段变化时更新 STATUS.md、完成提交。同步失败单列待办并重试，不能宣称远端已更新。

## 两轮研究

适用于对研究方向影响较大的问题：基础模型选择、核心架构、创新点、主要实验方案、路线可行性。

### 第一轮 · 共同起点

Owner 按 [分发模板](templates/dispatch.md) 提交中性 spec、共同输入清单和验收条件，提交摘要只写动作。先检查基线文件及最近五条提交摘要是否已披露候选结论。如已泄露，选择无污染基线或标记为知情复核。以下示例在 main 的分发提交执行，替换任务号与轮次，使用仓库外相邻目录。

```sh
base=$(git rev-parse HEAD)
git worktree add -b research/T-003/r1-codex ../__PROJECT__-T003-r1-codex "$base"
git worktree add -b research/T-003/r1-claude ../__PROJECT__-T003-r1-claude "$base"
```

分别发送绝对目录、分支、完整基线 SHA、允许读取的 spec 与原件、唯一 artifacts 文件名。双方在指定目录开新会话，首次核对 `git rev-parse --show-toplevel`、`git branch --show-current`、`git rev-parse HEAD` 和 `git status --porcelain`。首次 HEAD 必须等于基线且工作树干净。恢复时只核对本方变动及本地检查点。

第一轮只读分发清单和规则，跳过其他分支、共享历史、其他工作树、私有记忆与未分配的资料。各自给出假设、证据、反例、方案和判别实验。只写自己的稿件与本地检查点。若已看到对方结论，立即说明并降级为知情复核。worktree 共用 Git 对象库，无法强制访问隔离，隔离靠流程与自觉。

### 第二轮 · 双稿交齐后

1. 双方仅回报交稿路径和完成状态。两稿齐备后 Owner 在各自工作树核对差异、按路径提交，依次合并到 main，确认两份稿件完整再交换。分支有额外改动时单独审查。
2. Reviewer 对照原文和实际结果，核查遗漏、基线、公平性、数据泄漏、成本、可证伪性和替代解释。按 Blocking / Major / Minor 记录到 reviews/REV-NN-agent-topic.md。Blocking 阻止验收，Major 影响可信度，Minor 为局部改进。
3. Owner 按条记录采纳、拒绝、延期及理由和复验结果。分歧用原始资料、代码或实验裁决。核心取舍由用户确认。模型共识不能替代证据。

## 交接

按 [交接流程](skills/__PREFIX__-handoff.md) 冻结写入，说明负责人、基线、作业、待办和权限。用户指定接任后，新 Owner 验证现场并更新归属。只读审查不转移所有权。
