# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测优先；其余按常用核心任务排序。状态是声明的支持边界，只有在绑定当前 pin 的真实执行记录之后才会变成已验证。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 已验证 | 未验证 | 未验证 | 未验证 |
| [推理流水线（image-to-image / inpainting）](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | 未验证 | 未验证 | 不适用 | 未验证 |
| [文生图 LoRA 微调](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image) | 未验证 | 未验证 | 不适用 | 未验证 |
| [DreamBooth LoRA 微调](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth) | 未验证 | 未验证 | 不适用 | 未验证 |
