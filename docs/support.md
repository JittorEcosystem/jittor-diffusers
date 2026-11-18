# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测优先；其余按常用核心任务排序。状态是声明的支持边界，不是本 checkout 跑过的结果。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 已验证 | 未验证 | 未验证 | 未验证 |
| [调度器与 pipeline 数学路径](../examples/schedulers.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [attention processor 与 SDPA](../examples/attention-processors.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [VAE 编码/解码](../examples/vae.py) | 未验证 | 未验证 | 不适用 | 未验证 |
