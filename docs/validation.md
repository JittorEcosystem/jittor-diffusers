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
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="consistency-distillation"></a>

## 一致性蒸馏

上游示例: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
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
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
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
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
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
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="server"></a>

## 服务端

上游示例: [`examples/server`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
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
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="vqgan"></a>

## VQGAN

上游示例: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本环境里 diffusers 0.43 的官方训练示例无法导入 transformers——diffusers 需要 huggingface_hub>=1.0（from huggingface_hub import resolve_revision），而 transformers 4.56.2 要求 hub<1.0；transformers 5.x 又因 shim 报告 torch 2.0.2（<2.6）而禁用 PyTorch。这是上游依赖区间冲突，需要在 jittor-compat 修复 torchao 导入（Jittor/jittor#18190）并用可加载 PyTorch 的 transformers 版本后重跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |
