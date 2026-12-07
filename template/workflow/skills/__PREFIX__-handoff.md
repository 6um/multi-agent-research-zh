# __PREFIX__-handoff

1. 按 workflow/collaboration.md 和 workflow/git.md 核对本次差异、测试、未完成事项及作业。模拟时只在对话返回草稿。非 Owner 只回报分配范围。
2. Owner 按 workflow/templates/handoff.md 追加 execution.md 交接条目，包含基线、未提交改动、作业、恢复命令、未决事项与下一步。核对索引归属和计划步骤，只在对应信息变化时更新源文件。刷新本工作树 TASK_STATE.md，禁止暂存该文件。
3. 分路径提交并核实远端同步，在交接消息附最终 SHA、分支、同步结果、风险和明确的下一步。失败如实标明。停止并发写入。
4. 给目标客户端生成一段可复制指令，包含 $__PREFIX__-start 或 /__PREFIX__-start、任务 ID、角色、授权及恢复检查。
