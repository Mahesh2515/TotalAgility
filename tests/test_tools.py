"""Offline tests for tta_find.py, package_inspect.py and build_local_docs.py (no network)."""
import contextlib
import importlib.util
import io
import json
import re
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "skills" / "tungsten-totalagility" / "scripts"
FIXTURES = HERE / "fixtures"


def load(name):
    spec = importlib.util.spec_from_file_location(name, str(SCRIPTS / (name + ".py")))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tta_find = load("tta_find")
package_inspect = load("package_inspect")
build_local_docs = load("build_local_docs")


def run(module, *argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = module.main(list(argv))
        except SystemExit as error:
            code = error.code
    return code, out.getvalue(), err.getvalue()


class FindTests(unittest.TestCase):
    root = str(FIXTURES / "references")

    def test_default_root_is_next_to_scripts(self):
        self.assertEqual(tta_find.DEFAULT_ROOT, SCRIPTS.parent / "references")

    def test_finds_with_heading(self):
        code, out, err = run(tta_find, "ImportXpdl", "--root", self.root)
        self.assertEqual(code, 0, err)
        self.assertIn("api-calling.md :: Session :: Every call takes a sessionId.", out)
        self.assertIn("1 match(es).", out)

    def test_case_insensitive_by_default_and_case_flag(self):
        self.assertEqual(run(tta_find, "importxpdl", "--root", self.root)[0], 0)
        self.assertEqual(run(tta_find, "importxpdl", "--case", "--root", self.root)[0], 1)

    def test_whole_word(self):
        code, out, err = run(tta_find, "import", "--root", self.root)
        self.assertEqual(code, 0)
        code, out, err = run(tta_find, "importer", "--word", "--root", self.root)
        self.assertEqual(code, 0)
        code, out, err = run(tta_find, "import", "--word", "--root", self.root)
        self.assertEqual(code, 1, out)

    def test_regex_and_prefix(self):
        code, out, err = run(tta_find, r"Release(Process)?", "--regex", "--case", "--root", self.root)
        self.assertEqual(code, 0)
        self.assertTrue(all(l.startswith("process-design.md") for l in out.splitlines()[:-1]))
        code, out, err = run(tta_find, "gateway", "--prefix", "api-", "--root", self.root)
        self.assertEqual(code, 1)

    def test_limit(self):
        code, out, err = run(tta_find, "the", "--limit", "2", "--root", self.root)
        self.assertEqual(code, 0)
        self.assertIn("2 match(es).", out)

    def test_bad_regex_and_missing_root(self):
        self.assertEqual(run(tta_find, "(", "--regex", "--root", self.root)[0], 2)
        self.assertEqual(run(tta_find, "x", "--root", str(FIXTURES / "nope"))[0], 2)


class InspectTests(unittest.TestCase):
    def test_lists_entries(self):
        code, out, err = run(package_inspect, str(FIXTURES / "package_ok.zip"), "--json")
        self.assertEqual(code, 0, err)
        entries = {e["name"]: e for e in json.loads(out)["entries"]}
        xml = entries["Processes/sample_process.xml"]
        self.assertEqual(xml["kind"], "xml")
        self.assertEqual(xml["root"], "ExportedProcess")
        self.assertEqual(xml["children"], ["Header", "Nodes", "Variables"])
        self.assertEqual(entries["Images/logo.png"]["kind"], "image")
        self.assertEqual(entries["Assets/"]["kind"], "folder")
        self.assertEqual(entries["data.bin"]["kind"], "binary")
        self.assertIn("not well-formed", entries["broken.xml"]["note"])

    def test_table_output(self):
        code, out, err = run(package_inspect, str(FIXTURES / "package_ok.zip"))
        self.assertEqual(code, 0, err)
        self.assertIn("<ExportedProcess> Header, Nodes, Variables", out)
        self.assertIn("6 entries", out)

    def test_refuses_traversal(self):
        code, out, err = run(package_inspect, str(FIXTURES / "package_traversal.zip"))
        self.assertEqual(code, 1)
        self.assertIn("REFUSED", err)
        self.assertIn("../evil.txt", err)
        self.assertNotIn("fine.xml", out)

    def test_unsafe_names(self):
        for name in ("../x", "a/../../x", "/etc/x", "C:/x", "a\\b"):
            self.assertIsNotNone(package_inspect.unsafe_reason(name), name)
        for name in ("a/b.xml", "Images/", "x..y.txt"):
            self.assertIsNone(package_inspect.unsafe_reason(name), name)

    def test_not_a_zip(self):
        self.assertEqual(run(package_inspect, str(FIXTURES / "nested_articles.html"))[0], 1)


class LocalDocsTests(unittest.TestCase):
    def test_nested_articles_keep_text_after_first_nested(self):
        html = (FIXTURES / "nested_articles.html").read_text(encoding="utf-8")
        text, links, ratio = build_local_docs.html_to_text(html, "https://docs.example/x/a.html",
                                                           "https://docs.example/x/")
        self.assertIn("Text after the first nested article must be kept.", text)
        self.assertIn("## Second sub-topic", text)
        self.assertIn("- Item two", text)
        self.assertIn("Closing text of the outer topic.", text)
        self.assertNotIn("Footer text", text)
        self.assertNotIn("Should not appear", text)
        self.assertGreaterEqual(ratio, 0.9)

    def test_parser_defaults(self):
        args = build_local_docs.build_parser().parse_args(["copy"])
        self.assertEqual(args.docs_base, "https://docshield.tungstenautomation.com/TotalAgility/en_US")
        self.assertEqual(args.version_folder, "2026.4-h0tqjseu7p")
        self.assertEqual(args.label, "2026.4")
        self.assertEqual(args.out, "docs-local")
        args = build_local_docs.build_parser().parse_args(
            ["copy", "--set", "SDK_Documentation", "--with-pdfs", "--version-folder", "v", "--label", "L"])
        self.assertEqual((args.set, args.with_pdfs, args.version_folder, args.label),
                         (["SDK_Documentation"], True, "v", "L"))
        for sub in ("api-index", "status"):
            self.assertEqual(build_local_docs.build_parser().parse_args([sub, "--out", "d"]).out, "d")

    def test_help_mentions_personal_use(self):
        code, out, err = run(build_local_docs, "--help")
        self.assertEqual(code, 0)
        self.assertIn("not for redistribution", out)
        self.assertIn("pdftotext", out)

    def test_glyph_map_shipped_and_used(self):
        import tempfile
        gmap = build_local_docs.load_glyph_map()
        self.assertGreater(len(gmap), 100)
        code, names = next(iter(gmap.items()))
        sample = "Click (icon: unnamed)" + chr(int(code, 16)) + " then " + chr(0xF8FE) + ".\n"
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "sub" / "page.md"
            page.parent.mkdir()
            page.write_text(sample, encoding="utf-8")
            counts = build_local_docs.name_glyphs(tmp, gmap)
            text = page.read_text(encoding="utf-8")
        self.assertEqual(text, "Click (icon: %s) then (icon: unknown glyph U+F8FE).\n" % names[0])
        self.assertEqual(counts, {"files": 1, "named": 1, "unknown": 1})

    def test_status_offline_reports_missing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            code, out, err = run(build_local_docs, "status", "--out", tmp, "--set", "SDK_Documentation")
            self.assertEqual(code, 2)
            self.assertEqual(json.loads(out)["sets"][0]["state"], "missing")
            code, out, err = run(build_local_docs, "api-index", "--out", tmp)
            self.assertEqual(code, 1)


class HelpTests(unittest.TestCase):
    def test_help_of_each_tool(self):
        for module in (tta_find, package_inspect):
            code, out, err = run(module, "--help")
            self.assertEqual(code, 0)
            self.assertIn("python ", out)


MY_FILES = [SCRIPTS / n for n in ("ta.py", "tta_find.py", "package_inspect.py", "build_local_docs.py",
                                  "glyphmap.json")] + \
    [HERE / n for n in ("test_ta.py", "test_tools.py")] + sorted((HERE / "fixtures").rglob("*"))


class ForbiddenStringTests(unittest.TestCase):
    def test_no_forbidden_strings(self):
        words = ["rab" + "obank", "tta" + "eu", "tungsten" + "cloud", "Example_" + "Da" + "ryl", "Da" + "ryl",
                 "/" + "Users/"]
        pattern = re.compile("|".join(re.escape(w) for w in words), re.IGNORECASE)
        for path in MY_FILES:
            if path.is_file():
                data = path.read_bytes().decode("latin-1")
                self.assertIsNone(pattern.search(data), path.name)

    def test_file_names_are_portable(self):
        for path in MY_FILES:
            if path.name != ".DS_Store":
                self.assertRegex(path.name, r"^[a-z0-9._-]+$", path.name)


if __name__ == "__main__":
    unittest.main()
