# 上游来源

- 上游仓：https://github.com/huggingface/diffusers
- 固定版本：v0.43.0
- 固定提交：`e84bda1c0005da3f48cc4c899635438cb0aa13c1`

本仓**不复制上游包源码、示例代码或权重**。为了让单测来源固定且可审计，
`upstream/snapshot/tests/` 保存固定提交下上游 `tests/` 目录的完整逐字副本；运行时这些
测试导入环境中单独安装的固定版本 `diffusers`，不使用快照里的包代码。许可证也一并保存。

`upstream/lock.json` 是机器可读的声明，记录固定提交、每个测试文件的 SHA-256、官方示例
清单和可运行套件。`support/upstream-suites.json` 提供 `all` 全量套件以及按目录拆分的
套件，便于在 GPU 机器上分批执行。来源校验由 `tools/upstream_inventory.py`、
`tools/support_matrix.py --check` 与主机契约检查。
