# __PREFIX__-experiment

1. 读取 workflow/experiments.md、data/README.md、关联任务与 experiments/INDEX.md。区分规划、实际运行、恢复和分析。缺少执行授权时只准备协议。
2. 按 workflow/templates/protocol.md 在 experiments/E-XXX-slug 创建协议和 configs/，登记索引。确认划分、资源、停止条件和已提交版本，先 smoke 后正式。恢复时先检查 job ID、日志和产物。
3. 每次启动用独立 runs/RNNN/，复制 run.yaml、summary.md 模板并按实际填写，记录命令、环境、配置、指标和重试。用 analysis.md 模板形成证据链，更新索引和任务日志。报告可复现程度、限制及下一步。
