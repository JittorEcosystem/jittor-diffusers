# Upstream guide

Upstream: https://github.com/huggingface/diffusers @ `e84bda1c0005da3f48cc4c899635438cb0aa13c1` (v0.43.0).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `upstream/snapshot/tests/` is a verbatim copy of the complete official `tests/` tree at
  the pinned commit, with each file's SHA-256 in `upstream/lock.json`;
- `support/upstream-suites.json` records the `all` suite and directory-level runnable
  selections; run them with `tools/run_upstream_tests.py`;
- Failures are recorded as upstream defects here, never worked around.
