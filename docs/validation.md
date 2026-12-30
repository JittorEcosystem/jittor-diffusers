# 验证记录

[中文](validation.md) · [English](validation.en.md)

各任务的设备表记录仓库固定版本的状态。其他计图版本的 CPU 和 CUDA 复测按日期单独列出。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：14 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 已验证 |

**官方套件 / Ascend**

- `smoke`：采集 38、通过 38、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `e84bda1c0005`

<a id="advanced-diffusion-training"></a>

## 高级扩散训练

上游示例: [`examples/advanced_diffusion_training`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_dreambooth_lora_sd15_advanced.py |

证据：`support/results.json` 的 `advanced-diffusion-training:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="amused"></a>

## Amused 模型训练

上游示例: [`examples/amused`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="cogvideo"></a>

## CogVideo 视频生成

上游示例: [`examples/cogvideo`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="cogview4-control"></a>

## CogView4 控制

上游示例: [`examples/cogview4-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="community"></a>

## 社区示例

上游示例: [`examples/community`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite community modules,composable_stable_diffusion.py |

证据：`support/results.json` 的 `community:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="consistency-distillation"></a>

## 一致性蒸馏

上游示例: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_lcm_distill_lora_sdxl.py |

证据：`support/results.json` 的 `consistency-distillation:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="controlnet"></a>

## ControlNet

上游示例: [`examples/controlnet`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_controlnet.py |

证据：`support/results.json` 的 `controlnet:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="cosmos"></a>

## Cosmos 视频生成

上游示例: [`examples/cosmos`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="cosmos3"></a>

## Cosmos3 视频生成

上游示例: [`examples/cosmos3`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="custom-diffusion"></a>

## 自定义扩散

上游示例: [`examples/custom_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite examples/custom_diffusion/train_custom_diffusion.py |

证据：`support/results.json` 的 `custom-diffusion:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="discrete-diffusion"></a>

## 离散扩散

上游示例: [`examples/discrete_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_llada2.py |

证据：`support/results.json` 的 `discrete-diffusion:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="dreambooth"></a>

## DreamBooth

上游示例: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 已验证 | official suite examples/dreambooth/train_dreambooth.py |

证据：`support/results.json` 的 `dreambooth:cpu`（`python tools/run_upstream_tests.py` 生成）。
| NVIDIA / CUDA | 已验证 | official suite examples/dreambooth/train_dreambooth.py |

证据：`support/results.json` 的 `dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official dreambooth example: two training steps then a full pipeline save on tiny-sd |

证据：`support/results.json` 的 `example:dreambooth:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="flux-control"></a>

## Flux 控制

上游示例: [`examples/flux-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="inference"></a>

## 推理

上游示例: [`examples/inference`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite image_to_image.py,inpainting.py |

证据：`support/results.json` 的 `inference:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official examples/inference scripts (deprecated import-only stubs for StableDiffusionImg2ImgPipeline and StableDiffusionInpaintPipeline) both execute with exit 0 |

证据：`support/results.json` 的 `example:inference:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="instruct-pix2pix"></a>

## InstructPix2Pix

上游示例: [`examples/instruct_pix2pix`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_instruct_pix2pix.py |

证据：`support/results.json` 的 `instruct-pix2pix:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="kandinsky2-2"></a>

## Kandinsky 2.2

上游示例: [`examples/kandinsky2_2`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="model-search"></a>

## 模型搜索

上游示例: [`examples/model_search`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="profiling"></a>

## 性能分析

上游示例: [`examples/profiling`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="reinforcement-learning"></a>

## 强化学习

上游示例: [`examples/reinforcement_learning`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="research-projects"></a>

## 研究项目

上游示例: [`examples/research_projects`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="server-async"></a>

## 异步服务端

上游示例: [`examples/server-async`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：serverasync.py 在模块导入期就把 server_config.model 固定为 stabilityai/stable-diffusion-3.5-medium（没有 MODEL_PATH 环境覆盖），镜像返回 403 GatedRepoError；本环境无该 gated 模型授权，无法启动。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="server"></a>

## 服务端

上游示例: [`examples/server`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite server.py |

证据：`support/results.json` 的 `server:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="t2i-adapter"></a>

## T2I-Adapter

上游示例: [`examples/t2i_adapter`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_t2i_adapter_sdxl.py |

证据：`support/results.json` 的 `t2i-adapter:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="text-to-image"></a>

## 文生图

上游示例: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 已验证 | official suite examples/text_to_image/train_text_to_image.py |

证据：`support/results.json` 的 `text-to-image:cpu`（`python tools/run_upstream_tests.py` 生成）。
| NVIDIA / CUDA | 已验证 | official suite examples/text_to_image/train_text_to_image.py |

证据：`support/results.json` 的 `text-to-image:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official text_to_image example: two steps on an imagefolder with captions, model saved |

证据：`support/results.json` 的 `example:text-to-image:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="textual-inversion"></a>

## 文本反演

上游示例: [`examples/textual_inversion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 已验证 | official suite examples/textual_inversion/textual_inversion.py |

证据：`support/results.json` 的 `textual-inversion:cpu`（`python tools/run_upstream_tests.py` 生成）。
| NVIDIA / CUDA | 已验证 | official suite examples/textual_inversion/textual_inversion.py |

证据：`support/results.json` 的 `textual-inversion:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official textual_inversion example: two steps, learned embeddings saved |

证据：`support/results.json` 的 `example:textual-inversion:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="unconditional-image-generation"></a>

## 无条件图像生成

上游示例: [`examples/unconditional_image_generation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_unconditional.py |

证据：`support/results.json` 的 `unconditional-image-generation:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="vqgan"></a>

## VQGAN

上游示例: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite train_vqgan.py |

证据：`support/results.json` 的 `vqgan:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="example-retests"></a>

## CPU 与 CUDA 复测记录

各批次只覆盖所列配置。CPU 按单台主机记录，CUDA 按单张显卡记录。部分通过包括同一任务中有成功和失败的路径，或只覆盖部分研究项目。

### CPU · 2026-12-29 · 第 2 轮

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-29-consistency-distillation-r2"></a>[一致性蒸馏](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | 1 × AMD EPYC 9554 | 适配通过 | 小型 SDXL LCM LoRA 保留随机采样坐标，改用 PIL 裁剪。原样本随机裁剪、非方图随机裁剪和中心裁剪各训练两步，参数均有更新并保存了权重。12 组裁剪结果与对应像素切片一致。 |
| <a id="retest-cpu-2026-12-29-research-projects-r2"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | 适配通过 | 清单内 44 个入口均完成单设备小模型测试，含 43 个两步训练和 1 个 VAE 编解码。沿用前轮 11 项，另 33 项均记录两次非零参数更新。33 项中包含 BF16 文本反演复测。FLUX 使用 FP32，Sana 用中心差分近似方向导数。未验证原生分布式、量化、第三方后端或完整训练。 |

### NVIDIA / CUDA · 2026-12-29 · 第 2 轮

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-research-projects-r2"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 清单内 44 个入口均完成单设备小模型测试，含 43 个两步训练和 1 个 VAE 编解码。沿用前轮 11 项，另 33 项均记录两次非零参数更新。同步执行，AutoencoderKL、FLUX 和 Sana 修复后分次通过。GLIGEN 异步执行问题仍未确认解决。FLUX 使用 FP32，Sana 用中心差分近似方向导数。未验证原生分布式、量化、第三方后端或完整训练。 |

### CPU · 2026-12-29

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-29-advanced-diffusion-training"></a>[高级扩散训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training) | 1 × AMD EPYC 9554 | 复测通过 | SD 1.5 的高级 DreamBooth LoRA 脚本用小模型训练两步，参数有更新。 |
| <a id="retest-cpu-2026-12-29-community"></a>[社区示例](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community) | 1 × AMD EPYC 9554 | 复测通过 | 小型 StableDiffusionMegaPipeline 完成两步文生图，输出 64×64 图像。仅覆盖这一条社区管线。 |
| <a id="retest-cpu-2026-12-29-consistency-distillation"></a>[一致性蒸馏](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | 1 × AMD EPYC 9554 | 部分通过 | 小型 SDXL LCM LoRA 使用中心裁剪训练两步并更新参数。随机裁剪仍因 PIL 图像不支持下标访问而失败。 |
| <a id="retest-cpu-2026-12-29-controlnet"></a>[ControlNet](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet) | 1 × AMD EPYC 9554 | 复测通过 | 小型 ControlNet 用配对图像训练两步，参数有更新并保存了权重。 |
| <a id="retest-cpu-2026-12-29-custom-diffusion"></a>[自定义扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion) | 1 × AMD EPYC 9554 | 复测通过 | 小模型训练两步，保存了自定义注意力权重和新增词元的嵌入。 |
| <a id="retest-cpu-2026-12-29-discrete-diffusion"></a>[离散扩散](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion) | 1 × AMD EPYC 9554 | 复测通过 | LLaDA2 脚本使用随机初始化的小型 Qwen2 和模拟数据训练两步，参数有更新。 |
| <a id="retest-cpu-2026-12-29-inference"></a>[推理](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | 1 × AMD EPYC 9554 | 复测通过 | 使用示例入口提供的管线和小模型，图生图和局部重绘各生成一张 64×64 图像。 |
| <a id="retest-cpu-2026-12-29-instruct-pix2pix"></a>[InstructPix2Pix](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix) | 1 × AMD EPYC 9554 | 复测通过 | 小模型用配对图像和编辑指令训练两步，参数有更新并保存了模型。 |
| <a id="retest-cpu-2026-12-29-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × AMD EPYC 9554 | 适配通过 | 两个官方 LoRA 脚本改用 PEFT，Prior 和 Decoder 小模型各训练两步。独立进程回读的 56 个张量全部一致，两阶段推理生成 32×32 图像。 |
| <a id="retest-cpu-2026-12-29-research-projects"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | 部分通过 | 小模型完成 11 条两步训练、VAE 编解码及 27 项组件检查。44 个入口均通过帮助命令检查。3 条 ONNX Runtime 示例和 BF16 文本反演改用计图运行，未验证原生 ONNX Runtime、IPEX 等后端。 |
| <a id="retest-cpu-2026-12-29-server"></a>[服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server) | 1 × AMD EPYC 9554 | 适配通过 | 服务端增加 CPU 分支后，FastAPI 测试客户端用小型 SD3 生成并下载了 32×32 图像。 |
| <a id="retest-cpu-2026-12-29-t2i-adapter"></a>[T2I-Adapter](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter) | 1 × AMD EPYC 9554 | 适配通过 | 将小型适配器的下采样倍率调整为 4 以匹配小型 SDXL，训练两步并更新参数。 |
| <a id="retest-cpu-2026-12-29-unconditional-image-generation"></a>[无条件图像生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation) | 1 × AMD EPYC 9554 | 复测通过 | 小型 UNet 完成两步训练和采样，保存了模型权重。 |
| <a id="retest-cpu-2026-12-29-vqgan"></a>[VQGAN](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan) | 1 × AMD EPYC 9554 | 适配通过 | 小型生成器和判别器各更新一次，判别器的 14 个张量回读一致。离线测试使用冻结的随机初始化 ResNet18 提取特征，未覆盖默认的预训练 VGG19。 |

### NVIDIA / CUDA · 2026-12-29

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-research-projects"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | 部分通过 | 显式选择 CUDA 后，小模型完成 10 条两步训练及 VAE 编解码。44 个入口均通过帮助命令检查。27 项组件检查分次通过。GLIGEN 在独立同步进程中通过，异步非法内存访问仍未解决。PixArt 改用等价的 GELU 近似公式。未覆盖全部后端训练。 |

### NVIDIA / CUDA · 2026-12-29

[Jittor `21bca8338213`](https://github.com/Jittor/jittor/commit/21bca83382130f88460de21ec8d7ca247475d5b7) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-cogvideo"></a>[CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 缩放前将视频帧移至训练设备。2B 和小模型文生视频、小模型图生视频均完成两步 LoRA 训练，重载后各生成 8 帧。2B 基础推理首次失败，切换节点并关闭异步执行后生成 8 帧 192×128 视频。 |
| <a id="retest-cuda-2026-12-29-cogview4-control"></a>[CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 原脚本在短提示词下复现掩码长度冲突。按编码长度补齐掩码后，小模型在短提示词和长度对齐的输入下各训练两步，分别更新全部 44 个张量。未测 6B。 |
| <a id="retest-cuda-2026-12-29-cosmos3"></a>[Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 仅对音频分词器关闭低内存加载。离线小模型的命令行、文生视频和图生视频各输出 5 帧 32×32 视频，后两项按小模型调整 VAE 倍率。未测 Nano。 |

### CPU · 2026-12-28

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-28-amused"></a>[Amused 模型训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 1 × AMD EPYC 9554 | 适配通过 | 计图加装 PIL 裁剪和参数迁移补丁。官方脚本用 16×16 小模型训练两步，64 个权重张量全部更新。 |
| <a id="retest-cpu-2026-12-28-cogvideo"></a>[CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × AMD EPYC 7763 | 适配通过 | 使用带兼容性补丁的计图。官方脚本完成 2B 和小模型文生视频、小模型图生视频 LoRA 训练，各两步。重载后各生成 8 帧 32×32 视频。 |
| <a id="retest-cpu-2026-12-28-cogview4-control"></a>[CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × AMD EPYC 9554 | 适配通过 | 使用带补丁的计图，训练脚本改用 CPU 并对齐短提示词掩码。小模型训练两步，44 个张量全部更新，重载与重复推理通过。 |
| <a id="retest-cpu-2026-12-28-cosmos"></a>[Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × AMD EPYC 9554 | 适配通过 | 计图加装注意力和向量范数补丁。小模型完成两步 LoRA 训练和独立进程评估，输出 9 帧 32×32 视频。 |
| <a id="retest-cpu-2026-12-28-cosmos3"></a>[Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × AMD EPYC 7763 | 适配通过 | 直接调用 CPU 管线，官方命令行仅检查导入。Nano 文生视频输出 9 帧 384×256 视频。调整小模型 VAE 倍率后，文生视频和图生视频各输出 5 帧。 |
| <a id="retest-cpu-2026-12-28-flux-control"></a>[Flux 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 1 × x86-64 CPU | 复测通过 | 小模型官方全参和 LoRA 脚本各训练两步。66 个全参张量均更新，16 组 LoRA 增量均非零，重载后各输出 32×32 图像。 |
| <a id="retest-cpu-2026-12-28-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × AMD EPYC 9554 | 部分通过 | 官方 prior 和 decoder 小模型各训练两步，两阶段推理输出 32×32 图像。两个官方 LoRA 脚本仍有参数不兼容问题，独立 PEFT 入口通过。 |
| <a id="retest-cpu-2026-12-28-model-search"></a>[模型搜索](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 1 × AMD EPYC 9554 | 适配通过 | 离线检索本地小模型，文生图、图生图和局部重绘均生成 64×64 图像。未测在线检索。 |
| <a id="retest-cpu-2026-12-28-profiling"></a>[性能分析](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 1 × AMD EPYC 9554 | 适配通过 | 适配版 FLUX 小模型完成潜变量采集、解码、五次计时和区域回放。回放与即时执行最大绝对误差为 4.77e-7。 |
| <a id="retest-cpu-2026-12-28-reinforcement-learning"></a>[强化学习](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 1 × AMD EPYC 9554 | 适配通过 | 适配版使用预训练权重完成 Push-T 推理。Hopper 有引导和无引导各运行三步，未测训练或长程评估。 |
| <a id="retest-cpu-2026-12-28-research-projects"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | 部分通过 | 适配版完成 VAE 编解码和五条两步训练路径，包括 Huber 文生图、DreamBooth、LoRA、多词元文本反演和 DPO。44 个入口中仍有 18 个未通过帮助命令检查。 |
| <a id="retest-cpu-2026-12-28-server-async"></a>[异步服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 1 × AMD EPYC 9554 | 适配通过 | 适配版使用 SD3 和 SD3.5 小模型，各处理两条并发请求，生成不同的 32×32 PNG，并检查错误响应和请求清理。 |

### NVIDIA / CUDA · 2026-12-28

[Jittor `21bca8338213`](https://github.com/Jittor/jittor/commit/21bca83382130f88460de21ec8d7ca247475d5b7) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-28-cogvideo"></a>[CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | 部分通过 | 小模型图生视频训练和 2B 基础推理均生成 8 帧。小模型和 2B 文生视频训练在双线性缩放时仍混用 CPU 与 CUDA 张量。 |
| <a id="retest-cuda-2026-12-28-cogview4-control"></a>[CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | 部分通过 | 官方脚本在提示词长度对齐时训练两步，44 个张量全部更新。短提示词的掩码长度为 4，目标长度为 16，原脚本失败。修正示例副本后通过。 |
| <a id="retest-cuda-2026-12-28-cosmos"></a>[Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × NVIDIA GeForce RTX 4090 | 复测通过 | 官方脚本完成小模型 LoRA 训练和重载评估，20 个 B 或上投影矩阵均非零，生成 9 帧 32×32 视频。 |
| <a id="retest-cuda-2026-12-28-cosmos3"></a>[Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | 复测阻塞 | 离线小模型在迁移到 CUDA 时仍有 meta 张量缺少数据，未生成视频。 |

<a id="cuda-retest"></a>

### NVIDIA / CUDA · 2026-12-24

[Jittor `afc36265a2e3`](https://github.com/Jittor/jittor/commit/afc36265a2e3ab8ef2d9dc5195317d540d2e5df5) · Diffusers `e84bda1c0005`

| 任务 | 设备 | 结果 | 运行范围与结果 |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-24-amused"></a>[Amused 模型训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 1 × NVIDIA GeForce RTX 4090 | 复测通过 | 官方脚本以 16×16 小模型训练两步，64 个权重张量全部更新。 |
| <a id="retest-cuda-2026-12-24-cogvideo"></a>[CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | 复测阻塞 | 文生视频训练在缩放时混用了 CPU 和 CUDA 张量，小模型和 2B 均失败。小模型图生视频在反向传播时检测到原地修改。 |
| <a id="retest-cuda-2026-12-24-cogview4-control"></a>[CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | 复测阻塞 | 小模型训练在加载 GLM 文本编码器时失败。旋转位置编码的幂运算在 meta 设备检查中触发 AttributeError。 |
| <a id="retest-cuda-2026-12-24-cosmos"></a>[Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × NVIDIA GeForce RTX 4090 | 复测阻塞 | 单独运行官方训练时，Qwen2.5-VL 旋转位置编码在 meta 设备检查中触发 AttributeError。附加检查还发现 vector_norm 不接受 dtype 参数。 |
| <a id="retest-cuda-2026-12-24-cosmos3"></a>[Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | 复测阻塞 | 官方推理入口增加离线小模型选项后，迁移至 CUDA 时仍有 meta 张量没有数据，未生成视频。 |
| <a id="retest-cuda-2026-12-24-flux-control"></a>[Flux 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 1 × NVIDIA GeForce RTX 4090 | 复测通过 | 官方全参和 LoRA 脚本分别训练两步，重新加载后均在 GPU 上生成 32×32 图像。仅覆盖小模型。 |
| <a id="retest-cuda-2026-12-24-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × NVIDIA GeForce RTX 4090 | 复测通过 | 小模型的官方 prior 和 decoder 脚本各训练两步，分别更新 32 和 184 个张量。两阶段推理输出 32×32 图像。 |
| <a id="retest-cuda-2026-12-24-model-search"></a>[模型搜索](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 适配版按关键词检索本地 tiny Stable Diffusion 快照，完成文生图、图生图和局部重绘。未测试在线搜索。 |
| <a id="retest-cuda-2026-12-24-profiling"></a>[性能分析](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 适配版使用 32×32 FLUX 小模型，检查潜变量、解码、五次计时和区域编译。编译与即时执行的最大绝对误差为 4.77e-7。 |
| <a id="retest-cuda-2026-12-24-reinforcement-learning"></a>[强化学习](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 补齐离线权重索引后，适配版使用预训练权重完成 Push-T 和 Hopper 推理。两种引导强度下的 Hopper 各运行三步，均未回退到 CPU。 |
| <a id="retest-cuda-2026-12-24-research-projects"></a>[研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | 部分通过 | 小模型适配测试覆盖 VAE 编解码及五条两步训练路径，包括 Huber 文生图、DreamBooth、LoRA、多词元文本反演和 DPO。其余项目未测。 |
| <a id="retest-cuda-2026-12-24-server-async"></a>[异步服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 1 × NVIDIA GeForce RTX 4090 | 适配通过 | 适配版使用本地生成的小模型和 DavyMorgan/tiny-sd35-pipe，核验并发请求生成的 PNG、错误响应及清理。未测默认的 SD3.5 Medium。 |
