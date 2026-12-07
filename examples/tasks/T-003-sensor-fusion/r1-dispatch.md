# T-003 · R1 独立调研分发清单（Codex）

2026-03-02 由 Owner（Claude Code）分发。本轮是 T-003 的第一轮独立调研，研究者为 Codex。另一份发给 Claude Code 的清单仅工作树、分支和输出文件不同。

## 现场

- 工作树：/home/user/Projects/BirdSense-T003-r1-codex
- 分支：research/T-003/r1-codex
- 共同基线：a1b2c3d4e5f60718293a4b5c6d7e8f9012345678（示例）
- 首次核对 `git rev-parse HEAD` 等于基线，`git status --porcelain` 为空

## 研究问题

如何把同步音频接入图像分类模型，使“仅图像 vs 图像+音频”的比较能检验项目假设？

1. 有哪些可行的融合方式（早期、中期、晚期等）？各自对预训练权重、显存、实现工作量的影响是什么？有无开源先例？
2. 音频缺失或被噪声淹没的样本应如何处理？
3. 如何设计对照，使增益能被归因到音频本身，而不是额外参数或额外训练？
4. 用户在会议上提到“把频谱图当作第四个通道”的想法，这是候选之一，可以支持也可以反驳。

## 允许读取

- 规则：workflow/RULES.md、collaboration.md、research.md、git.md、AGENTS.md
- 目标与需求：PROJECT.md、docs/requirements.md
- 原件：docs/ 下的会议记录与邮件；literature/ 下两篇 PDF 及 INDEX.md、references.bib
- 本分发清单
- 公开网络资料，只在线阅读

## 禁止读取

- 本工作树以外的任何内容：主工作树、其他 worktree、其他分支（`git log --all` 等）、远端分支
- tasks/ 下除本文件和 tasks/INDEX.md 以外的任务文件
- 客户端私有记忆或其他会话记录
- 若意外看到其他人的 T-003 结论，在稿件开头说明，本轮降级为知情复核

## 交付

- 唯一输出：tasks/T-003-sensor-fusion/artifacts/r1-codex.md
- 至少包括：可检验的假设、证据（URL、版本、访问日期）、反例、2–3 个候选方案及代价与风险、判别实验、需要用户决定的事项
- 区分原文报告、推断、待验证；不得编造引用或数字
- 只写这份稿件和本地 TASK_STATE.md；新 BibTeX 条目写在稿件末尾

## 约束

- 2026-03-04 12:00 前交稿；深度以支撑 03-10 proposal 初稿为限
- 不下载文件，不使用付费资源，不联系任何人
- 只在本分支提交，提交说明只写动作，例如 `[T-003][R1] research: 撰写独立调研稿`。不推送，不合并
- 完成时只回报交稿路径、最后 SHA 和完成状态
