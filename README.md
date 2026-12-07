# multi-agent-research（中文版）

让两个编程 Agent 客户端——**Codex** 和 **Claude Code**——在同一个 Git 仓库里协作完成学术研究的工作流：任务有唯一负责人，重要问题由两端**背靠背独立调研**后再交叉核对，所有结论可追溯到原始证据，任何时候都能换会话、换客户端、换设备接着做。

English version: [multi-agent-research](https://github.com/6um/multi-agent-research)

本工作流源自一个真实的硕士论文项目，在文献调研、路线评审和 proposal 准备阶段经过实际使用和两端互审后整理而成。

## 解决什么问题

| 问题 | 工作流的做法 |
|---|---|
| 换对话或上下文压缩后，Agent 忘了做到哪 | 任务三件套 spec / plan / execution + 本地 `TASK_STATE.md` 检查点 + 交接条目 |
| 两个 Agent 都写同一文件，互相覆盖 | 一个任务一位 Owner；Reviewer、Researcher 只写指定文件，由 Owner 入库 |
| 让第二个 Agent “复核”，它只是附和第一个 | 两轮研究：同一基线、两个 worktree、阅读边界，交稿后才交换 |
| Agent 自信地编造引用、数字和运行结果 | 证据分级、原文定位、实验 R 记录、从原始预测重算 |
| Agent 擅自改研究方向、花钱、发邮件 | 授权分级：研究取舍、付费资源、外发材料必须用户确认 |
| 两个客户端的规则逐渐漂移 | 一份共享规则，两端只放指向它的薄入口，脚本检查一致性 |

## 总览

```mermaid
flowchart TD
    A[新想法 / 导师反馈 / 研究问题] --> B[需求讨论]
    B --> C[创建任务与 spec]
    C --> D{需要独立调研?}
    D -->|是| E[Codex 独立调研]
    D -->|是| F[Claude Code 独立调研]
    D -->|否| G[制定计划]
    E --> H[Owner 汇总与交叉验证]
    F --> H
    H --> G
    G --> I[另一端审查计划]
    I --> J[Owner 修订]
    J --> K{重要决策?}
    K -->|是| L[用户确认 → D 记录]
    K -->|否| M[执行]
    L --> M
    M --> N{重大偏差?}
    N -->|是| J
    N -->|否| O[测试或实验]
    O --> P[结果分析]
    P --> Q[独立复核]
    Q --> R{通过验收?}
    R -->|否| J
    R -->|是| S[归档、提交、同步]
```

任何阶段都可以暂停、换会话、换客户端或交接。

## 五分钟上手

需要 Python 3.8+ 和 Git。

```bash
git clone https://github.com/6um/multi-agent-research-zh.git
```

```bash
python3 multi-agent-research-zh/scripts/init.py ~/Projects/TreeThermal --name TreeThermal --prefix tt --git
```

```bash
cd ~/Projects/TreeThermal && python3 scripts/check_workflow.py
```

然后：

1. 填写 `PROJECT.md`（研究问题与依据）、`workflow/collaboration.md` 的分工表、`workflow/git.md` 的远端地址。
2. 在 Claude Code 中打开项目根目录，运行 `/tt-start`；在 Codex 中运行 `$tt-start`。
3. 按 [J5](template/workflow/prompts.md#j5-第二个客户端首次验收) 让第二个客户端做一次只读验收，然后从 [可复制指令](template/workflow/prompts.md) 里挑场景开始工作。

已有项目也能加入：`--existing` 只新增文件、不覆盖已有文件，冲突文件会列出来由你手动合并。

## 仓库结构

```
guide/        方法说明：概念、协作模式、两轮研究、审查与决策、交接与恢复、定制、经验教训
template/     复制到新项目的骨架（规则、5 个技能 × 2 个客户端、13 个模板、50 条指令、检查脚本）
examples/     虚构课题的完整示例：从分发、两份独立稿、对照、审查到决策
scripts/      init.py 生成骨架，selftest.sh 自检
```

## 阅读顺序

1. [核心概念](guide/01-concepts.md)：角色、编号、任务生命周期、授权分级
2. [协作模式](guide/02-collaboration-modes.md)：四种组合和分工建议
3. [两轮独立研究](guide/03-blind-research.md)：本工作流最有价值的部分
4. [审查与决策](guide/04-review-and-decisions.md)
5. [交接与恢复](guide/05-handoff-and-recovery.md)
6. [定制](guide/06-customizing.md)：改前缀、换客户端、换语言、加技能
7. [经验教训](guide/lessons-learned.md)
8. [示例](examples/README.md)

## 许可

[MIT](LICENSE)
