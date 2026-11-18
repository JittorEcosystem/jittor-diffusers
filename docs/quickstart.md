# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`0a23c2410cf3571e15200466b4caf4019f90d8cf`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 安装上游 `diffusers` 到这个提交：`https://github.com/huggingface/diffusers` @ `e84bda1c0005da3f48cc4c899635438cb0aa13c1`；
3. 用官方 API 原样使用，先跑 `examples/` 里的最小示例；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：diffusers 的 scheduler、attention processor、VAE 与图像/视频 pipeline 是扩散生态的事实底座；compat 需要覆盖 `nn` 模块、SDPA 与混合精度路径。

本 checkout 尚未做过设备验证，命令以上游文档为准。
