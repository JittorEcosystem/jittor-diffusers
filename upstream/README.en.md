# Upstream source

- Repository: https://github.com/huggingface/diffusers
- Version: v0.43.0
- Commit: `e84bda1c0005da3f48cc4c899635438cb0aa13c1`

No upstream snapshot is vendored in this repository: the official source, tests and
weights are fetched from upstream at the commit above. `upstream/lock.json` is the
machine-readable copy of that declaration; `support/upstream-suites.json` records the
runnable test selection (currently empty — no run has been registered). The source
check runs in `tools/upstream_inventory.py` and in the host contracts.
