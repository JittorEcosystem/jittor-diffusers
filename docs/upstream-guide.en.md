# Upstream guide

Upstream: https://github.com/huggingface/diffusers @ `e84bda1c0005da3f48cc4c899635438cb0aa13c1` (v0.43.0).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
