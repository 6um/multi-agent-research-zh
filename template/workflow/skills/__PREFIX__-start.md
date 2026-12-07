# __PREFIX__-start

1. 根据任务编号和用户指令识别 Owner、Reviewer 或独立 Researcher。只检查或演练时全程只读。独立首轮若缺任务、指定工作树或基线，先向 Owner 索取分发清单。其他角色未指定编号时从 STATUS.md 和任务索引定位，有多个合理目标才询问。
2. 独立首轮按 workflow/collaboration.md 核验指定 worktree、分支与分发基线，只读共同输入。其他角色按 RULES.md 恢复。跨工作树从 execution.md 最新交接条目恢复，若本地检查点过期则重新建立。核实 git status -sb、分支、提交、未提交文件、作业状态与产物。发现冲突先保存现场并核实。
3. 回报目标、已完成、阻塞、下一步和授权范围。获指定接任后同步 Owner 并继续计划。仅有 Backlog 时转 __PREFIX__-plan。复核及调研按分配文件工作。
