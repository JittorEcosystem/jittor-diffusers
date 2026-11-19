# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`e172580fd985390d48e83df4458d2a8436240213`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 在 `https://github.com/huggingface/diffusers` 按固定提交 `e84bda1c0005da3f48cc4c899635438cb0aa13c1` 取上游 checkout；
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：diffusers 的 scheduler、attention processor、VAE 与图像/视频 pipeline 是扩散生态的事实底座；compat 需要覆盖 `nn` 模块、SDPA 与混合精度路径。

本 checkout 尚未做过设备验证，命令以上游文档为准。
