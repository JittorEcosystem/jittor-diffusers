# Quickstart

1. Install Jittor `2.0.2` (`0a23c2410cf3571e15200466b4caf4019f90d8cf`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Install upstream `diffusers` at `https://github.com/huggingface/diffusers` @ `e84bda1c0005da3f48cc4c899635438cb0aa13c1`;
3. Keep using the official API; start from the minimal examples under `examples/`;
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: diffusers is the substrate for image and video diffusion: schedulers, attention processors, VAEs and pipelines, which exercise nn modules, SDPA and mixed precision under the compat layer.

This checkout has not been validated on a device; commands follow the upstream
documentation.
