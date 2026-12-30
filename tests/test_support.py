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
    def test_retests_link_to_evidence_without_promoting_pinned_claims(self):
        scope, tasks, results, lock, compat, suites = support_matrix.load()
        pinned = {key: value for key, value in results.items() if key != "example_retests"}
        for lang, page in (("zh", "validation.md"), ("en", "validation.en.md")):
            def render(data):
                return support_matrix.support_page(scope, tasks, data, lock, compat, suites, lang)

            def validation(data):
                return support_matrix.validation_page(scope, tasks, data, lock, compat, suites, lang)

            matrix = render(results)
            evidence = validation(results)
            self.assertIn('<a id="cuda-retest"></a>', evidence)
            self.assertEqual(evidence.split('<a id="example-retests"></a>')[0].strip(),
                             validation(pinned).strip())
            self.assertEqual(matrix, render(dict(results, example_retests=results["example_retests"][::-1])))
            original = [row for row in render(pinned).splitlines() if row.startswith("| [")]
            current = [row for row in matrix.splitlines() if row.startswith("| [")]
            self.assertEqual(len(current), len(tasks) + 1)
            self.assertEqual(current[0], original[0])
            for before, after in zip(original[1:], current[1:]):
                for i, (old, new) in enumerate(zip(before.split("|"), after.split("|"))):
                    if old != new:
                        self.assertIn(i, (2, 3))
                        self.assertIn(page + "#retest-", new)
                        anchor = new.split("#")[1].split(")")[0]
                        self.assertEqual(evidence.count('<a id="%s"></a>' % anchor), 1)
            for batch in results["example_retests"]:
                for run in batch["runs"].values():
                    label = support_matrix.LABELS[lang]["retest_" + run["outcome"]]
                    self.assertIn("| %s | %s |" % (label, run["scope"][lang]), evidence)

    def test_latest_retests_preserve_device_and_revision_scope(self):
        args = support_matrix.load()
        page = support_matrix.support_page(*args, "zh")
        validation = support_matrix.validation_page(*args, "zh")
        rows = {line.split("examples/")[1].split(")")[0]: line for line in page.splitlines()
                if line.startswith("| [") and "examples/" in line}
        self.assertIn("[适配通过](validation.md#retest-cpu-2026-12-28-cogvideo)", rows["cogvideo"])
        for path in ("cogvideo", "cogview4-control", "cosmos3"):
            self.assertIn("[适配通过](validation.md#retest-cuda-2026-12-29-" + path + ")", rows[path])
        self.assertIn("[复测通过](validation.md#retest-cuda-2026-12-28-", rows["cosmos"])
        for device, path in (("cpu", "consistency_distillation"), ("cpu", "research_projects"),
                             ("cuda", "research_projects")):
            anchor = "retest-%s-2026-12-29-%s" % (device, path.replace("_", "-"))
            self.assertIn("[适配通过](validation.md#%s-r2)" % anchor, rows[path])
            self.assertIn('<a id="%s"></a>' % anchor, validation)
        self.assertIn("[复测通过](validation.md#retest-cuda-2026-12-24-", rows["amused"])

    def test_same_day_retests_require_distinct_positive_rounds(self):
        args = support_matrix.load()
        batch = next(b for b in args[2]["example_retests"] if b.get("round") == 2)
        for invalid in (0, -1, True, "2"):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "positive integer"):
                batch["round"] = invalid
                support_matrix.check(*args)
        batch.pop("round")
        with self.assertRaisesRegex(ValueError, "duplicate retest"):
            support_matrix.check(*args)

    def test_retest_rejects_unrelated_upstream(self):
        args = support_matrix.load()
        args[2]["example_retests"][0]["upstream_commit"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "different Diffusers commit"):
            support_matrix.check(*args)

    def test_failed_run_cannot_be_marked_passed(self):
        args = support_matrix.load()
        run = args[2]["example_retests"][0]["runs"]["examples/cogvideo"]
        run["outcome"] = "passed"
        with self.assertRaisesRegex(ValueError, "exit code"):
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
