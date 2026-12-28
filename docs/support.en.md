# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is upgraded only after a real run bound to the current pin.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Unverified | Unverified | Unverified | Verified |
| [Advanced diffusion training](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training) | Unverified | Verified | Not applicable | Blocked |
| [Amused training](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | Unverified | Blocked | Not applicable | Blocked |
| [CogVideo](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | Unverified | Blocked | Not applicable | Blocked |
| [CogView4 control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | Unverified | Blocked | Not applicable | Blocked |
| [Community examples](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community) | Unverified | Verified | Not applicable | Blocked |
| [Consistency distillation](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | Unverified | Verified | Not applicable | Blocked |
| [ControlNet](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet) | Unverified | Verified | Not applicable | Blocked |
| [Cosmos](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | Unverified | Blocked | Not applicable | Blocked |
| [Cosmos3](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | Unverified | Blocked | Not applicable | Blocked |
| [Custom diffusion](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion) | Unverified | Verified | Not applicable | Blocked |
| [Discrete diffusion](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion) | Unverified | Verified | Not applicable | Blocked |
| [DreamBooth](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth) | Verified | Verified | Not applicable | Verified |
| [Flux control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | Unverified | Blocked | Not applicable | Blocked |
| [Inference](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | Unverified | Verified | Not applicable | Verified |
| [InstructPix2Pix](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix) | Unverified | Verified | Not applicable | Blocked |
| [Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | Unverified | Blocked | Not applicable | Blocked |
| [Model search](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | Unverified | Blocked | Not applicable | Blocked |
| [Profiling](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | Unverified | Blocked | Not applicable | Blocked |
| [Reinforcement learning](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | Unverified | Blocked | Not applicable | Blocked |
| [Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | Unverified | Blocked | Not applicable | Blocked |
| [Async server](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | Unverified | Blocked | Not applicable | Blocked |
| [Server](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server) | Unverified | Verified | Not applicable | Blocked |
| [T2I-Adapter](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter) | Unverified | Verified | Not applicable | Blocked |
| [Text-to-image](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image) | Verified | Verified | Not applicable | Verified |
| [Textual inversion](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion) | Verified | Verified | Not applicable | Verified |
| [Unconditional image generation](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation) | Unverified | Verified | Not applicable | Blocked |
| [VQGAN](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan) | Unverified | Verified | Not applicable | Blocked |

[CUDA retest on a separate Jittor revision](validation.en.md#cuda-retest)
