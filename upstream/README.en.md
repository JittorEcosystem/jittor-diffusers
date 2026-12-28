# Upstream source

- Repository: https://github.com/huggingface/diffusers
- Version: v0.43.0
- Commit: `e84bda1c0005da3f48cc4c899635438cb0aa13c1`

This repository does **not vendor upstream package code, examples, or weights**. To make the
unit-test source fixed and auditable, `upstream/snapshot/tests/` is a verbatim copy of the
complete upstream `tests/` tree at the pinned commit, together with the licence. At runtime
the tests import the separately installed pinned `diffusers` package; they do not import
package code copied into the snapshot.

`upstream/lock.json` is the machine-readable declaration of the pinned commit, every test
file's SHA-256, the official example inventory, and runnable suites.
`support/upstream-suites.json` provides an `all` suite plus directory-level suites so a GPU
run can be partitioned. Provenance is checked by `tools/upstream_inventory.py`,
`tools/support_matrix.py --check`, and the host contract.
