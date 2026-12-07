# Git 与私有同步

- 日常 main。并行开发和高风险探索使用独立 worktree 与分支，合并前复核差异与测试。保留用户未提交内容，避免覆盖、强推或混入其他任务。
- 跟踪原始通信、个人附件、论文 PDF、代码、配置、笔记、小型指标、图表及论文源文件。排除凭据、环境、缓存、大型日志、数据、权重与 checkpoint。未公开数据按共享授权处理。
- 50 MiB 是人工检查阈值。用 `find . -type f -size +50M -not -path './.git/*'` 核查，大文件先登记路径、大小、SHA-256 和存储方案。检查敏感信息和忽略规则后按路径 git add。
- 独立调研的提交摘要、分支名及路径只写动作和中性编号，候选结论写入稿件。每个可验收步骤一起提交产物、记录和验证。用 `git diff --cached --stat`、`git diff --cached --check` 并审阅实际差异。原始材料保留原字节。示例 `[T-003][S02] research: 核对模型许可`、`[T-010][E-001][R001] results: 记录首次运行`、`[T-003] handoff: 交接调研`。
- 仅同步用户确认的远端仓库（在此填写 URL：<https://github.com/OWNER/REPO.git>）。仓库含原始通信时应为私有。交接或完成时核对 fetch/push 地址及 `gh repo view OWNER/REPO --json nameWithOwner,visibility,viewerPermission`，确认可见性与写权限符合预期。地址或可见性异常则暂停推送。推送当前分支后比较本地 HEAD 与远端同名分支 SHA。遇分叉先检查历史，记录阻塞。
