# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is the declared support boundary, not what this checkout has run.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Verified | Unverified | Unverified | Unverified |
| [Scheduler and pipeline math](../examples/schedulers.py) | Unverified | Unverified | Not applicable | Unverified |
| [Attention processors and SDPA](../examples/attention-processors.py) | Unverified | Unverified | Not applicable | Unverified |
| [VAE encode/decode](../examples/vae.py) | Unverified | Unverified | Not applicable | Unverified |
