# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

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

<a id="cuda-retest"></a>

## 其他计图版本的 CUDA 复测

下表按各任务的退出码记录结果，仅覆盖所列配置。适配版通过仅代表相应改动下的表现。支持表仍按仓库固定版本判定。

2026-12-24 · 1 × NVIDIA GeForce RTX 4090 · [Jittor `afc36265a2e3`](https://github.com/Jittor/jittor/commit/afc36265a2e3ab8ef2d9dc5195317d540d2e5df5) · Diffusers `e84bda1c0005`

| 任务 | 结果 | 运行范围与结果 |
| --- | --- | --- |
| [Amused 模型训练](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 通过 | 官方脚本以 16×16 小模型训练两步，64 个权重张量全部更新。 |
| [CogVideo 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 失败 | 文生视频训练在缩放时混用了 CPU 和 CUDA 张量，小模型和 2B 均失败。小模型图生视频在反向传播时检测到原地修改。 |
| [CogView4 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 失败 | 小模型训练在加载 GLM 文本编码器时失败。旋转位置编码的幂运算在 meta 设备检查中触发 AttributeError。 |
| [Cosmos 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 失败 | 单独运行官方训练时，Qwen2.5-VL 旋转位置编码在 meta 设备检查中触发 AttributeError。附加检查还发现 vector_norm 不接受 dtype 参数。 |
| [Cosmos3 视频生成](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 失败 | 官方推理入口增加离线小模型选项后，迁移至 CUDA 时仍有 meta 张量没有数据，未生成视频。 |
| [Flux 控制](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 通过 | 官方全参和 LoRA 脚本分别训练两步，重新加载后均在 GPU 上生成 32×32 图像。仅覆盖小模型。 |
| [Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 通过 | 小模型的官方 prior 和 decoder 脚本各训练两步，分别更新 32 和 184 个张量。两阶段推理输出 32×32 图像。 |
| [模型搜索](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 通过 | 适配版按关键词检索本地 tiny Stable Diffusion 快照，完成文生图、图生图和局部重绘。未测试在线搜索。 |
| [性能分析](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 通过 | 适配版使用 32×32 FLUX 小模型，检查潜变量、解码、五次计时和区域编译。编译与即时执行的最大绝对误差为 4.77e-7。 |
| [强化学习](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 通过 | 补齐离线权重索引后，适配版使用预训练权重完成 Push-T 和 Hopper 推理。两种引导强度下的 Hopper 各运行三步，均未回退到 CPU。 |
| [研究项目](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 通过 | 小模型适配测试覆盖 VAE 编解码及五条两步训练路径，包括 Huber 文生图、DreamBooth、LoRA、多词元文本反演和 DPO。其余项目未测。 |
| [异步服务端](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 通过 | 适配版使用本地生成的小模型和 DavyMorgan/tiny-sd35-pipe，核验并发请求生成的 PNG、错误响应及清理。未测默认的 SD3.5 Medium。 |
