"""Positive and negative fixtures; temporary copies never modify the checkout."""

from pathlib import Path
import shutil
import tempfile
import unittest
import re
from unittest.mock import patch

from validate_content import (AREAS, BUDGET_FILE, LANDING_BUDGET, MODULES, STEP_BUDGET, Validator, headings,
                              links, prose, slug, tree_paths, windows_name_error, word_count)


ROOT = Path(__file__).resolve().parents[1]


class MarkdownTests(unittest.TestCase):
    def test_anchors_preserve_unicode_and_spaces(self):
        self.assertEqual(slug("\u2705 What you built"), "-what-you-built")
        self.assertEqual(slug("Step 1 \u2014 Plan"), "step-1--plan")
        self.assertEqual(slug("A_b & C!"), "a_b--c")
        self.assertEqual(slug("Caf\u00e9"), "caf\u00e9")

    def test_duplicate_headings_and_formatting(self):
        document = "# **Hello**\n## Hello\n## Hello-1\n## Hello\n## A `value` ###\n"
        self.assertEqual([h[2] for h in headings(document)],
                         ["hello", "hello-1", "hello-1-1", "hello-2", "a-value"])

    def test_fences_and_comments_do_not_create_links_or_headings(self):
        document = '```text\n[bad](missing.md)\n## Hidden\n```\n<!-- [bad](absent.md) -->\n'
        self.assertEqual(links(document), [])
        self.assertEqual(headings(document), [])
        self.assertEqual(links('`[bad](missing.md)` and [ok](README.md)'), ["README.md"])

    def test_reference_links_images_and_titles(self):
        document = (
            '[Guide][doc]\n![Image][pic]\n[doc][]\n[doc]\n'
            '[doc]: <Lab%20%28one%29/README.md> "Guide title"\n'
            "[pic]: screenshots/example.png 'Image title'\n"
            '[Inline](README.md "A title")\n'
        )
        errors = []
        self.assertEqual(links(document, errors),
                         ["Lab%20%28one%29/README.md", "screenshots/example.png", "README.md"])
        self.assertEqual(errors, [])

    def test_undefined_reference_and_unclosed_link_fail(self):
        errors = []
        links("[Guide][unknown]\n[Bad](missing.md\n", errors)
        self.assertTrue(any("undefined reference" in e for e in errors))
        self.assertTrue(any("unclosed inline" in e for e in errors))

    def test_raw_parentheses_are_not_silently_truncated(self):
        self.assertEqual(links("[lab](Lab(one)/README.md)"), ["Lab(one)/README.md"])

    def test_fence_errors_and_longer_fences(self):
        errors = []
        prose("```\ntext\n```\n~~~text\nunfinished\n", errors)
        self.assertTrue(any("language" in e for e in errors))
        self.assertIn("unclosed code fence", errors)
        errors = []
        prose("````text\n```powershell\nexample\n```\n````\n", errors)
        self.assertEqual(errors, [])

    def test_windows_names(self):
        for name in ("CON", "aux.txt", "LPT9.md", "COM1", "name.", "name ", "bad:name", "a\\b"):
            with self.subTest(name=name):
                self.assertTrue(windows_name_error(name))
        for name in ("Purview DLP", "Lab (one)", "CONCEPTS.md", "Step1-Plan.md"):
            self.assertFalse(windows_name_error(name))

    def test_tree_keeps_lab_under_correct_module(self):
        self.assertEqual(
            tree_paths("|-- Module/\n|   |-- Lab/\n|   |   `-- README.md\n|   `-- README.md\n`-- START.md"),
            {"Module", "Module/Lab", "Module/Lab/README.md", "Module/README.md", "START.md"},
        )

    def test_ci_policy_is_read_only_and_revision_pinned(self):
        workflow = (ROOT / ".github" / "workflows" / "content-checks.yml").read_text(encoding="utf-8")
        self.assertIn("permissions:\n  contents: read\n", workflow)
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("name: Content checks", workflow)
        self.assertIn("run: python3 tools/validate_content.py", workflow)
        self.assertRegex(workflow, r"uses: actions/checkout@[0-9a-f]{40}\s")
        for forbidden in ("pull_request_target", "secrets.", "id-token:", "write-all", "contents: write"):
            self.assertNotIn(forbidden, workflow)

    def test_codeowners_requests_the_contributor_team_for_all_files(self):
        text = (ROOT / ".github" / "CODEOWNERS").read_text(encoding="utf-8")
        rules = [line.strip() for line in text.splitlines()
                 if line.strip() and not line.lstrip().startswith("#")]
        self.assertEqual(rules, ["* @microsoft/data-security-team-tech-time-contributors"])


class LinkTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        (root / "README.md").write_text("# Start\n", encoding="utf-8")
        (root / "Lab (one)").mkdir()
        (root / "Lab (one)" / "README.md").write_text(
            "# Heading\n## \u2705 What you built\n## Step 1 \u2014 Plan\n", encoding="utf-8")
        (root / "image.png").write_bytes(b"synthetic fixture, not an actual image")
        self.validator = Validator(root)
        self.validator.inventory()

    def test_encoded_paths_images_and_github_anchors(self):
        for target in ("Lab%20%28one%29/README.md#-what-you-built",
                       "Lab%20%28one%29/README.md#step-1--plan", "image.png",
                       "#start", "https://learn.microsoft.com/en-us/purview/"):
            self.validator.link("README.md", target)
        self.assertEqual(self.validator.errors, [])

    def test_missing_paths_anchors_case_and_encoding_fail(self):
        for target, expected in (
            ("missing.md", "missing target"),
            ("README.md#absent", "missing anchor"),
            ("readme.md", "wrong case"),
            ("Lab (one)/README.md", "encode spaces"),
            ("image%ZZ.png", "encode spaces"),
            ("image%00.png", "invalid local path"),
        ):
            with self.subTest(target=target):
                self.validator.errors.clear()
                self.validator.link("README.md", target)
                self.assertTrue(any(expected in e for e in self.validator.errors), self.validator.errors)

    def test_sources_escape_and_unsafe_schemes_fail(self):
        for target in ("Sources/private.md", "sOuRcEs/private.md", "%53ources/private.md",
                       "../outside.md", "//example.com/file", "file:///tmp/file",
                       "javascript:alert(1)", "Lab%5Cone/README.md"):
            with self.subTest(target=target):
                self.validator.errors.clear()
                self.validator.link("README.md", target)
                self.assertTrue(self.validator.errors)


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        self.build_fixture()

    def build_fixture(self):
        """Keep navigation fixtures independent of future curriculum additions."""
        for area in AREAS:
            folder = self.root / area
            folder.mkdir()
            (folder / "README.md").write_text(
                f"# {area}\n\n**Status: Planned. No real labs are available.**\n\n"
                "## Labs\n\n| Lab | Level | Lifecycle | Active time |\n"
                "| --- | --- | --- | --- |\n"
                "| None yet | Not assigned | Planned module | Not estimated |\n\n"
                "## Suggested order\n\nNo lab sequence or product prerequisite is defined.\n",
                encoding="utf-8",
            )
        (self.root / "CONTRIBUTING.md").write_text(
            "# Contributing\n\n## Safety and evidence\n\nSynthetic fixture only.\n", encoding="utf-8")
        (self.root / "GOVERNANCE.md").write_text(
            "# Governance\n\n## Lifecycle and freshness\n\nSynthetic fixture only.\n", encoding="utf-8")
        start = (
            "# Start\n\n**There are no real labs yet.**\n\n"
            "| Phase | Intended focus | Planned indexes | Availability |\n"
            "| --- | --- | --- | --- |\n"
        )
        for area in AREAS:
            start += f"| Plan | Synthetic | [{area}]({area.replace(' ', '%20')}/README.md) | No labs |\n"
        start += (
            '\n## Planning map\n\n```mermaid\nflowchart TD\n    entry["Entry"]\n'
            '    classDef standalone fill:#eef,stroke:#446\n```\n\n'
            "## For contributors\n\nSynthetic fixture only.\n"
        )
        (self.root / "START-HERE.md").write_text(start, encoding="utf-8")
        shutil.copytree(ROOT / "templates" / "Lab Authoring", self.root / "templates" / "Lab Authoring")
        root = (
            "# Fixture\n\nThis repository\n"
            f"is a curriculum scaffold: **all {len(MODULES)} modules are planned; no real labs,\n"
            "deployable exercises, or product-validation results are available yet.**\n\n"
            "<!-- catalogue:start -->\n| Module | Status | Real labs |\n| --- | --- | --- |\n"
        )
        for area in MODULES:
            root += f"| [{area}]({area.replace(' ', '%20')}/README.md) | Planned | None |\n"
        root += (
            "<!-- catalogue:end -->\n\n<!-- labs:start -->\n"
            "No real labs yet. Add each real lab's landing-page link here when it exists.\n"
            "<!-- labs:end -->\n\n"
        )
        (self.root / "README.md").write_text(root, encoding="utf-8")

        def render_tree(folder, prefix=""):
            result = []
            entries = sorted(folder.iterdir())
            for index, entry in enumerate(entries):
                last = index == len(entries) - 1
                result.append(prefix + ("`-- " if last else "|-- ") + entry.name + ("/" if entry.is_dir() else ""))
                if entry.is_dir():
                    result.extend(render_tree(entry, prefix + ("    " if last else "|   ")))
            return result

        root += "<!-- tree:start -->\n```text\n" + "\n".join(render_tree(self.root)) + "\n```\n<!-- tree:end -->\n"
        (self.root / "README.md").write_text(root, encoding="utf-8")

    def replace(self, path, before, after):
        target = self.root / path
        text = target.read_text(encoding="utf-8")
        self.assertIn(before, text)
        target.write_text(text.replace(before, after, 1), encoding="utf-8")

    def assert_failure(self, expected):
        errors = Validator(self.root).run()
        self.assertTrue(any(expected in e for e in errors), errors)

    def add_sample_lab(self):
        target = self.root / "Purview DLP" / "Example Lab"
        shutil.copytree(self.root / "templates" / "Lab Authoring", target)
        for file in target.glob("*.md"):
            file.write_text(file.read_text(encoding="utf-8").replace("Lab Authoring", "Example Lab"), encoding="utf-8")
        self.replace("Purview DLP/README.md", "**Status: Planned. No real labs are available.**",
                     "**Status: Draft fixture available.**")
        self.replace("Purview DLP/README.md",
                     "| None yet | Not assigned | Planned module | Not estimated |",
                     "| [Example Lab](Example%20Lab/README.md) | Beginner | draft | 20 minutes |")
        self.replace("Purview DLP/README.md", "No lab sequence or product prerequisite is defined.",
                     "Begin with [Example Lab](Example%20Lab/README.md); no required lab prerequisites.")
        self.replace("README.md",
                     f"is a curriculum scaffold: **all {len(MODULES)} modules are planned; no real labs,\n"
                     "deployable exercises, or product-validation results are available yet.**",
                     "contains a synthetic draft navigation fixture; no product results are claimed.")
        self.replace("README.md", "| [Purview DLP](Purview%20DLP/README.md) | Planned | None |",
                     "| [Purview DLP](Purview%20DLP/README.md) | Draft | 1 draft |")
        self.replace("README.md", "|-- Purview DLP/\n|   `-- README.md",
                     "|-- Purview DLP/\n|   |-- Example Lab/\n"
                     "|   |   |-- README.md\n|   |   |-- Step1-Plan.md\n"
                     "|   |   |-- Step2-Verify.md\n|   |   `-- Step3-Cleanup.md\n|   `-- README.md")
        self.replace("README.md", "No real labs yet. Add each real lab's landing-page link here when it exists.",
                     "[Example Lab](Purview%20DLP/Example%20Lab/README.md)")
        self.replace("START-HERE.md", "**There are no real labs yet.**",
                     "**One draft fixture is available for testing.**")
        self.replace("START-HERE.md", "## Planning map",
                     "| Try | Synthetic fixture | [Example Lab](Purview%20DLP/Example%20Lab/README.md) | Draft |\n\n## Planning map")
        self.replace("START-HERE.md", "    classDef standalone",
                     '    example["Example Lab"]\n'
                     '    click example "Purview%20DLP/Example%20Lab/README.md"\n'
                     '    entry -.-> example\n    class example standalone\n    classDef standalone')

    def test_current_scaffold_passes(self):
        self.assertEqual(Validator(ROOT).run(), [])

    def test_current_scaffold_enforces_word_budgets(self):
        validator = Validator(ROOT)
        validator.inventory()
        validator.load_allowances()
        self.assertIsNotNone(validator.allowances, f"{BUDGET_FILE} must exist so budgets stay enforced")

    def budget_validator(self, allowances):
        self.add_sample_lab()
        validator = Validator(self.root)
        validator.inventory()
        validator.allowances = allowances
        return validator

    def test_word_budgets_are_skipped_without_a_baseline(self):
        validator = self.budget_validator(None)
        validator.budgets()
        self.assertEqual(validator.errors, [])

    def test_page_over_budget_without_allowance_fails(self):
        landing = "Purview DLP/Example Lab/README.md"
        validator = self.budget_validator({})
        self.assertGreater(word_count(validator.docs[landing]), LANDING_BUDGET)
        validator.budgets()
        self.assertEqual(len(validator.errors), 1, validator.errors)
        self.assertIn(f"{landing}: ", validator.errors[0])
        self.assertIn(f"(budget {LANDING_BUDGET}); cut before adding", validator.errors[0])

    def test_allowance_permits_current_size_but_not_growth(self):
        landing = "Purview DLP/Example Lab/README.md"
        validator = self.budget_validator({})
        words = word_count(validator.docs[landing])
        validator.allowances = {landing: words}
        validator.budgets()
        self.assertEqual(validator.errors, [])
        validator.docs[landing] += "\nOne more sentence.\n"
        validator.budgets()
        self.assertTrue(any(f"exceeds the {words}-word limit" in e for e in validator.errors), validator.errors)

    def test_step_budget_and_stray_allowance_fail(self):
        step = "Purview DLP/Example Lab/Step1-Plan.md"
        validator = self.budget_validator({"Purview DLP/README.md": 900})
        validator.docs[step] += "word " * STEP_BUDGET
        validator.budgets()
        self.assertTrue(any(e.startswith(f"{step}: ") and f"(budget {STEP_BUDGET})" in e for e in validator.errors))
        self.assertTrue(any("not a lab page: Purview DLP/README.md" in e for e in validator.errors))

    def test_tightening_only_lowers_or_removes_allowances(self):
        landing = "Purview DLP/Example Lab/README.md"
        step = "Purview DLP/Example Lab/Step1-Plan.md"
        validator = self.budget_validator({})
        words = word_count(validator.docs[landing])
        validator.allowances = {landing: words + 500, step: 900, "Purview DLP/README.md": 900}
        self.assertEqual(validator.tightened_allowances(), {landing: words})
        validator.allowances = {landing: words - 10}
        self.assertEqual(validator.tightened_allowances(), {landing: words - 10})
        validator.allowances = {}
        self.assertEqual(validator.tightened_allowances(), {})

    def test_malformed_baseline_fails(self):
        (self.root / "tools").mkdir()
        for content in ("not json", "[]", '{"Purview DLP/Example Lab/README.md": "many"}', '{"a/b/README.md": 0}'):
            with self.subTest(content=content):
                (self.root / BUDGET_FILE).write_text(content, encoding="utf-8")
                validator = Validator(self.root)
                validator.load_allowances()
                self.assertTrue(any(e.startswith(BUDGET_FILE) for e in validator.errors), validator.errors)
                self.assertIsNone(validator.allowances)

    def test_navigation_fixture_passes(self):
        self.assertEqual(Validator(self.root).run(), [])

    def test_template_diagram_is_aligned(self):
        text = (self.root / "templates" / "Lab Authoring" / "README.md").read_text(encoding="utf-8")
        diagram = re.search(r"```text\n(.*?)\n```", text, re.S)[1].splitlines()
        self.assertEqual(len({len(row) for row in diagram}), 1)
        borders = [[i for i, char in enumerate(row) if char in "+|"] for row in diagram]
        self.assertTrue(all(positions == borders[0] for positions in borders))

    def test_fully_registered_new_lab_passes(self):
        self.add_sample_lab()
        self.assertEqual(Validator(self.root).run(), [])

    def test_new_lab_missing_phase_map_edge_or_standalone_class_fails(self):
        self.add_sample_lab()
        self.replace("START-HERE.md",
                     "| Try | Synthetic fixture | [Example Lab](Purview%20DLP/Example%20Lab/README.md) | Draft |",
                     "")
        self.replace("START-HERE.md", "    entry -.-> example", "")
        errors = Validator(self.root).run()
        self.assertTrue(any("phase row missing lab" in e for e in errors))
        self.assertTrue(any("map needs incoming" in e for e in errors))
        self.replace("START-HERE.md", "    class example standalone", "    entry -.-> example")
        self.assert_failure("entry lab needs standalone class")

    def test_new_lab_missing_toc_and_suggested_order_fails(self):
        self.add_sample_lab()
        self.replace("README.md", "[Example Lab](Purview%20DLP/Example%20Lab/README.md)", "")
        self.replace("Purview DLP/README.md", "Begin with [Example Lab](Example%20Lab/README.md);", "Begin with the example;")
        errors = Validator(self.root).run()
        self.assertTrue(any("lab ToC must match" in e for e in errors))
        self.assertTrue(any("suggested order must link" in e for e in errors))

    def test_missing_module_fails(self):
        (self.root / "Purview Audit" / "README.md").unlink()
        self.assert_failure("area index/title required")

    def test_dspm_must_have_a_separate_catalogue_and_phase_entry(self):
        self.assertIn("Purview DSPM", MODULES)
        self.replace("README.md",
                     "| [Purview DSPM](Purview%20DSPM/README.md) | Planned | None |\n", "")
        self.replace("START-HERE.md",
                     "| Plan | Synthetic | [Purview DSPM](Purview%20DSPM/README.md) | No labs |\n", "")
        errors = Validator(self.root).run()
        self.assertTrue(any("catalogue must list" in e for e in errors), errors)
        self.assertTrue(any("missing area: Purview DSPM" in e for e in errors), errors)

    def test_catalogue_and_tree_drift_fail(self):
        self.replace("README.md", "|-- Purview DLP/", "|-- Unexpected/")
        self.replace("README.md", "[Purview DLP](Purview%20DLP/README.md)",
                     "[Purview DLP](Purview%20IRM/README.md)")
        errors = Validator(self.root).run()
        self.assertTrue(any("tree differs" in e for e in errors))
        self.assertTrue(any("catalogue must list" in e for e in errors))

    def test_step_total_and_mode_disagreement_fail(self):
        self.replace("templates/Lab Authoring/README.md", "**Total active time:** 20", "**Total active time:** 21")
        self.replace("templates/Lab Authoring/README.md", "No: Concepts", "Yes: Hands-on")
        errors = Validator(self.root).run()
        self.assertTrue(any("active total" in e for e in errors))
        self.assertTrue(any("table entry disagrees" in e for e in errors))

    def test_step_toc_and_separator_fail(self):
        self.replace("templates/Lab Authoring/Step1-Plan.md",
                     "- [References](#references)", "- [Wrong](#11-define-the-boundary)")
        self.replace("templates/Lab Authoring/Step1-Plan.md",
                     "---\n## 1.1", "## 1.1")
        errors = Validator(self.root).run()
        self.assertTrue(any("ToC must link" in e for e in errors))
        self.assertTrue(any("separator required" in e for e in errors))

    def test_navigation_and_lifecycle_fail(self):
        self.replace("templates/Lab Authoring/Step2-Verify.md",
                     "[Step 3 \u2014 Close the exercise](Step3-Cleanup.md)",
                     "[Step 1 \u2014 Plan the exercise](Step1-Plan.md)")
        self.replace("templates/Lab Authoring/README.md", "| Lifecycle | draft |", "| Lifecycle | complete |")
        errors = Validator(self.root).run()
        self.assertTrue(any("Continue footer" in e for e in errors))
        self.assertTrue(any("invalid lifecycle" in e for e in errors))

    def test_missing_step_and_unlisted_lab_fail(self):
        (self.root / "templates" / "Lab Authoring" / "Step2-Verify.md").unlink()
        (self.root / "Purview DLP" / "Unlisted Lab").mkdir()
        self.assert_failure("steps must be sequential")
        self.assert_failure("lab table must match")

    def test_short_landing_reports_errors_without_crashing(self):
        (self.root / "templates" / "Lab Authoring" / "README.md").write_text("# Incomplete\n", encoding="utf-8")
        self.assert_failure("goal must follow")

    def test_html_and_missing_image_fail(self):
        with (self.root / "START-HERE.md").open("a", encoding="utf-8") as file:
            file.write('\n<img src="missing.png">\n![Evidence](missing.png)\n')
        errors = Validator(self.root).run()
        self.assertTrue(any("raw HTML" in e for e in errors))
        self.assertTrue(any("missing target" in e for e in errors))

    def test_cli_returns_failure_for_repository_errors(self):
        import validate_content
        with patch.object(validate_content.unittest.defaultTestLoader, "discover", return_value=unittest.TestSuite()):
            with patch.object(validate_content.Validator, "run", return_value=["synthetic failure"]):
                with patch("sys.stderr"), patch("builtins.print"):
                    self.assertEqual(validate_content.main(), 1)


if __name__ == "__main__":
    unittest.main()
