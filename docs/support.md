# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测优先；其余按常用核心任务排序。状态只有在绑定当前 pin 的真实执行记录之后才会升级。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 未验证 | 未验证 | 未验证 | 已验证 |
| [高级扩散训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Amused 模型训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [社区示例](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [一致性蒸馏](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [ControlNet](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [自定义扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [离散扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [DreamBooth](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth) | 已验证 | 已验证 | 不适用 | 已验证 |
| [Flux 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [推理](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | 未验证 | 已验证 | 不适用 | 已验证 |
| [InstructPix2Pix](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [模型搜索](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [性能分析](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [强化学习](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [异步服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [T2I-Adapter](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [文生图](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image) | 已验证 | 已验证 | 不适用 | 已验证 |
| [文本反演](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion) | 已验证 | 已验证 | 不适用 | 已验证 |
| [无条件图像生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [VQGAN](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan) | 未验证 | 已验证 | 不适用 | 阻塞 |

[其他计图版本的 CUDA 复测](validation.md#cuda-retest)
