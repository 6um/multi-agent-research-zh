---
name: __PREFIX__-handoff
description: 交接 __PROJECT__ 任务、结束对话或准备上下文恢复，输出可复制的接手指令。
disable-model-invocation: true
---

从 __PROJECT__ 仓库根目录读取 `workflow/RULES.md` 和 `workflow/skills/__PREFIX__-handoff.md`，按用户指定的角色、任务和写入范围执行。

任务参数为 $ARGUMENTS。
