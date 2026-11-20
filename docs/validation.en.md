# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 38 collected, 38 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `e84bda1c0005`

<a id="advanced-diffusion-training"></a>

## Advanced diffusion training

Upstream example: [`examples/advanced_diffusion_training`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the official advanced SD1.5 LoRA workflow completed 2 steps and saved weights on an RTX 4090 using tiny SD and the images supplied by upstream. Saved tensors were finite, 48 zero-initialized LoRA output projections changed, and the final reported loss was 1.07, with zero backend fallback. The pinned Jittor version still needs validation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="amused"></a>

## Amused training

Upstream example: [`examples/amused`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The pinned Jittor run on an RTX 4090 stopped in VQModel loading at a None child module. With the compatibility candidates on Jittor `0ab80932e` and UVit checkpoint keyword forwarding fixed, aMUSEd-256 ran two FP16 LoRA training iterations with gradient checkpointing and saved checkpoint-2. The gradient scaler skipped one update and the CUDA optimizer state confirms one completed update. The saved LoRA and optimizer tensors were finite, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="cogvideo"></a>

## CogVideo

Upstream example: [`examples/cogvideo`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="cogview4-control"></a>

## CogView4 control

Upstream example: [`examples/cogview4-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="community"></a>

## Community examples

Upstream example: [`examples/community`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the ComposableStableDiffusionPipeline produced a verified 64×64 PNG on an RTX 4090 using the tiny SD weights. UNet, VAE, and the text encoder were on CUDA, with zero backend fallback. The pinned Jittor version still needs a rerun. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="consistency-distillation"></a>

## Consistency distillation

Upstream example: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the official SDXL LCM distillation workflow completed 2 steps and saved weights on an RTX 4090 using the tiny SDXL teacher and the original cached image-text data. Saved tensors were finite, 177 zero-initialized LoRA output projections changed, and the final reported loss was 0.00128, with zero backend fallback. The pinned Jittor version still needs validation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="controlnet"></a>

## ControlNet

Upstream example: [`examples/controlnet`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the official ControlNet workflow completed 6 steps and saved weights on an RTX 4090 using tiny SD, tiny ControlNet, and fill10. Saved tensors were finite, 170 tensors changed from checkpoint 3, and the final reported loss was 1.03, with zero backend fallback. The pinned Jittor version still needs validation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="cosmos"></a>

## Cosmos

Upstream example: [`examples/cosmos`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="cosmos3"></a>

## Cosmos3

Upstream example: [`examples/cosmos3`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="custom-diffusion"></a>

## Custom diffusion

Upstream example: [`examples/custom_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The archived log used native PyTorch. With the checkpoint, MultivariateNormal placement, and antialiased resize fixes on Jittor 0ab80932e, the unchanged official script completed two FP16 training steps with the full SD1.5 weights and four local synthetic images on an RTX 4090. It saved and reloaded 32 attention tensors and one finite token embedding. The default preprocessing and safety checker completed validation after 25 denoising steps. TensorBoard contained one 512×512 PNG, with zero backend fallback. The pinned framework remains unverified. Slurm 194634. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="discrete-diffusion"></a>

## Discrete diffusion

Upstream example: [`examples/discrete_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e`, the compatibility candidates and the CPU BF16 storage-write fix, Qwen2.5-0.5B retained each overlapping embedding value during resizing. The official LLaDA2 recipe completed two steps on an RTX 4090 using the same eight synthetic inputs, with losses of 35.4411 and 34.8361. All 290 tensors were finite, 182 changed from the initial weights, and fallback was zero. The pinned Jittor version still needs verification. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="dreambooth"></a>

## DreamBooth

Upstream example: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/dreambooth/train_dreambooth.py |

Evidence: `dreambooth:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Unverified | The archived CUDA log used native PyTorch. This official example still needs a Jittor CUDA run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official dreambooth example: two training steps then a full pipeline save on tiny-sd |

Evidence: `example:dreambooth:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="flux-control"></a>

## Flux control

Upstream example: [`examples/flux-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="inference"></a>

## Inference

Upstream example: [`examples/inference`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The current image-to-image and inpainting pipelines stopped during initialization on the RTX 4090 because the compatibility frontend lacks torch.nn.parameter.is_lazy. With the compatibility candidates on `0ab80932e`, the current image-to-image and inpainting pipelines each generated one 64×64 image on an RTX 4090 with zero backend fallback. The pinned Jittor configuration still requires verification. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official examples/inference scripts (deprecated import-only stubs for StableDiffusionImg2ImgPipeline and StableDiffusionInpaintPipeline) both execute with exit 0 |

Evidence: `example:inference:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="instruct-pix2pix"></a>

## InstructPix2Pix

Upstream example: [`examples/instruct_pix2pix`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the official InstructPix2Pix script completed six steps and saved the pipeline on an RTX 4090 using tiny SD and the same small image-editing dataset. The final model tensors were finite, 304 UNet tensors changed between checkpoints 3 and 6, and final reported loss was 0.928, with zero backend fallback. The pinned Jittor version still needs validation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="kandinsky2-2"></a>

## Kandinsky 2.2

Upstream example: [`examples/kandinsky2_2`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="model-search"></a>

## Model search

Upstream example: [`examples/model_search`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="profiling"></a>

## Profiling

Upstream example: [`examples/profiling`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="reinforcement-learning"></a>

## Reinforcement learning

Upstream example: [`examples/reinforcement_learning`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="research-projects"></a>

## Research projects

Upstream example: [`examples/research_projects`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="server-async"></a>

## Async server

Upstream example: [`examples/server-async`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: serverasync.py binds server_config.model to stabilityai/stable-diffusion-3.5-medium at import time with no MODEL_PATH override, and the mirror returns 403 GatedRepoError; without authorization for that gated model the server cannot start here. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="server"></a>

## Server

Upstream example: [`examples/server`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the upstream SD3 service accepted an image-generation request on an RTX 4090 using tiny-SD3 weights. HTTP 200 returned a downloadable and decodable 32×32 PNG with zero backend fallback. The pinned Jittor version still needs a rerun. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="t2i-adapter"></a>

## T2I-Adapter

Upstream example: [`examples/t2i_adapter`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | With Jittor `0ab80932e` and compatibility candidates, the official SDXL T2I-Adapter workflow completed 9 steps and saved weights on an RTX 4090 using tiny SDXL, tiny Adapter, and fill10. Saved tensors were finite, 20 tensors changed from checkpoint 3, and the final reported loss was 1.14, with zero backend fallback. The pinned Jittor version still needs validation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="text-to-image"></a>

## Text-to-image

Upstream example: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/text_to_image/train_text_to_image.py |

Evidence: `text-to-image:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Unverified | The archived CUDA log used native PyTorch. This official example still needs a Jittor CUDA run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official text_to_image example: two steps on an imagefolder with captions, model saved |

Evidence: `example:text-to-image:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="textual-inversion"></a>

## Textual inversion

Upstream example: [`examples/textual_inversion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/textual_inversion/textual_inversion.py |

Evidence: `textual-inversion:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Unverified | The archived log used native PyTorch. With checkpoint and device placement fixes on Jittor 0ab80932e, the unchanged Textual Inversion script completed two FP16 training steps on an RTX 4090 using full SD1.5 weights and four local synthetic images. Losses were 0.199 and 0.445. All 768 entries of the saved <cat> embedding were finite and differed from their initialized values. Backend fallback was zero. The pinned framework remains unverified. Slurm 194629. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official textual_inversion example: two steps, learned embeddings saved |

Evidence: `example:textual-inversion:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="unconditional-image-generation"></a>

## Unconditional image generation

Upstream example: [`examples/unconditional_image_generation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The archived CUDA log used native PyTorch. This official example still needs a Jittor CUDA run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="vqgan"></a>

## VQGAN

Upstream example: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The archived CUDA log used native PyTorch. This official example still needs a Jittor CUDA run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |
