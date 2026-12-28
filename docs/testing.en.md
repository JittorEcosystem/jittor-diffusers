# Testing and validation

```bash
python tools/run_host_tests.py           # pins, task/scope model, upstream example inventory (pytest)
python tools/check_package.py            # artifact check (after python -m build)
python tools/support_matrix.py --check   # pages and snapshot match support/
python tools/run_upstream_tests.py --suite all --device cuda --evidence "$STATE/all-cuda.json"
```

`all` runs the complete `upstream/snapshot/tests/` tree at the pinned commit. On a first
run, split by directory with suites such as `schedulers`, `models`, and `pipelines` so
missing optional dependencies, model weights, network access, or GPU memory are easier to
diagnose. `smoke` remains the fast DDIM check; `schedulers` contains every scheduler test,
including DDPM and DDIM.

Host contracts prove the pin is self-consistent, the task and scope model agree and
every task path is registered in the upstream example inventory; they prove nothing
about a device. Device conclusions are recorded on the [validation page](validation.en.md)
at the depth `development.md` requires.
