# Validation

[中文](validation.md) · [English](validation.en.md)

Each task table covers the repository pin. CPU and CUDA retests on other Jittor revisions are listed separately by date.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 14 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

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
| NVIDIA / CUDA | Verified | official suite train_dreambooth_lora_sd15_advanced.py |

Evidence: `advanced-diffusion-training:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="amused"></a>

## Amused training

Upstream example: [`examples/amused`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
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
| NVIDIA / CUDA | Verified | official suite community modules,composable_stable_diffusion.py |

Evidence: `community:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="consistency-distillation"></a>

## Consistency distillation

Upstream example: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_lcm_distill_lora_sdxl.py |

Evidence: `consistency-distillation:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="controlnet"></a>

## ControlNet

Upstream example: [`examples/controlnet`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_controlnet.py |

Evidence: `controlnet:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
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
| NVIDIA / CUDA | Verified | official suite examples/custom_diffusion/train_custom_diffusion.py |

Evidence: `custom-diffusion:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="discrete-diffusion"></a>

## Discrete diffusion

Upstream example: [`examples/discrete_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_llada2.py |

Evidence: `discrete-diffusion:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="dreambooth"></a>

## DreamBooth

Upstream example: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/dreambooth/train_dreambooth.py |

Evidence: `dreambooth:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Verified | official suite examples/dreambooth/train_dreambooth.py |

Evidence: `dreambooth:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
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
| NVIDIA / CUDA | Verified | official suite image_to_image.py,inpainting.py |

Evidence: `inference:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official examples/inference scripts (deprecated import-only stubs for StableDiffusionImg2ImgPipeline and StableDiffusionInpaintPipeline) both execute with exit 0 |

Evidence: `example:inference:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="instruct-pix2pix"></a>

## InstructPix2Pix

Upstream example: [`examples/instruct_pix2pix`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_instruct_pix2pix.py |

Evidence: `instruct-pix2pix:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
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
| NVIDIA / CUDA | Verified | official suite server.py |

Evidence: `server:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="t2i-adapter"></a>

## T2I-Adapter

Upstream example: [`examples/t2i_adapter`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_t2i_adapter_sdxl.py |

Evidence: `t2i-adapter:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="text-to-image"></a>

## Text-to-image

Upstream example: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/text_to_image/train_text_to_image.py |

Evidence: `text-to-image:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Verified | official suite examples/text_to_image/train_text_to_image.py |

Evidence: `text-to-image:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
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
| NVIDIA / CUDA | Verified | official suite examples/textual_inversion/textual_inversion.py |

Evidence: `textual-inversion:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official textual_inversion example: two steps, learned embeddings saved |

Evidence: `example:textual-inversion:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="unconditional-image-generation"></a>

## Unconditional image generation

