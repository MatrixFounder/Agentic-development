"""A generated draft parses as YAML, and an unfilled or broken one passes no gate.

Three scripts meet here. `init_skill.py` writes the draft, `validate_skill.py` judges it and
`package_skill.py` archives it. The template once held `description: Use when [TRIGGER: …]`
without quotes, so every new draft had frontmatter that strict YAML parsers reject, and the
packager, which read `name:` and `description:` line by line, archived it.
"""
import io
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS))

import init_skill  # noqa: E402
import package_skill  # noqa: E402
import validate_skill  # noqa: E402

try:
    import yaml
except ImportError:
    yaml = None

CONFIG = {
    "validation": {"enforce_cso_prefix": True, "allowed_cso_prefixes": ["Use when"]},
    "taxonomy": {"tiers": [{"value": 0}, {"value": 1}, {"value": 2}]},
}

BROKEN = "Use when packaging a draft: strict parsers reject this."
FILLED = '"Use when packaging a draft: strict parsers accept this."'


class DraftCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def write_skill(self, description, name="demo-skill", tier="2"):
        skill = self.root / "demo-skill"
        skill.mkdir(exist_ok=True)
        (skill / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {description}\ntier: {tier}\nversion: 1.0\n"
            "---\n# Demo Skill\n\nBody.\n", encoding="utf-8")
        return skill

    def validate(self, skill):
        with redirect_stdout(io.StringIO()) as out:
            passed = validate_skill.validate_skill(str(skill), CONFIG)
        return passed, out.getvalue()

    def package(self, skill):
        """(archive or None, report). A refusal must leave no archive behind."""
        dist = self.root / "dist"
        with redirect_stdout(io.StringIO()) as out:
            archive = package_skill.package_skill(skill, dist)
        if archive is None:
            self.assertEqual([], list(dist.glob("*")) if dist.exists() else [])
        return archive, out.getvalue()


class TestAGeneratedDraft(DraftCase):
    def generate(self):
        """The draft as the command line writes it, from the shipped template."""
        root = self.root / "template"
        root.mkdir()
        run = subprocess.run(
            [sys.executable, str(SCRIPTS / "init_skill.py"), "demo-skill",
             "--tier", "2", "--path", str(root)],
            cwd=str(root), capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=60)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        return root / "demo-skill"

    def generate_from_the_fallback(self):
        """The draft `init_skill.py` writes when the template file is missing."""
        root = self.root / "fallback"
        root.mkdir()
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(root)
        with mock.patch.object(init_skill, "script_dir", str(self.root / "absent" / "scripts")), \
                redirect_stdout(io.StringIO()):
            init_skill.create_skill("demo-skill", str(root), 2, {})
        return root / "demo-skill"

    def drafts(self):
        return (("template", self.generate), ("fallback", self.generate_from_the_fallback))

    @unittest.skipIf(yaml is None, "PyYAML is not installed")
    def test_the_frontmatter_parses_as_strict_yaml(self):
        for label, generate in self.drafts():
            with self.subTest(source=label):
                frontmatter, err = validate_skill.extract_frontmatter(generate() / "SKILL.md")
                self.assertIsNone(err)
                meta = yaml.safe_load(frontmatter)
                self.assertEqual("demo-skill", meta["name"])
                self.assertEqual(2, meta["tier"])
                self.assertTrue(meta["description"].startswith("Use when [TRIGGER"))

    def test_the_unfilled_draft_passes_neither_gate(self):
        for label, generate in self.drafts():
            with self.subTest(source=label):
                draft = generate()
                passed, report = self.validate(draft)
                self.assertFalse(passed)
                self.assertIn("template slot '[TRIGGER", report)
                archive, report = self.package(draft)
                self.assertIsNone(archive)
                self.assertIn("template slot '[TRIGGER", report)

    def test_the_draft_passes_both_gates_once_the_slot_is_filled(self):
        draft = self.generate()
        skill_md = draft / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        slot = "[TRIGGER: specific symptoms or situations]..."
        self.assertIn(slot, text)
        skill_md.write_text(text.replace(slot, "a demo is needed."), encoding="utf-8")
        passed, report = self.validate(draft)
        self.assertTrue(passed, report)
        archive, report = self.package(draft)
        self.assertIsNotNone(archive, report)


class TestTheTemplateSlotRule(unittest.TestCase):
    def test_brackets_of_a_finished_description_are_not_a_slot(self):
        for description in (
                "Use when a page holds [[wikilinks]] or a [link](https://example.com).",
                "Use when running `tool [--page-size letter|a4]`.",
                "Use when a trigger fires. Triggers: [a, b].",
                "Use when the model id ends in [1m]."):
            with self.subTest(description=description):
                self.assertEqual([], validate_skill.check_description_filled(description))


class TestThePackagerReadsYaml(DraftCase):
    @unittest.skipIf(yaml is None, "PyYAML is not installed")
    def test_broken_frontmatter_is_refused(self):
        archive, report = self.package(self.write_skill(BROKEN))
        self.assertIsNone(archive)
        self.assertIn("Strict YAML Parse Error", report)

    def test_broken_frontmatter_is_refused_without_pyyaml(self):
        """`validate_skill.py` only warns there. An archive leaves the machine, so this refuses."""
        with mock.patch.dict(sys.modules, {"yaml": None}):
            archive, report = self.package(self.write_skill(BROKEN))
        self.assertIsNone(archive)
        self.assertIn("unquoted scalar", report)

    def test_a_colon_in_a_yaml_comment_is_not_refused_without_pyyaml(self):
        skill = self.write_skill(FILLED, tier="2 # See: the tier list")
        with mock.patch.dict(sys.modules, {"yaml": None}):
            archive, report = self.package(skill)
        self.assertIsNotNone(archive, report)

    def test_valid_frontmatter_is_archived(self):
        for label, description in (("quoted", FILLED),
                                   ("folded", ">-\n  Use when folding: a long\n  description."),
                                   ("plain", "Use when nothing needs quotes.")):
            with self.subTest(description=label):
                archive, report = self.package(self.write_skill(description))
                self.assertIsNotNone(archive, report)
                with zipfile.ZipFile(archive) as zf:
                    self.assertIn("demo-skill/SKILL.md", zf.namelist())

    def test_the_name_and_description_rules_still_hold(self):
        for label, kwargs, message in (
                ("no name", {"name": '""'}, "Missing 'name'"),
                ("not kebab-case", {"name": "Demo_Skill"}, "kebab-case"),
                ("no description", {"description": '""'}, "Missing 'description'")):
            with self.subTest(case=label):
                archive, report = self.package(
                    self.write_skill(**{"description": FILLED, **kwargs}))
                self.assertIsNone(archive)
                self.assertIn(message, report)


if __name__ == "__main__":
    unittest.main()
