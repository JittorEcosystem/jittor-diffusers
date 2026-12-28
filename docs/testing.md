# 测试与验证

```bash
python tools/run_host_tests.py           # pin、任务/范围模型与上游示例清单（pytest）
python tools/check_package.py            # 打包产物检查（需要先 python -m build）
python tools/support_matrix.py --check   # 支持页/验证页与上游快照是否一致
python tools/run_upstream_tests.py --suite all --device cuda --evidence "$STATE/all-cuda.json"
```

`all` 会运行固定提交下完整的 `upstream/snapshot/tests/`。第一次执行建议先按目录
分批运行，例如 `--suite schedulers`、`--suite models`、`--suite pipelines`，这样更容易
定位缺少的可选依赖、模型权重、网络或显存问题。`smoke` 仍是快速的 DDIM 检查，
`schedulers` 包含全部 scheduler 测试（其中包括 DDPM 和 DDIM）。

主机契约只证明 pin 自洽、任务与范围模型一致、任务路径确实登记在上游示例清单里；
它不证明任何设备能力。设备结论按[开发与维护](development.md)的验收等级记录到
[验证记录](validation.md)。
