# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

带链接的状态显示该任务在对应设备上最近一次复测的结果。点击查看计图版本和测试范围。“适配通过”表示使用了框架补丁或调整过的示例。其余状态沿用仓库固定版本的验证记录。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 未验证 | 未验证 | 未验证 | 已验证 |
| [高级扩散训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training) | [复测通过](validation.md#retest-cpu-2026-12-29-advanced-diffusion-training) | 已验证 | 不适用 | 阻塞 |
| [Amused 模型训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | [适配通过](validation.md#retest-cpu-2026-12-28-amused) | [复测通过](validation.md#retest-cuda-2026-12-24-amused) | 不适用 | 阻塞 |
| [CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | [适配通过](validation.md#retest-cpu-2026-12-28-cogvideo) | [适配通过](validation.md#retest-cuda-2026-12-29-cogvideo) | 不适用 | 阻塞 |
| [CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | [适配通过](validation.md#retest-cpu-2026-12-28-cogview4-control) | [适配通过](validation.md#retest-cuda-2026-12-29-cogview4-control) | 不适用 | 阻塞 |
| [社区示例](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community) | [复测通过](validation.md#retest-cpu-2026-12-29-community) | 已验证 | 不适用 | 阻塞 |
| [一致性蒸馏](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | [适配通过](validation.md#retest-cpu-2026-12-29-consistency-distillation-r2) | 已验证 | 不适用 | 阻塞 |
| [ControlNet](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet) | [复测通过](validation.md#retest-cpu-2026-12-29-controlnet) | 已验证 | 不适用 | 阻塞 |
| [Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | [适配通过](validation.md#retest-cpu-2026-12-28-cosmos) | [复测通过](validation.md#retest-cuda-2026-12-28-cosmos) | 不适用 | 阻塞 |
| [Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | [适配通过](validation.md#retest-cpu-2026-12-28-cosmos3) | [适配通过](validation.md#retest-cuda-2026-12-29-cosmos3) | 不适用 | 阻塞 |
| [自定义扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion) | [复测通过](validation.md#retest-cpu-2026-12-29-custom-diffusion) | 已验证 | 不适用 | 阻塞 |
| [离散扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion) | [复测通过](validation.md#retest-cpu-2026-12-29-discrete-diffusion) | 已验证 | 不适用 | 阻塞 |
| [DreamBooth](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth) | 已验证 | 已验证 | 不适用 | 已验证 |
| [Flux 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | [复测通过](validation.md#retest-cpu-2026-12-28-flux-control) | [复测通过](validation.md#retest-cuda-2026-12-24-flux-control) | 不适用 | 阻塞 |
| [推理](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | [复测通过](validation.md#retest-cpu-2026-12-29-inference) | 已验证 | 不适用 | 已验证 |
| [InstructPix2Pix](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix) | [复测通过](validation.md#retest-cpu-2026-12-29-instruct-pix2pix) | 已验证 | 不适用 | 阻塞 |
| [Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | [适配通过](validation.md#retest-cpu-2026-12-29-kandinsky2-2) | [复测通过](validation.md#retest-cuda-2026-12-24-kandinsky2-2) | 不适用 | 阻塞 |
| [模型搜索](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | [适配通过](validation.md#retest-cpu-2026-12-28-model-search) | [适配通过](validation.md#retest-cuda-2026-12-24-model-search) | 不适用 | 阻塞 |
| [性能分析](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | [适配通过](validation.md#retest-cpu-2026-12-28-profiling) | [适配通过](validation.md#retest-cuda-2026-12-24-profiling) | 不适用 | 阻塞 |
| [强化学习](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | [适配通过](validation.md#retest-cpu-2026-12-28-reinforcement-learning) | [适配通过](validation.md#retest-cuda-2026-12-24-reinforcement-learning) | 不适用 | 阻塞 |
| [研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | [适配通过](validation.md#retest-cpu-2026-12-29-research-projects-r2) | [适配通过](validation.md#retest-cuda-2026-12-29-research-projects-r2) | 不适用 | 阻塞 |
| [异步服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | [适配通过](validation.md#retest-cpu-2026-12-28-server-async) | [适配通过](validation.md#retest-cuda-2026-12-24-server-async) | 不适用 | 阻塞 |
| [服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server) | [适配通过](validation.md#retest-cpu-2026-12-29-server) | 已验证 | 不适用 | 阻塞 |
| [T2I-Adapter](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter) | [适配通过](validation.md#retest-cpu-2026-12-29-t2i-adapter) | 已验证 | 不适用 | 阻塞 |
| [文生图](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image) | 已验证 | 已验证 | 不适用 | 已验证 |
| [文本反演](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion) | 已验证 | 已验证 | 不适用 | 已验证 |
| [无条件图像生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation) | [复测通过](validation.md#retest-cpu-2026-12-29-unconditional-image-generation) | 已验证 | 不适用 | 阻塞 |
| [VQGAN](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan) | [适配通过](validation.md#retest-cpu-2026-12-29-vqgan) | 已验证 | 不适用 | 阻塞 |

[CPU 与 CUDA 复测记录](validation.md#example-retests)
