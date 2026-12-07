# 审查与决策

## 审查报告（REV）

Reviewer 只写一个预留文件 `tasks/T-XXX-slug/reviews/REV-NN-agent-topic.md`，或在只读请求下只在对话回复。格式见 [review 模板](../template/workflow/templates/review.md)。

报告头写明：日期、Reviewer（客户端与模型）、被审版本或完整 SHA、查看了哪些原始证据、实际做了哪些检查、哪些**没有**验证。

每条发现一个小节：

```markdown
## F02 · Major · 一句话说清问题

- **位置和证据**　文件与行号、原文页码、复算过程
- **修复与复验**　建议怎么改，改完怎么验证，通过条件是什么
- Owner 处理：采纳 / 部分采纳 / 拒绝 / 延期，理由，复验结果
```

严重程度：

| 级别 | 含义 |
|---|---|
| Blocking | 阻止验收。不解决，结论不成立或会误导后续工作 |
| Major | 影响可信度。需要处理或明确接受风险 |
| Minor | 局部改进 |

好的审查重在**可复验**：给出能重跑的命令、能重算的数字、能翻到的页码。原项目中最有价值的几条发现都附带了复算脚本或推导，Owner 能独立复验后再采纳。

## Owner 处理意见

Owner 对每一条都要独立核实后再表态（指令 E3），并把处理结果写回同一条目下：

- **采纳**：修复，写明复验结果。
- **部分采纳**：说明采纳了哪部分、为什么。
- **拒绝**：给出证据。
- **延期**：写明归属任务和处理时机。

重大分歧交用户决定。修复完成后可以请 Reviewer 做只读复审（指令 E4），逐条区分已验证、部分验证和未验证。

## 决策记录（D）

当一个取舍会影响研究假设、核心方法、数据划分、指标、baseline、工期或范围时，写成 `docs/decisions/D-XXX-slug.md`。格式见 [decision 模板](../template/workflow/templates/decision.md)，例子见 [examples/docs/decisions/D-001-fusion-strategy.md](../examples/docs/decisions/D-001-fusion-strategy.md)。

- **Proposed**：Agent 提出，列出选项、证据、代价与反例。
- **Accepted**：用户确认后改状态，写明确认日期和出处（哪次会话、哪条指令）。同步更新 PROJECT.md 和受影响任务的计划。
- **Superseded**：被新决策替代时，原记录标记并双向链接。

每份决策都写**重评触发条件**：出现什么证据时应该重新讨论。

一种高效的用法是**决策清单**：路线评审结束时，Owner 把所有待决问题编号列成清单（每项带推荐和理由），用户逐项回复“按推荐”或给出修改，Owner 再批量落成多份 D 记录。
