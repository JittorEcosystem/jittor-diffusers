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
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="amused"></a>

## Amused training

Upstream example: [`examples/amused`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/amused)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cogvideo"></a>

## CogVideo

Upstream example: [`examples/cogvideo`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogvideo)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cogview4-control"></a>

## CogView4 control

Upstream example: [`examples/cogview4-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cogview4-control)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="community"></a>

## Community examples

Upstream example: [`examples/community`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/community)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="consistency-distillation"></a>

## Consistency distillation

Upstream example: [`examples/consistency_distillation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/consistency_distillation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="controlnet"></a>

## ControlNet

Upstream example: [`examples/controlnet`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/controlnet)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cosmos"></a>

## Cosmos

Upstream example: [`examples/cosmos`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cosmos3"></a>

## Cosmos3

Upstream example: [`examples/cosmos3`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/cosmos3)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="custom-diffusion"></a>

## Custom diffusion

Upstream example: [`examples/custom_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/custom_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="discrete-diffusion"></a>

## Discrete diffusion

Upstream example: [`examples/discrete_diffusion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/discrete_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="dreambooth"></a>

## DreamBooth

Upstream example: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/dreambooth/train_dreambooth.py |

Evidence: `dreambooth:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="flux-control"></a>

## Flux control

Upstream example: [`examples/flux-control`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/flux-control)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="inference"></a>

## Inference

Upstream example: [`examples/inference`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="instruct-pix2pix"></a>

## InstructPix2Pix

Upstream example: [`examples/instruct_pix2pix`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/instruct_pix2pix)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="kandinsky2-2"></a>

## Kandinsky 2.2

Upstream example: [`examples/kandinsky2_2`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/kandinsky2_2)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="model-search"></a>

## Model search

Upstream example: [`examples/model_search`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/model_search)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="profiling"></a>

## Profiling

Upstream example: [`examples/profiling`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/profiling)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="reinforcement-learning"></a>

## Reinforcement learning

Upstream example: [`examples/reinforcement_learning`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/reinforcement_learning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="research-projects"></a>

## Research projects

Upstream example: [`examples/research_projects`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/research_projects)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="server-async"></a>

## Async server

Upstream example: [`examples/server-async`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server-async)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="server"></a>

## Server

Upstream example: [`examples/server`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/server)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="t2i-adapter"></a>

## T2I-Adapter

Upstream example: [`examples/t2i_adapter`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/t2i_adapter)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="text-to-image"></a>

## Text-to-image

Upstream example: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/text_to_image/train_text_to_image.py |

Evidence: `text-to-image:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="textual-inversion"></a>

## Textual inversion

Upstream example: [`examples/textual_inversion`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/textual_inversion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Verified | official suite examples/textual_inversion/textual_inversion.py |

Evidence: `textual-inversion:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="unconditional-image-generation"></a>

## Unconditional image generation

Upstream example: [`examples/unconditional_image_generation`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/unconditional_image_generation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="vqgan"></a>

## VQGAN

Upstream example: [`examples/vqgan`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/vqgan)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the official diffusers training example cannot import transformers in this environment. diffusers 0.43 needs huggingface_hub>=1.0 (`from huggingface_hub import resolve_revision`), transformers 4.56.2 requires hub<1.0, and transformers 5.x disables PyTorch because the shim reports torch 2.0.2 (<2.6). That is an upstream dependency-range conflict; it needs Jittor/jittor#18190 merged and a transformers version that loads PyTorch before the example can run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
