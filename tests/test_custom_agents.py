"""Offline contract checks for the workspace's flat Copilot agent definitions."""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / ".github" / "agents"
CONTRACT = ROOT / ".github" / "totalagility-agent-contract.md"


def read_agent(path):
    """Parse the deliberately restricted flat YAML subset used by these agents."""
    text = path.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed frontmatter: %s" % path.name)
    header = {}
    for line in match[1].splitlines():
        field = re.fullmatch(r"([a-z][a-z-]*): (.+)", line)
        if not field or field[1] in header:
            raise ValueError("Invalid or duplicate field: %s" % line)
        key, value = field.groups()
        if value.startswith("["):
            header[key] = json.loads(value)
        elif re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 .,/()-]*", value):
            header[key] = value
        else:
            raise ValueError("Unsupported scalar: %s" % line)
    return header, match[2]


class CustomAgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.agents = {path.name[:-len(".agent.md")]: (path, *read_agent(path))
                      for path in AGENTS.glob("*.agent.md")}

    def test_phase_inventory_and_copilot_schema(self):
        expected = {"ta-coordinator", "ta-requirements", "ta-design", "ta-development",
                    "ta-forms-ui", "ta-testing", "ta-review", "ta-deployment",
                    "ta-operations"}
        self.assertEqual(set(self.agents), expected)
        for name, (path, header, body) in self.agents.items():
            with self.subTest(agent=name):
                self.assertEqual(set(header), {"name", "description", "target",
                                               "tools", "skills"})
                self.assertEqual(header["name"], name)
                self.assertEqual(header["target"], "github-copilot")
                self.assertTrue(header["description"])
                self.assertTrue(body.strip())
                self.assertIsInstance(header["tools"], list)
                self.assertEqual(len(header["tools"]), len(set(header["tools"])))
                self.assertLessEqual(set(header["tools"]),
                                     {"read", "search", "edit", "execute", "agent"})

    def test_tool_boundaries(self):
        self.assertEqual(set(self.agents["ta-review"][1]["tools"]), {"read", "search"})
        for name in ("ta-requirements", "ta-design"):
            self.assertEqual(set(self.agents[name][1]["tools"]), {"read", "search", "edit"})
        self.assertEqual(set(self.agents["ta-coordinator"][1]["tools"]),
                         {"read", "search", "edit", "agent"})
        for name in ("ta-development", "ta-forms-ui", "ta-testing", "ta-deployment",
                     "ta-operations"):
            self.assertEqual(set(self.agents[name][1]["tools"]),
                             {"read", "search", "edit", "execute"})

    def test_shared_contract_and_skill_resolve(self):
        source = ROOT / "skills" / "tungsten-totalagility" / "SKILL.md"
        skill_name = re.search(r"^name: (.+)$", source.read_text(encoding="utf-8"),
                               re.MULTILINE)[1]
        for name, (path, header, body) in self.agents.items():
            with self.subTest(agent=name):
                self.assertEqual(header["skills"], [skill_name])
                self.assertIn("[shared SDLC contract](../totalagility-agent-contract.md)",
                              body)
                self.assertEqual((path.parent / "../totalagility-agent-contract.md").resolve(),
                                 CONTRACT.resolve())
        self.assertTrue(CONTRACT.is_file())
        contract = CONTRACT.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", contract):
            # A fresh checkout needs the source fallback, not an installed copy.
            if target == "skills/tungsten-totalagility/SKILL.md":
                continue
            self.assertTrue((CONTRACT.parent / target).is_file(), target)
        self.assertIn("ta-projects.local/",
                      (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines())

    def test_routing_targets_exist_and_coordinator_covers_phases(self):
        for name, (path, header, body) in self.agents.items():
            targets = set(re.findall(r"`(ta-[a-z]+(?:-[a-z]+)*)`", body))
            with self.subTest(agent=name):
                self.assertTrue(targets, "Missing routing destinations")
                self.assertLessEqual(targets, set(self.agents))
                self.assertNotIn(name, targets)
                if name == "ta-coordinator":
                    self.assertEqual(targets, set(self.agents) - {name})


if __name__ == "__main__":
    unittest.main()
