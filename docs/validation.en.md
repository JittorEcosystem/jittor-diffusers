# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 7 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream example inventory and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Verified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Unverified |

<a id="inference"></a>

## Inference pipelines (image-to-image, inpainting)

Upstream example: [`examples/inference`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/inference)

Entry: `image_to_image.py`

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | All configurations unverified |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="text-to-image"></a>

## Text-to-image LoRA fine-tuning

Upstream example: [`examples/text_to_image`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/text_to_image)

Entry: `train_text_to_image_lora.py`

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | All configurations unverified |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="dreambooth"></a>

## DreamBooth LoRA fine-tuning

Upstream example: [`examples/dreambooth`](https://github.com/huggingface/diffusers/tree/e84bda1c0005da3f48cc4c899635438cb0aa13c1/examples/dreambooth)

Entry: `train_dreambooth_lora.py`

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | All configurations unverified |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
