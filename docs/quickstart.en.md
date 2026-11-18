# Quickstart

1. Install Jittor `2.0.2` (`ed06923262e8e04f83401c501e06401f96c67b29`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Check out upstream `https://github.com/huggingface/diffusers` at the pinned commit `e84bda1c0005da3f48cc4c899635438cb0aa13c1`;
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: diffusers is the substrate for image and video diffusion: schedulers, attention processors, VAEs and pipelines, which exercise nn modules, SDPA and mixed precision under the compat layer.

This checkout has not been validated on a device; commands follow the upstream
documentation.
