"""Tests for install.py. Run from the repository root:

    python3 -m unittest tests.test_install -v      (Windows: py -m unittest tests.test_install -v)

Every install test works in temporary folders with a small fake skill, so it
does not depend on the real skill content. Only the name-rule test reads the
real skills/tungsten-totalagility/ tree.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = "tungsten-totalagility"
MARKER = "INSTALLED-VERSION.txt"
HARNESS_PATHS = {
    "copilot": Path(".github") / "skills" / SKILL,
    "claude": Path(".claude") / "skills" / SKILL,
    "codex": Path(".agents") / "skills" / SKILL,
}
EXTRA_FALLBACK = ("copilot-instructions-snippet.md", "AGENTS-snippet.md", "setup-prompt.txt")
FAKE_FILES = {
    "SKILL.md": "---\nname: tungsten-totalagility\ndescription: test\n---\nbody\n",
    "references/INDEX.md": "# index\n",
    "references/process-design.md": "# process\n",
    "assets/tenant-profile-template.md": "# template\n",
}


class InstallTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ta-install-"))
        self.repo = self.tmp / "repo"
        skill = self.repo / "skills" / SKILL
        for rel, text in FAKE_FILES.items():
            path = skill / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        # files that must never be installed or exported
        (skill / "__pycache__").mkdir()
        (skill / "__pycache__" / "x.cpython-311.pyc").write_bytes(b"\0")
        (skill / "tenant-profile.local.md").write_text("private\n", encoding="utf-8")
        (self.repo / "VERSION").write_text("0.1.0\n", encoding="utf-8")
        shutil.copy2(str(REPO / "install.py"), str(self.repo / "install.py"))
        (self.repo / "fallback").mkdir()
        for name in EXTRA_FALLBACK:
            (self.repo / "fallback" / name).write_text("fallback %s\n" % name, encoding="utf-8")
        self.home = self.tmp / "home"
        self.home.mkdir()
        self.target = self.tmp / "target"
        self.target.mkdir()

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def run_install(self, *args, script=None):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        script = script or (self.repo / "install.py")
        return subprocess.run(
            [sys.executable, str(script)] + [str(a) for a in args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, env=env)

    def installed(self, harness):
        return self.target / HARNESS_PATHS[harness]

    def set_version(self, version):
        (self.repo / "VERSION").write_text(version + "\n", encoding="utf-8")


class TestInstall(InstallTestCase):
    def test_help_exits_zero(self):
        result = self.run_install("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("--harness", result.stdout)
        self.assertIn("--from-zip", result.stdout)

    def test_missing_arguments_is_usage_error(self):
        self.assertEqual(self.run_install("--harness", "claude").returncode, 2)
        self.assertEqual(self.run_install("--harness", "nope", "--target", self.target).returncode, 2)

    def test_missing_target_is_error(self):
        result = self.run_install("--harness", "claude", "--target", self.tmp / "absent")
        self.assertEqual(result.returncode, 1)

    def test_each_harness_gets_its_folder(self):
        for harness in ("copilot", "claude", "codex"):
            result = self.run_install("--harness", harness, "--target", self.target)
            self.assertEqual(result.returncode, 0, result.stderr)
            dest = self.installed(harness)
            self.assertTrue((dest / "SKILL.md").is_file())
            self.assertTrue((dest / "references" / "INDEX.md").is_file())

    def test_all_installs_three_real_copies(self):
        result = self.run_install("--harness", "all", "--target", self.target)
        self.assertEqual(result.returncode, 0, result.stderr)
        for harness in HARNESS_PATHS:
            dest = self.installed(harness)
            for rel in FAKE_FILES:
                path = dest / rel
                self.assertTrue(path.is_file(), path)
                self.assertFalse(path.is_symlink(), path)
            self.assertFalse(dest.is_symlink())

    def test_install_carries_installer_and_fallback(self):
        self.run_install("--harness", "claude", "--target", self.target)
        dest = self.installed("claude")
        self.assertTrue((dest / "install.py").is_file())
        for name in EXTRA_FALLBACK:
            self.assertTrue((dest / "fallback" / name).is_file(), name)

    def test_personal_installs_in_home_folders(self):
        result = self.run_install("--harness", "all", "--personal")
        self.assertEqual(result.returncode, 0, result.stderr)
        for parts in ((".copilot", "skills"), (".claude", "skills"), (".agents", "skills")):
            self.assertTrue(self.home.joinpath(*parts, SKILL, "SKILL.md").is_file(), parts)
        self.assertEqual(list(self.target.iterdir()), [])
        result = self.run_install("--harness", "copilot", "--personal", "--uninstall")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.home / ".copilot" / "skills" / SKILL).exists())

    def test_target_and_personal_are_exclusive(self):
        result = self.run_install("--harness", "claude", "--personal", "--target", self.target)
        self.assertEqual(result.returncode, 2)

    def test_installed_folder_can_install_itself_elsewhere(self):
        self.run_install("--harness", "codex", "--target", self.target)
        installed_script = self.installed("codex") / "install.py"
        other = self.tmp / "other"
        other.mkdir()
        result = self.run_install("--harness", "claude", "--target", other, script=installed_script)
        self.assertEqual(result.returncode, 0, result.stderr)
        dest = other / HARNESS_PATHS["claude"]
        self.assertTrue((dest / "references" / "INDEX.md").is_file())
        self.assertIn("version: 0.1.0", (dest / MARKER).read_text(encoding="utf-8"))
        result = self.run_install("--harness", "codex", "--target", self.target, script=installed_script)
        self.assertEqual(result.returncode, 3)

    def test_marker_has_version_date_and_files(self):
        self.run_install("--harness", "claude", "--target", self.target)
        text = (self.installed("claude") / MARKER).read_text(encoding="utf-8")
        self.assertIn("version: 0.1.0", text)
        self.assertRegex(text, r"date: \d{4}-\d{2}-\d{2}")
        self.assertIn("  references/INDEX.md", text)

    def test_excluded_files_are_not_installed(self):
        self.run_install("--harness", "codex", "--target", self.target)
        dest = self.installed("codex")
        self.assertFalse((dest / "__pycache__").exists())
        self.assertFalse((dest / "tenant-profile.local.md").exists())

    def test_dry_run_writes_nothing(self):
        result = self.run_install("--harness", "all", "--target", self.target, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("SKILL.md", result.stdout)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_refuses_newer_installed_version_without_force(self):
        self.set_version("0.2.0")
        self.assertEqual(self.run_install("--harness", "claude", "--target", self.target).returncode, 0)
        self.set_version("0.1.0")
        result = self.run_install("--harness", "claude", "--target", self.target)
        self.assertEqual(result.returncode, 3)
        self.assertIn("version: 0.2.0", (self.installed("claude") / MARKER).read_text(encoding="utf-8"))
        result = self.run_install("--harness", "claude", "--target", self.target, "--force")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("version: 0.1.0", (self.installed("claude") / MARKER).read_text(encoding="utf-8"))

    def test_version_compare_is_numeric(self):
        self.set_version("0.10.0")
        self.run_install("--harness", "codex", "--target", self.target)
        self.set_version("0.9.0")
        self.assertEqual(self.run_install("--harness", "codex", "--target", self.target).returncode, 3)

    def test_all_refuses_before_writing_any_harness(self):
        self.set_version("0.2.0")
        self.run_install("--harness", "codex", "--target", self.target)
        self.set_version("0.1.0")
        result = self.run_install("--harness", "all", "--target", self.target)
        self.assertEqual(result.returncode, 3)
        self.assertFalse(self.installed("copilot").exists())
        self.assertFalse(self.installed("claude").exists())

    def test_refuses_folder_it_did_not_write(self):
        foreign = self.installed("copilot")
        foreign.mkdir(parents=True)
        (foreign / "SKILL.md").write_text("someone else's\n", encoding="utf-8")
        result = self.run_install("--harness", "copilot", "--target", self.target)
        self.assertEqual(result.returncode, 3)
        self.assertEqual((foreign / "SKILL.md").read_text(encoding="utf-8"), "someone else's\n")

    def test_same_or_older_version_updates_and_drops_stale_files(self):
        self.run_install("--harness", "claude", "--target", self.target)
        (self.repo / "skills" / SKILL / "references" / "process-design.md").unlink()
        self.set_version("0.1.1")
        result = self.run_install("--harness", "claude", "--target", self.target)
        self.assertEqual(result.returncode, 0, result.stderr)
        dest = self.installed("claude")
        self.assertFalse((dest / "references" / "process-design.md").exists())
        self.assertTrue((dest / "references" / "INDEX.md").is_file())

    def test_uninstall_removes_only_installed_files(self):
        self.run_install("--harness", "all", "--target", self.target)
        dest = self.installed("claude")
        own = dest / "references" / "my-notes.md"
        own.write_text("mine\n", encoding="utf-8")
        neighbour = self.target / ".claude" / "skills" / "other-skill" / "SKILL.md"
        neighbour.parent.mkdir(parents=True)
        neighbour.write_text("other\n", encoding="utf-8")
        result = self.run_install("--harness", "claude", "--target", self.target, "--uninstall")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(own.is_file())
        self.assertFalse((dest / "SKILL.md").exists())
        self.assertFalse((dest / MARKER).exists())
        self.assertTrue(neighbour.is_file())
        self.assertTrue((self.installed("codex") / "SKILL.md").is_file())

    def test_uninstall_removes_folder_when_empty(self):
        self.run_install("--harness", "codex", "--target", self.target)
        result = self.run_install("--harness", "codex", "--target", self.target, "--uninstall")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.installed("codex").exists())

    def test_uninstall_refuses_folder_without_marker(self):
        foreign = self.installed("codex")
        foreign.mkdir(parents=True)
        (foreign / "SKILL.md").write_text("x\n", encoding="utf-8")
        result = self.run_install("--harness", "codex", "--target", self.target, "--uninstall")
        self.assertEqual(result.returncode, 3)
        self.assertTrue((foreign / "SKILL.md").is_file())

    def test_uninstall_dry_run_keeps_files(self):
        self.run_install("--harness", "claude", "--target", self.target)
        result = self.run_install("--harness", "claude", "--target", self.target, "--uninstall", "--dry-run")
        self.assertEqual(result.returncode, 0)
        self.assertTrue((self.installed("claude") / "SKILL.md").is_file())


class TestZip(InstallTestCase):
    def export(self):
        zip_path = self.tmp / "out" / "skill.zip"
        result = self.run_install("--export", zip_path)
        self.assertEqual(result.returncode, 0, result.stderr)
        return zip_path

    def test_export_holds_one_folder_with_marker(self):
        zip_path = self.export()
        with zipfile.ZipFile(str(zip_path)) as archive:
            names = archive.namelist()
            marker = archive.read("%s/%s" % (SKILL, MARKER)).decode("utf-8")
        self.assertTrue(names)
        self.assertIn("README.txt", names)
        for name in names:
            if name == "README.txt":
                continue
            self.assertTrue(name.startswith(SKILL + "/"), name)
            self.assertFalse(name.startswith("/"), name)
            self.assertNotIn("\\", name)
            self.assertNotIn(":", name)
            self.assertNotIn("..", name.split("/"))
        self.assertIn("%s/SKILL.md" % SKILL, names)
        self.assertIn("%s/install.py" % SKILL, names)
        for name in EXTRA_FALLBACK:
            self.assertIn("%s/fallback/%s" % (SKILL, name), names)
        self.assertNotIn("%s/tenant-profile.local.md" % SKILL, names)
        self.assertFalse(any("__pycache__" in n for n in names))
        self.assertIn("version: 0.1.0", marker)

    def test_export_without_path_writes_to_dist(self):
        result = self.run_install("--export")
        self.assertEqual(result.returncode, 0, result.stderr)
        zip_path = self.repo / "dist" / "tungsten-totalagility-skill-0.1.0.zip"
        self.assertTrue(zip_path.is_file())

    def test_export_dry_run_writes_nothing(self):
        zip_path = self.tmp / "dry.zip"
        result = self.run_install("--export", zip_path, "--dry-run")
        self.assertEqual(result.returncode, 0)
        self.assertFalse(zip_path.exists())

    def test_unzipped_export_is_a_ready_skill_folder(self):
        zip_path = self.export()
        skills_dir = self.target / ".agents" / "skills"
        skills_dir.mkdir(parents=True)
        with zipfile.ZipFile(str(zip_path)) as archive:
            archive.extractall(str(skills_dir))  # our own ZIP, as a user would unzip it
        self.assertTrue((skills_dir / SKILL / "SKILL.md").is_file())
        self.assertTrue((skills_dir / SKILL / MARKER).is_file())
        self.assertTrue((skills_dir / SKILL / "install.py").is_file())

    def test_install_from_zip(self):
        zip_path = self.export()
        result = self.run_install("--from-zip", zip_path, "--harness", "all", "--target", self.target)
        self.assertEqual(result.returncode, 0, result.stderr)
        for harness in HARNESS_PATHS:
            dest = self.installed(harness)
            self.assertTrue((dest / "references" / "INDEX.md").is_file())
            self.assertTrue((dest / "install.py").is_file())
            self.assertTrue((dest / "fallback" / "setup-prompt.txt").is_file())
            text = (dest / MARKER).read_text(encoding="utf-8")
            self.assertIn("version: 0.1.0", text)
            self.assertIn("source: zip", text)

    def test_lone_installer_from_zip_installs(self):
        """The setup prompt's route: extract only install.py, then run it with --from-zip."""
        zip_path = self.export()
        lone = self.tmp / "lone"
        lone.mkdir()
        with zipfile.ZipFile(str(zip_path)) as archive:
            (lone / "install.py").write_bytes(archive.read("%s/install.py" % SKILL))
        result = self.run_install("--from-zip", zip_path, "--harness", "copilot", "--target", self.target,
                                  script=lone / "install.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        dest = self.installed("copilot")
        self.assertTrue((dest / "SKILL.md").is_file())
        self.assertTrue((dest / "fallback" / "AGENTS-snippet.md").is_file())
        self.assertEqual(sorted(p.name for p in lone.iterdir()), ["install.py"])

    def test_export_from_installed_folder_writes_to_current_folder(self):
        self.run_install("--harness", "claude", "--target", self.target)
        installed_script = self.installed("claude") / "install.py"
        work = self.tmp / "work"
        work.mkdir()
        result = subprocess.run([sys.executable, str(installed_script), "--export"], cwd=str(work),
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((work / "tungsten-totalagility-skill-0.1.0.zip").is_file())
        self.assertFalse((self.installed("claude") / "dist").exists())
        with zipfile.ZipFile(str(work / "tungsten-totalagility-skill-0.1.0.zip")) as archive:
            names = archive.namelist()
        self.assertIn("%s/SKILL.md" % SKILL, names)
        self.assertFalse(any(n.endswith(".zip") for n in names))

    def write_zip(self, entries):
        zip_path = self.tmp / "bad.zip"
        with zipfile.ZipFile(str(zip_path), "w") as archive:
            archive.writestr("%s/%s" % (SKILL, MARKER), "version: 0.1.0\nfiles:\n")
            for name in entries:
                archive.writestr(name, "x")
        return zip_path

    def test_from_zip_refuses_traversal_and_absolute_entries(self):
        bad_names = [
            "%s/../evil.txt" % SKILL,
            "/%s/abs.txt" % SKILL,
            "%s\\win.txt" % SKILL,
            "C:/%s/drive.txt" % SKILL,
            "other-folder/file.txt",
        ]
        for bad in bad_names:
            zip_path = self.write_zip(["%s/SKILL.md" % SKILL, bad])
            result = self.run_install("--from-zip", zip_path, "--harness", "claude", "--target", self.target)
            self.assertEqual(result.returncode, 1, bad)
            self.assertEqual(list(self.target.iterdir()), [], bad)
            self.assertFalse((self.tmp / "evil.txt").exists())

    def test_from_zip_refuses_non_zip(self):
        not_zip = self.tmp / "plain.zip"
        not_zip.write_text("hello", encoding="utf-8")
        result = self.run_install("--from-zip", not_zip, "--harness", "claude", "--target", self.target)
        self.assertEqual(result.returncode, 1)


class TestSetupPrompt(unittest.TestCase):
    def test_readme_holds_the_same_prompt(self):
        readme = (REPO / "README.md").read_text(encoding="utf-8")
        prompt = (REPO / "fallback" / "setup-prompt.txt").read_text(encoding="utf-8")
        self.assertIn("```text\n" + prompt + "```", readme)
        self.assertTrue(prompt.startswith("SOURCE: <"))
        self.assertLessEqual(len(prompt.splitlines()), 45)


NAME_RULE = re.compile(r"^[A-Za-z0-9._-]+$")
MAX_REL_PATH = 100


class TestSkillTreeNames(unittest.TestCase):
    """The real skill folder must survive Windows: safe names, no case clashes, short paths."""

    def test_names_case_and_length(self):
        root = REPO / "skills" / SKILL
        if not root.is_dir():
            self.skipTest("skill folder not present yet")
        bad_chars, too_long, seen, clashes = [], [], {}, []
        for path in sorted(root.rglob("*")):
            rel = path.relative_to(root).as_posix()
            if "__pycache__" in rel.split("/") or path.name == ".DS_Store":
                continue
            if not NAME_RULE.match(path.name):
                bad_chars.append(rel)
            if len(rel) > MAX_REL_PATH:
                too_long.append("%s (%d)" % (rel, len(rel)))
            key = rel.lower()
            if key in seen and seen[key] != rel:
                clashes.append("%s vs %s" % (seen[key], rel))
            seen.setdefault(key, rel)
        problems = []
        if bad_chars:
            problems.append("names with characters outside A-Z a-z 0-9 . _ -: %s" % bad_chars)
        if clashes:
            problems.append("names that differ only by case: %s" % clashes)
        if too_long:
            problems.append("paths over %d characters: %s" % (MAX_REL_PATH, too_long))
        self.assertFalse(problems, "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
