"""The task map, the scope model and the upstream snapshot have to agree."""

import hashlib
import json
import pathlib
import unittest

from tools import support_matrix

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class TestSupport(unittest.TestCase):
    def test_cuda_retest_does_not_promote_pinned_claims(self):
        scope, tasks, results, lock, compat, suites = support_matrix.load()
        pinned = {key: value for key, value in results.items() if key != "cuda_retest"}
        for lang in ("zh", "en"):
            def render(data):
                return support_matrix.support_page(scope, tasks, data, lock, compat, suites, lang)

            with_retest = render(results)
            self.assertIn("#cuda-retest", with_retest)
            self.assertEqual([line for line in with_retest.splitlines() if line.startswith("|")],
                             [line for line in render(pinned).splitlines() if line.startswith("|")])
            page = support_matrix.validation_page(scope, tasks, results, lock, compat, suites, lang)
            table = page.split('<a id="cuda-retest"></a>')[1]
            for path, run in results["cuda_retest"]["runs"].items():
                outcome = "passed_run" if run["exit_code"] == 0 else "failed_run"
                self.assertIn("| %s | %s |" % (support_matrix.LABELS[lang][outcome],
                                              run["scope"][lang]), table)

    def test_cuda_retest_rejects_unrelated_upstream(self):
        args = support_matrix.load()
        args[2]["cuda_retest"]["upstream_commit"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "different Diffusers commit"):
            support_matrix.check(*args)

    def test_every_task_is_an_upstream_example(self):
        tasks = load("support/tasks.json")
        lock = load("upstream/lock.json")
        self.assertEqual(set(tasks), set(lock["examples"]))
        for path, title in tasks.items():
            self.assertIn(lock["examples"][path], ("dir", "file"), path)
            self.assertTrue(title["zh"] and title["en"], path)

    def test_every_case_matches_a_task(self):
        scope = load("support/scope.json")
        tasks = load("support/tasks.json")
        keys = {case.get("example") for case in scope["cases"]}
        self.assertEqual(keys, set(tasks))

    def test_every_case_declares_every_backend(self):
        scope = load("support/scope.json")
        allowed = {"unverified", "bounded_pass", "blocked", "not_applicable"}
        for case in scope["cases"]:
            self.assertEqual(set(case["backends"]), {"cpu", "cuda", "rocm", "ascend"}, case["id"])
            for device, claim in case["backends"].items():
                self.assertIn(claim["status"], allowed, (case["id"], device))

    def test_upstream_snapshot_matches_the_lock(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        self.assertTrue(lock["files"], "the snapshot records no files")
        for rel, expected in lock["files"].items():
            path = root / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, rel)
        licence = lock.get("license") or {}
        if licence:
            path = root / licence["path"]
            self.assertTrue(path.is_file(), licence["path"])

    def test_official_suites_name_snapshot_files(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        suites = load("support/upstream-suites.json")["suites"]
        self.assertTrue(suites, "no official suite is selected")
        for name, paths in suites.items():
            self.assertTrue(paths, name)
            for rel in paths:
                target = root / rel.split("::", 1)[0]
                self.assertTrue(target.is_file() or target.is_dir(), (name, rel))

    def test_lock_matches_the_compatibility_pin(self):
        lock = load("upstream/lock.json")
        compat = load("compatibility.json")
        self.assertEqual(lock["commit"], compat["upstream"]["commit"])
        self.assertEqual(lock["version"], compat["upstream"]["version"])


if __name__ == "__main__":
    unittest.main()
