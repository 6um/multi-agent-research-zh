# 定制

## init.py 参数

```bash
python3 scripts/init.py <目标目录> --name <项目名> [--prefix <前缀>] [--work-lang 中文] [--output-lang 英文] [--existing] [--git]
```

| 参数 | 作用 |
|---|---|
| `--name` | 写入入口文件、规则和技能描述 |
| `--prefix` | 技能前缀，`tt` → `/tt-start`、`$tt-start`。默认为项目名小写。选短而不与其他技能冲突的前缀 |
| `--work-lang` | 与 Agent 协作的语言 |
| `--output-lang` | proposal、论文、给导师的材料使用的语言 |
| `--existing` | 目标目录非空时也继续；已有文件一律保留并列出，需要手动合并（常见的是 README.md、.gitignore） |
| `--git` | 必要时 `git init -b main`，并提交生成的文件 |

## 骨架里需要手动填写的地方

- `PROJECT.md`：研究问题、依据、里程碑。
- `workflow/collaboration.md`：分工表，各客户端当前使用的模型。
- `workflow/git.md`：确认的远端地址和预期可见性。仓库含导师邮件、会议记录等原始通信时应设为私有。
- `workflow/experiments.md`：计算环境一节，**实测成功后**再写入调度与提交命令。
- `workflow/research.md`：两端实际可用的专业技能及核验日期。
- `.gitignore`：按领域取消注释大文件类型。

## 技能如何在两端注册

一份共享正文、两个薄入口：

```
workflow/skills/xx-start.md          ← 唯一正文，两端共用
.claude/skills/xx-start/SKILL.md     ← Claude Code 入口：frontmatter + “读取正文”
.agents/skills/xx-start/SKILL.md     ← Codex 入口：同上
```

只允许用户显式调用的技能（handoff、experiment）：

- Claude Code：frontmatter 中 `disable-model-invocation: true`
- Codex：`.agents/skills/xx-handoff/agents/openai.yaml` 写 `policy: allow_implicit_invocation: false`

`check_workflow.py` 会检查两端入口与正文一一对应、显式策略只用在 `*-handoff` 和 `*-experiment` 上。

客户端的技能目录约定和 frontmatter 字段可能随版本变化。首次使用时用指令 J5 让每个客户端列出实际注册的技能，区分“运行时可见”与“仅磁盘存在”。

## 加一个技能

1. 写 `workflow/skills/xx-new.md`（建议 3–4 步，引用规则和模板而不是重复它们）。
2. 复制任一现有入口目录到 `.claude/skills/xx-new/` 和 `.agents/skills/xx-new/`，改 `name`、`description` 和正文路径。
3. 若需显式调用，按上节设置；并在 `check_workflow.py` 的 `MANUAL_SUFFIXES` 中加入后缀。
4. 在 README 的命令表和 `workflow/prompts.md` 中补充用法，运行 `python3 scripts/check_workflow.py`。

## 换客户端或只用一个

- **换成其他客户端**：保留 `workflow/` 不动，为新客户端写指向 `workflow/RULES.md` 和 `workflow/skills/*.md` 的入口文件，相应修改 `check_workflow.py` 中的客户端列表。
- **同一客户端的两个会话**：也能用两轮研究，但两端模型相同时独立性较弱；至少换一个模型档位，或者让两个会话采用不同的检索起点。
- **只用一个客户端**：删除另一端的入口目录和检查；模式二、三中的“另一端”由同一客户端的新会话担任。

## 修改工作流本身

用指令 J4：先不改规则，列出受影响的规则、技能、模板和 prompts.md，提出方案和检查方法，确认后执行，完成后交另一端复审。工作流的修改也是任务，同样留记录。
