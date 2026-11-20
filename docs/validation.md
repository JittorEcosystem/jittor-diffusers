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
| NVIDIA / CUDA | 未验证 | 在 Jittor `0ab80932e` 和兼容候选修复下，官方 高级 SD1.5 LoRA 在 RTX 4090 使用 tiny SD 与上游自带图像样本，完成 2 步并保存权重。保存的张量均为有限值，48 个零初始化 LoRA 输出投影发生更新，最终报告的 loss 为 1.07，后端回退 0 次。固定 Jittor 版本仍待复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="amused"></a>

## Amused 模型训练

上游示例: [`examples/amused`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 固定 Jittor 版本的 RTX 4090 复跑在 VQModel 权重加载时收到了空子模块。在 Jittor `0ab80932e` 加兼容候选修复并修正 UVit checkpoint 关键字传递后，aMUSEd-256 保留梯度重算，完成两次 FP16 LoRA 训练迭代并保存 checkpoint-2。FP16 梯度缩放器跳过一次更新，CUDA 优化器状态确认一次实际更新。保存的 LoRA 权重和优化器状态均为有限值，回退次数为 0。 |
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
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 加兼容候选修复后，ComposableStableDiffusionPipeline 使用 tiny SD 权重在 RTX 4090 生成并保存一张 64×64 PNG。UNet、VAE 和文本编码器均在 CUDA，回退 0 次。固定 Jittor 版本仍需复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="consistency-distillation"></a>

## 一致性蒸馏

上游示例: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 在 Jittor `0ab80932e` 和兼容候选修复下，官方 SDXL LCM 蒸馏 在 RTX 4090 使用 tiny SDXL 教师和原缓存图文数据，完成 2 步并保存权重。保存的张量均为有限值，177 个零初始化 LoRA 输出投影发生更新，最终报告的 loss 为 0.00128，后端回退 0 次。固定 Jittor 版本仍待复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="controlnet"></a>

## ControlNet

上游示例: [`examples/controlnet`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 在 Jittor `0ab80932e` 和兼容候选修复下，官方 ControlNet 在 RTX 4090 使用 tiny SD、tiny ControlNet 和 fill10，完成 6 步并保存权重。保存的张量均为有限值，相比第 3 步检查点有 170 个张量更新，最终报告的 loss 为 1.03，后端回退 0 次。固定 Jittor 版本仍待复验。 |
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
| NVIDIA / CUDA | 未验证 | 归档日志来自原生 PyTorch。Jittor 0ab80932e 加 checkpoint、MultivariateNormal 放置和抗锯齿缩放修复后，未修改的官方脚本在 RTX 4090 以完整 SD1.5 权重和四张本地合成输入完成两步 FP16 训练。保存及重载 32 个注意力张量和一个有限值词嵌入。默认图像预处理和安全检查器完成 25 步去噪后的验证，TensorBoard 保存一张 512×512 PNG，后端回退 0 次。固定框架版本仍待验证。Slurm 194634。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="discrete-diffusion"></a>

## 离散扩散

上游示例: [`examples/discrete_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 加兼容与 CPU BF16 写入修复后，Qwen2.5-0.5B 缩容时重叠词嵌入逐值保持。官方 LLaDA2 用原 8 条合成输入在 RTX 4090 上完成 2 步，loss 35.4411、34.8361。最终 290 个张量均为有限值，182 个张量较初始权重有更新，回退 0 次。固定 Jittor 版本仍待复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="dreambooth"></a>

## DreamBooth

上游示例: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 已验证 | official suite examples/dreambooth/train_dreambooth.py |

证据：`support/results.json` 的 `dreambooth:cpu`（`python tools/run_upstream_tests.py` 生成）。
| NVIDIA / CUDA | 未验证 | 归档 CUDA 日志来自原生 PyTorch。该官方示例仍需在 Jittor CUDA 上复跑。 |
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
| NVIDIA / CUDA | 阻塞 | RTX 4090 复跑图生图和修补的当前管线路径时，兼容层缺少 torch.nn.parameter.is_lazy，管线初始化失败。 在 `0ab80932e` 加候选修复后，两条当前管线分别生成了一张 64×64 图像，RTX 4090 实测回退次数为 0。固定 Jittor 版本仍需复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official examples/inference scripts (deprecated import-only stubs for StableDiffusionImg2ImgPipeline and StableDiffusionInpaintPipeline) both execute with exit 0 |

证据：`support/results.json` 的 `example:inference:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="instruct-pix2pix"></a>

## InstructPix2Pix

上游示例: [`examples/instruct_pix2pix`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 加兼容候选修复后，官方 InstructPix2Pix 以 tiny SD 和原小型图像编辑数据在 RTX 4090 上完成 6 步并保存管线。最终权重均为有限值，检查点 3 至 6 有 304 个 UNet 张量更新，最终 loss 0.928，后端回退 0 次。固定 Jittor 版本仍需复验。 |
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
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 加兼容候选修复后，官方 SD3 服务以 tiny-SD3 权重在 RTX 4090 接受图像生成请求，HTTP 200 响应提供可下载和解码的 32×32 PNG，后端回退 0 次。固定 Jittor 版本尚待复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="t2i-adapter"></a>

## T2I-Adapter

上游示例: [`examples/t2i_adapter`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 在 Jittor `0ab80932e` 和兼容候选修复下，官方 SDXL T2I-Adapter 在 RTX 4090 使用 tiny SDXL、tiny Adapter 和 fill10，完成 9 步并保存权重。保存的张量均为有限值，相比第 3 步检查点有 20 个张量更新，最终报告的 loss 为 1.14，后端回退 0 次。固定 Jittor 版本仍待复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="text-to-image"></a>

## 文生图

上游示例: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 已验证 | official suite examples/text_to_image/train_text_to_image.py |

证据：`support/results.json` 的 `text-to-image:cpu`（`python tools/run_upstream_tests.py` 生成）。
| NVIDIA / CUDA | 未验证 | 归档 CUDA 日志来自原生 PyTorch。该官方示例仍需在 Jittor CUDA 上复跑。 |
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
| NVIDIA / CUDA | 未验证 | 归档日志来自原生 PyTorch。在 Jittor 0ab80932e 加 checkpoint 与设备放置修复的候选环境中，原 Textual Inversion 脚本用完整 SD1.5 权重和四张本地合成图像，在 RTX 4090 上完成两步 FP16 训练，loss 为 0.199 和 0.445。保存的 <cat> 向量尺寸为 1×768，所有元素均为有限值并与初始化向量不同，后端回退 0 次。固定框架版本仍待验证。Slurm 194629。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official textual_inversion example: two steps, learned embeddings saved |

证据：`support/results.json` 的 `example:textual-inversion:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="unconditional-image-generation"></a>

## 无条件图像生成

上游示例: [`examples/unconditional_image_generation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 归档 CUDA 日志来自原生 PyTorch。该官方示例仍需在 Jittor CUDA 上复跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |

<a id="vqgan"></a>

## VQGAN

上游示例: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 归档 CUDA 日志来自原生 PyTorch。该官方示例仍需在 Jittor CUDA 上复跑。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：diffusers 依赖与官方 smoke 套件（38/38）可运行；该示例需要大型预训练管线与数据集（FLUX/SDXL/SD3/CogVideo/Cosmos 等，单个权重 5-50 GB），本机只具备 tiny-sd。tiny-sd 可运行的 dreambooth、text_to_image、textual_inversion 已单独验证。 |