Upstream example: [`examples/unconditional_image_generation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_unconditional.py |

Evidence: `unconditional-image-generation:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="vqgan"></a>

## VQGAN

Upstream example: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train_vqgan.py |

Evidence: `vqgan:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the diffusers stack and official smoke suite (38/38) run; this example needs a large pretrained pipeline and dataset (FLUX/SDXL/SD3/CogVideo/Cosmos, 5-50 GB per checkpoint), and only tiny-sd is available here. The tiny-sd-compatible dreambooth, text_to_image and textual_inversion examples are verified separately. |

<a id="example-retests"></a>

## CPU and CUDA retests

Each run covers the listed configuration on one CPU host or one GPU. Partial results include mixed outcomes or coverage of only a subset of research projects.

### CPU · 2026-12-29 · Round 2

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-29-consistency-distillation-r2"></a>[Consistency distillation](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | 1 × AMD EPYC 9554 | Passed with changes | The tiny SDXL LCM LoRA example used PIL with the original sampled coordinates. Random crops on the original and rectangular inputs and a center-crop control each completed two training steps, updated parameters and saved weights. All 12 crop checks matched the expected pixel slices. |
| <a id="retest-cpu-2026-12-29-research-projects-r2"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | Passed with changes | All 44 listed entry points ran on one device with tiny models, covering 43 two-step training runs and one VAE round trip. We retained 11 earlier results and measured two nonzero parameter updates for each of the other 33. The 33 include a BF16 textual inversion rerun. FLUX used FP32 and Sana approximated the directional derivative with central differences. Native distributed execution, quantization, third-party backends and full training remain unverified. |

### NVIDIA / CUDA · 2026-12-29 · Round 2

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-research-projects-r2"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | All 44 listed entry points ran on one device with tiny models, covering 43 two-step training runs and one VAE round trip. We retained 11 earlier results and measured two nonzero parameter updates for each of the other 33. Synchronous retries passed after fixes to AutoencoderKL, FLUX and Sana. The asynchronous GLIGEN failure remains unresolved. FLUX used FP32 and Sana approximated the directional derivative with central differences. Native distributed execution, quantization, third-party backends and full training remain unverified. |

### CPU · 2026-12-29

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-29-advanced-diffusion-training"></a>[Advanced diffusion training](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/advanced_diffusion_training) | 1 × AMD EPYC 9554 | Retest passed | Two steps of the advanced SD 1.5 DreamBooth LoRA script updated parameters on a tiny model. |
| <a id="retest-cpu-2026-12-29-community"></a>[Community examples](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community) | 1 × AMD EPYC 9554 | Retest passed | The StableDiffusionMegaPipeline community example generated a 64×64 image in two steps with tiny components. Only this pipeline was tested. |
| <a id="retest-cpu-2026-12-29-consistency-distillation"></a>[Consistency distillation](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation) | 1 × AMD EPYC 9554 | Partial pass | Tiny SDXL LCM LoRA training updated parameters in two steps with center cropping. Random cropping still failed when indexing a PIL image. |
| <a id="retest-cpu-2026-12-29-controlnet"></a>[ControlNet](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet) | 1 × AMD EPYC 9554 | Retest passed | Two steps on paired images updated the tiny ControlNet and saved its weights. |
| <a id="retest-cpu-2026-12-29-custom-diffusion"></a>[Custom diffusion](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion) | 1 × AMD EPYC 9554 | Retest passed | Two steps on a tiny model saved the custom attention weights and the new token embedding. |
| <a id="retest-cpu-2026-12-29-discrete-diffusion"></a>[Discrete diffusion](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion) | 1 × AMD EPYC 9554 | Retest passed | The LLaDA2 script updated a randomly initialized tiny Qwen2 model in two steps on synthetic data. |
| <a id="retest-cpu-2026-12-29-inference"></a>[Inference](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference) | 1 × AMD EPYC 9554 | Retest passed | The image-to-image and inpainting pipelines loaded from the example entry points each produced a 64×64 image with a tiny model. |
| <a id="retest-cpu-2026-12-29-instruct-pix2pix"></a>[InstructPix2Pix](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix) | 1 × AMD EPYC 9554 | Retest passed | Two steps with paired images and editing instructions updated and saved the tiny model. |
| <a id="retest-cpu-2026-12-29-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × AMD EPYC 9554 | Passed with changes | With PEFT in both upstream LoRA scripts, the tiny prior and decoder trained for two steps each. All 56 adapter tensors matched after reloading in a separate process. Two-stage inference produced a 32×32 image. |
| <a id="retest-cpu-2026-12-29-research-projects"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | Partial pass | Tiny models completed 11 two-step training runs, a VAE round trip and 27 component checks. All 44 help commands passed. Three ONNX Runtime examples and BF16 textual inversion ran via Jittor. Native ONNX Runtime, IPEX and other specialized backends remain unverified. |
| <a id="retest-cpu-2026-12-29-server"></a>[Server](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server) | 1 × AMD EPYC 9554 | Passed with changes | With a CPU branch added to the server, the FastAPI test client generated and downloaded a 32×32 image using a tiny SD3 model. |
| <a id="retest-cpu-2026-12-29-t2i-adapter"></a>[T2I-Adapter](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter) | 1 × AMD EPYC 9554 | Passed with changes | Setting the adapter downsampling factor to 4 matched the tiny SDXL model. Two training steps updated the adapter. |
| <a id="retest-cpu-2026-12-29-unconditional-image-generation"></a>[Unconditional image generation](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation) | 1 × AMD EPYC 9554 | Retest passed | A tiny UNet completed two training steps and sampling, and saved its weights. |
| <a id="retest-cpu-2026-12-29-vqgan"></a>[VQGAN](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan) | 1 × AMD EPYC 9554 | Passed with changes | The tiny generator and discriminator each updated once. All 14 discriminator tensors matched after reloading. The offline run used a frozen, randomly initialized ResNet18 for features. The default pretrained VGG19 was untested. |

### NVIDIA / CUDA · 2026-12-29

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-research-projects"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | Partial pass | With CUDA selected explicitly, tiny models completed 10 two-step training runs and a VAE round trip. All 44 help commands passed. The 27 component checks passed across separate runs. GLIGEN passed in a synchronous process, with the asynchronous illegal memory access unresolved. PixArt used an equivalent GELU approximation. Full training across all backends remains unverified. |

### NVIDIA / CUDA · 2026-12-29

[Jittor `21bca8338213`](https://github.com/Jittor/jittor/commit/21bca83382130f88460de21ec8d7ca247475d5b7) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-29-cogvideo"></a>[CogVideo](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | Frames moved to the training device before resizing. Both 2B and tiny text-to-video runs and the tiny image-to-video run trained LoRA for two steps and generated eight frames each after reloading. Initial 2B base inference failed. A synchronous retry on another node produced eight 192×128 frames. |
| <a id="retest-cuda-2026-12-29-cogview4-control"></a>[CogView4 control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | Short prompts reproduced the mask length mismatch in the original script. After padding masks to the encoded length, the tiny model trained for two steps each on short and length-aligned prompts. Both runs updated all 44 tensors. The 6B model was untested. |
| <a id="retest-cuda-2026-12-29-cosmos3"></a>[Cosmos3](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | Low-memory loading was disabled only for the audio tokenizer. The offline tiny model produced five 32×32 frames each in CLI, text-to-video and image-to-video runs. The latter two adjusted the VAE scale for the tiny model. Nano was untested. |

### CPU · 2026-12-28

[Jittor `55c0bf504f96`](https://github.com/Jittor/jittor/commit/55c0bf504f96e8297d5fb2804a2b425aef285e74) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cpu-2026-12-28-amused"></a>[Amused training](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 1 × AMD EPYC 9554 | Passed with changes | With Jittor patches for PIL cropping and parameter transfers, two steps of the upstream script updated all 64 weight tensors on a tiny 16×16 model. |
| <a id="retest-cpu-2026-12-28-cogvideo"></a>[CogVideo](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × AMD EPYC 7763 | Passed with changes | With a patched Jittor build, upstream scripts ran two LoRA steps each for 2B and tiny text-to-video and tiny image-to-video. Each reload produced eight 32×32 frames. |
| <a id="retest-cpu-2026-12-28-cogview4-control"></a>[CogView4 control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × AMD EPYC 9554 | Passed with changes | With Jittor patches and an adapted training script for CPU placement and short prompt masks, two tiny steps updated all 44 tensors. Reload and repeat inference passed. |
| <a id="retest-cpu-2026-12-28-cosmos"></a>[Cosmos](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × AMD EPYC 9554 | Passed with changes | With attention and vector norm patches in Jittor, two tiny LoRA steps and evaluation in a separate process produced nine 32×32 frames. |
| <a id="retest-cpu-2026-12-28-cosmos3"></a>[Cosmos3](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × AMD EPYC 7763 | Passed with changes | The CPU runner called the pipeline directly. Only CLI import was checked. Nano generated nine 384×256 frames from text. Tiny text and image inputs each produced five frames with adjusted VAE scale factors. |
| <a id="retest-cpu-2026-12-28-flux-control"></a>[Flux control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 1 × x86-64 CPU | Retest passed | Two steps each with the upstream full and LoRA scripts updated all 66 full tensors and produced 16 nonzero LoRA updates. Both tiny models generated 32×32 images after reload. |
| <a id="retest-cpu-2026-12-28-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × AMD EPYC 9554 | Partial pass | Upstream tiny prior and decoder training ran two steps each. Two-stage inference produced a 32×32 image. Both upstream LoRA scripts still hit incompatible arguments. Separate PEFT runs passed. |
| <a id="retest-cpu-2026-12-28-model-search"></a>[Model search](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 1 × AMD EPYC 9554 | Passed with changes | Adapted offline search selected a local tiny model for text-to-image, image-to-image and inpainting. Each produced a 64×64 image. Online search remains untested. |
| <a id="retest-cpu-2026-12-28-profiling"></a>[Profiling](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 1 × AMD EPYC 9554 | Passed with changes | Adapted tiny FLUX runs covered latent tracing, decoding, five timed runs and regional replay. The maximum absolute difference from eager execution was 4.77e-7. |
| <a id="retest-cpu-2026-12-28-reinforcement-learning"></a>[Reinforcement learning](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 1 × AMD EPYC 9554 | Passed with changes | Adapted inference used pretrained Push-T and Hopper weights. Hopper ran three steps with and without guidance. Training and long rollouts remain untested. |
| <a id="retest-cpu-2026-12-28-research-projects"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × AMD EPYC 9554 | Partial pass | Adapted tiny runs covered a VAE round trip and two steps each of Huber text-to-image, DreamBooth, LoRA, multi-token textual inversion and DPO. Of 44 entry points, 18 failed the help command check. |
| <a id="retest-cpu-2026-12-28-server-async"></a>[Async server](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 1 × AMD EPYC 9554 | Passed with changes | The adapted server handled two concurrent requests per tiny SD3 and SD3.5 model, returned distinct 32×32 PNGs and passed error response and cleanup checks. |

### NVIDIA / CUDA · 2026-12-28

[Jittor `21bca8338213`](https://github.com/Jittor/jittor/commit/21bca83382130f88460de21ec8d7ca247475d5b7) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-28-cogvideo"></a>[CogVideo](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | Partial pass | Tiny image-to-video training followed by inference and 2B base inference each produced eight frames. Tiny and 2B text-to-video training still mixed CPU and CUDA tensors during bilinear resizing. |
| <a id="retest-cuda-2026-12-28-cogview4-control"></a>[CogView4 control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | Partial pass | The upstream script updated all 44 tensors in two steps with aligned inputs. A short prompt failed with a mask length of 4 instead of 16. A patched script passed. |
| <a id="retest-cuda-2026-12-28-cosmos"></a>[Cosmos](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × NVIDIA GeForce RTX 4090 | Retest passed | Upstream tiny LoRA training and evaluation after reload produced nine 32×32 frames. All 20 B or up-projection matrices were nonzero. |
| <a id="retest-cuda-2026-12-28-cosmos3"></a>[Cosmos3](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | Retest blocked | The offline tiny pipeline still encountered a meta tensor without data during CUDA transfer. No video was generated. |

<a id="cuda-retest"></a>

### NVIDIA / CUDA · 2026-12-24

[Jittor `afc36265a2e3`](https://github.com/Jittor/jittor/commit/afc36265a2e3ab8ef2d9dc5195317d540d2e5df5) · Diffusers `e84bda1c0005`

| Task | Device | Result | Configuration and observations |
| --- | --- | --- | --- |
| <a id="retest-cuda-2026-12-24-amused"></a>[Amused training](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused) | 1 × NVIDIA GeForce RTX 4090 | Retest passed | Two steps with the upstream script and a tiny 16×16 fixture updated all 64 weight tensors. |
| <a id="retest-cuda-2026-12-24-cogvideo"></a>[CogVideo](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo) | 1 × NVIDIA GeForce RTX 4090 | Retest blocked | Text-to-video training mixed CPU and CUDA tensors during resizing on both tiny and 2B checkpoints. Tiny image-to-video training hit an in-place modification during backward. |
| <a id="retest-cuda-2026-12-24-cogview4-control"></a>[CogView4 control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control) | 1 × NVIDIA GeForce RTX 4090 | Retest blocked | Tiny training stopped while loading the GLM encoder. The rotary embedding power operation raised AttributeError during a meta device check. |
| <a id="retest-cuda-2026-12-24-cosmos"></a>[Cosmos](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos) | 1 × NVIDIA GeForce RTX 4090 | Retest blocked | The upstream training script hit AttributeError in the meta device check for Qwen2.5-VL rotary embeddings. A separate vector_norm check rejected the dtype argument. |
| <a id="retest-cuda-2026-12-24-cosmos3"></a>[Cosmos3](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3) | 1 × NVIDIA GeForce RTX 4090 | Retest blocked | The CLI with a local tiny model registered stopped on a meta tensor without data during CUDA transfer. No video was generated. |
| <a id="retest-cuda-2026-12-24-flux-control"></a>[Flux control](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control) | 1 × NVIDIA GeForce RTX 4090 | Retest passed | Both upstream training scripts ran two steps on a tiny model. Full and LoRA weights each produced a 32×32 image on the GPU after reload. |
| <a id="retest-cuda-2026-12-24-kandinsky2-2"></a>[Kandinsky 2.2](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2) | 1 × NVIDIA GeForce RTX 4090 | Retest passed | The upstream prior and decoder scripts each ran two steps on tiny models, updating 32 and 184 tensors respectively. Two-stage inference produced a 32×32 image. |
| <a id="retest-cuda-2026-12-24-model-search"></a>[Model search](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | An adapted keyword search selected a local tiny Stable Diffusion snapshot for text-to-image, image-to-image and inpainting. Online search remains untested. |
| <a id="retest-cuda-2026-12-24-profiling"></a>[Profiling](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | An adapted 32×32 FLUX fixture covered latents, decoding, five timed runs and regional compilation. The maximum absolute difference from eager execution was 4.77e-7. |
| <a id="retest-cuda-2026-12-24-reinforcement-learning"></a>[Reinforcement learning](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | With the offline checkpoint index restored, adapted Push-T and Hopper inference used pretrained weights. Hopper ran three steps at each of two guidance settings with zero backend fallbacks. |
| <a id="retest-cuda-2026-12-24-research-projects"></a>[Research projects](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects) | 1 × NVIDIA GeForce RTX 4090 | Partial pass | Adapted tiny runs covered a VAE round trip and two steps each of Huber text-to-image, DreamBooth, LoRA, multi-token textual inversion and DPO. Other projects remain untested. |
| <a id="retest-cuda-2026-12-24-server-async"></a>[Async server](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async) | 1 × NVIDIA GeForce RTX 4090 | Passed with changes | An adapted server with a generated fixture and DavyMorgan/tiny-sd35-pipe passed concurrent PNG generation, error response and cleanup checks. The default SD3.5 Medium remains untested. |
