#!/usr/bin/env python3
"""Build skills/tungsten-totalagility/references/ from the checked audit notes.

The topics of the 47 checked note files are moved word for word into topic files named
<group>-<subject>.md. Only two things change inside a topic: the `Sources:` line gets the
public URLs of the cited pages in place of the audit's corpus paths, and a heading gets a
short origin suffix in parentheses when two topics in one file would share a heading. Two
mechanical substitutions apply to all text (see SUBSTITUTIONS and the private-use glyph
rule); tools/check_references.py applies the same ones when it compares.

Also written: doc-contradictions-*.md (the "Gaps and oddities" sections), api-index-*.md,
api-models-*.md, api-design-time-routes.md, doc-index-*.md, INDEX.md and index-topics-*.md.

Usage:
  build_references.py map   --audit AUDIT   regenerate rule rows of tools/reference-map.tsv
  build_references.py build --audit AUDIT   write the reference files (reads the map)
  build_references.py all   --audit AUDIT   map, then build

AUDIT is the audit folder (holding findings/, corpus/, lanes/, notes/); it may also come from
the environment variable TA_AUDIT. Python 3 standard library only.
Exit codes: 0 done, 1 usage or input error, 2 build problems (e.g. unassigned topic, file over cap).
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from reference_rules import RULES, LANE_DEFAULTS  # noqa: E402

DEFAULT_OUT = os.path.join(REPO, "skills", "tungsten-totalagility", "references")
DEFAULT_MAP = os.path.join(HERE, "reference-map.tsv")
CAP = 40000
PDF_BASE = "https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/"
STD_LINE = ("Tungsten TotalAgility 2026.4. Distilled from the official documentation; "
            "every topic ends with its source pages.")
TENANT_LABEL = "(observed on a 2026.3 tenant, not in the 2026.4 documentation)"

# Text substitutions applied to every copied text (the checker applies the same list).
# The public cloud host-name pattern is masked because the repository must not carry it.
SUBSTITUTIONS = [("tungsten" + "cloud", "[cloud-domain]")]  # split so this file holds no forbidden string
PUA_RE = re.compile("[-\U000f0000-\U000ffffd\U00100000-\U0010fffd]")

GROUP_TITLES = {
    "product-map": "Product map", "glossary": "Glossary", "version-notes": "Version notes",
    "process-design": "Process design", "activities": "Activities",
    "variables-and-expressions": "Variables and expressions", "business-rules": "Business rules",
    "cases": "Cases", "process-testing-and-debugging": "Process testing and debugging",
    "form-building": "Form building", "form-controls": "Form controls",
    "form-actions-and-events": "Form actions and events", "form-code": "Form code",
    "capture-groups-and-fields": "Capture groups and fields", "capture-profiles": "Capture profiles",
    "capture-client": "Capture client", "docai-studio": "DocAI Studio",
    "studio-workflow-rpa-agent": "TotalAgility Studio: Workflow, RPA and AI Agent apps",
    "td-projects-and-classification": "Transformation Designer: projects and classification",
    "td-locators": "Transformation Designer: locators",
    "td-validation-and-formatting": "Transformation Designer: validation and formatting",
    "td-online-learning-and-benchmarks": "Transformation Designer: online learning and benchmarks",
    "td-scripting": "Transformation Designer: scripting",
    "web-services-and-dotnet": "Web services and .NET assemblies", "import-sources": "Import sources",
    "generative-ai-and-knowledge-base": "Generative AI and AI Knowledge Base",
    "mcp-and-oauth": "MCP and OAuth", "other-connectors": "Other connectors",
    "api-calling": "Calling the API", "packages-and-deployment": "Packages and deployment",
    "github-integration": "GitHub integration", "system-settings": "System settings",
    "security-and-access": "Security and access", "workspace-and-jobs": "Workspace and jobs",
    "reporting-data": "Reporting data", "platform-services": "Platform services",
    "best-practices-rules": "Best practices rules", "worked-examples": "Worked examples",
}
WORD_FIX = {"sla": "SLA", "mcp": "MCP", "rpa": "RPA", "ai": "AI", "api": "API", "docai": "DocAI",
            "crm": "CRM", "infosec": "InfoSec", "vrs": "VRS", "db": "DB", "dotnet": ".NET"}

ORIGIN = [
    (r"^pdf-features", "Features Guide"), (r"^pdf-best", "Best Practices Guide"),
    (r"^pdf-architecture", "Architecture and cloud guides"), (r"^pdf-admin", "Administrator's Guide"),
    (r"^pdf-integration", "Integration Server Installation Guide"), (r"^pdf-reporting", "Reporting guides"),
    (r"^as-", "Advanced Studio help"), (r"^studio-", "TotalAgility Studio help"),
    (r"^td-", "Transformation Designer help"), (r"^tdscript", "Scripting help"),
    (r"^capclient", "Capture client help"), (r"^tutorials", "Tutorials"),
    (r"^connectors", "Connectors help"), (r"^platform", "Tenant Management System help"),
    (r"^workspace", "Workspace help"), (r"^sdk-", "API documentation"), (r"^00-", "Release notes"),
]

CONTRA_AREAS = [
    ("release-notes", r"^00-"),
    ("advanced-studio-processes", r"^as-(basics|workflow|data-bench)"),
    ("advanced-studio-forms", r"^as-ui"),
    ("advanced-studio-capture-integration", r"^as-"),
    ("transformation-designer", r"^td|^tdscript"),
    ("studio-workspace-clients-tutorials", r"^(studio|workspace|sdk|capclient|tutorials|connectors|platform)"),
    ("pdf-guides", r"^pdf-"),
]


class Problem(Exception):
    pass


def clean(text, glyphs=None):
    for a, b in SUBSTITUTIONS:
        text = text.replace(a, b)

    def name(m):
        code = "%04x" % ord(m.group(0))
        if glyphs is not None:
            glyphs["count"] = glyphs.get("count", 0) + 1
        names = (glyphs or {}).get("map", {}).get(code)
        return "[icon: %s]" % names[0] if names else "[icon]"
    return PUA_RE.sub(name, text)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    text = text.replace("\r\n", "\n")
    if not text.endswith("\n"):
        text += "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def lanes(audit):
    rows = read(os.path.join(audit, "lanes", "lanes.tsv")).splitlines()[1:]
    return [tuple(r.split("\t")[:2]) for r in rows if r.strip()]


def split_sections(text):
    """Return [(heading, full_section_text)] for every '## ' section (no preamble)."""
    out = []
    parts = re.split(r"(?m)^(?=## )", text)
    for p in parts:
        if not p.startswith("## "):
            continue
        h = p.split("\n", 1)[0][3:].strip()
        out.append((h, p.rstrip()))
    return out


def is_meta(h):
    return h.startswith("Coverage") or h.startswith("Gaps")


def load_topics(audit):
    topics, gaps = [], []
    for lane, title in lanes(audit):
        seen = {}
        for h, sec in split_sections(read(os.path.join(audit, "findings", lane + ".md"))):
            if h.startswith("Coverage"):
                continue
            if h.startswith("Gaps"):
                gaps.append((lane, title, sec))
                continue
            seen[h] = seen.get(h, 0) + 1
            if seen[h] > 1:
                raise Problem("duplicate heading in lane %s: %s" % (lane, h))
            topics.append({"lane": lane, "title": title, "heading": h, "text": sec})
    return topics, gaps


# ---------------------------------------------------------------- source URLs
class Urls:
    def __init__(self, audit):
        self.corpus = os.path.join(audit, "corpus")
        self.cache = {}

    def url(self, rel):
        if rel in self.cache:
            return self.cache[rel]
        u = None
        if rel.endswith(".txt") and "/print/" in rel:
            name = os.path.basename(rel)[:-4]
            name = re.sub(r"\.part\d+$", "", name)
            u = PDF_BASE + name + ".pdf"
        else:
            p = os.path.join(self.corpus, rel)
            if os.path.isfile(p):
                with open(p, encoding="utf-8", errors="replace") as f:
                    m = re.match(r"<!-- source: (\S+) -->", f.readline())
                if m:
                    u = m.group(1)
        if not u:
            raise Problem("no public URL for cited page %s" % rel)
        self.cache[rel] = u
        return u

    def line(self, line):
        rest = line[len("Sources:"):]
        urls = []
        for p in re.split(r"[,;]\s*|\s+", rest.strip()):
            p = p.strip().strip("`").rstrip(".")
            if p.endswith((".md", ".txt")):
                u = self.url(p)
                if u not in urls:
                    urls.append(u)
        if not urls:
            raise Problem("Sources line without pages: %s" % line[:80])
        return "Sources: " + ", ".join(urls)


def set_root(corpus, rel):
    """(set label, root URL) for a corpus-relative page path."""
    d = os.path.dirname(rel)
    while d and d.count("/") >= 1:
        toc = os.path.join(corpus, d, "toc.md")
        if os.path.isfile(toc):
            m = re.search(r"(?m)^Source root: (\S+)", read(toc))
            return d, (m.group(1) if m else "")
        d = os.path.dirname(d)
    return os.path.dirname(rel), ""


# ---------------------------------------------------------------- mapping
def rule_target(lane, heading):
    for target, lre, hre in RULES:
        if re.search(lre, lane, re.I) and re.search(hre, heading):
            return target
    return LANE_DEFAULTS.get(lane)


def read_map(path):
    rows = []
    if os.path.isfile(path):
        for line in read(path).splitlines()[1:]:
            if line.strip():
                c = line.split("\t")
                rows.append({"lane": c[0], "heading": c[1], "target": c[2], "how": c[3] if len(c) > 3 else "rule"})
    return rows


def cmd_map(args):
    topics, _ = load_topics(args.audit)
    manual = {(r["lane"], r["heading"]): r for r in read_map(args.map) if r["how"] == "manual"}
    out, missing = [], []
    for t in topics:
        key = (t["lane"], t["heading"])
        if key in manual:
            out.append((t["lane"], t["heading"], manual[key]["target"], "manual"))
            continue
        tg = rule_target(t["lane"], t["heading"])
        if not tg:
            missing.append(key)
            tg = "UNASSIGNED"
        out.append((t["lane"], t["heading"], tg, "rule"))
    with open(args.map, "w", encoding="utf-8", newline="\n") as f:
        f.write("lane\theading\ttarget\thow\n")
        for r in out:
            f.write("\t".join(r) + "\n")
    print("map: %d topics, %d manual rows kept, %d unassigned -> %s" % (
        len(out), sum(1 for r in out if r[3] == "manual"), len(missing), os.path.relpath(args.map, REPO)))
    for k in missing:
        print("  UNASSIGNED: %s | %s" % k)
    return 2 if missing else 0


# ---------------------------------------------------------------- rendering helpers
def title_for(stem):
    base = re.sub(r"-\d+$", "", stem)
    part = re.search(r"-(\d+)$", stem)
    for g in sorted(GROUP_TITLES, key=len, reverse=True):
        if base == g or base.startswith(g + "-"):
            sub = base[len(g):].strip("-")
            words = [WORD_FIX.get(w, w) for w in sub.split("-") if w]
            t = GROUP_TITLES[g]
            if words:
                s = " ".join(words)
                t += (", " if ":" in t else ": ") + s[0].upper() + s[1:]
            if part:
                t += " (part %s)" % part.group(1)
            return t
    raise Problem("target %s has no known group prefix" % stem)


def origin(lane):
    for pat, label in ORIGIN:
        if re.search(pat, lane):
            return label
    return lane


def render_topic_file(stem, items):
    heads = [it["heading"] for it in items]
    shown = []
    for it in items:
        h = it["heading"]
        if heads.count(h) > 1:
            same_origin = [x for x in items if x["heading"] == h and origin(x["lane"]) == origin(it["lane"])]
            h = "%s (%s)" % (h, it["title"] if len(same_origin) > 1 else origin(it["lane"]))
        shown.append(h)
    out = ["# " + title_for(stem), "", STD_LINE, "", "## Contents", ""]
    out += ["- " + h for h in shown]
    out.append("")
    for it, h in zip(items, shown):
        body = it["out"].split("\n", 1)
        out.append("## " + h + ("\n" + body[1] if len(body) > 1 else ""))
        out.append("")
    return "\n".join(out), shown


def pack(stem, items, render):
    """Split items (in order, never mid-topic) into balanced parts so each file stays under CAP."""
    if len(render(stem, items)[0]) <= CAP:
        return [(stem, items)]
    k = 2
    while k <= len(items):
        sizes = [len(it["out"]) + 200 for it in items]
        total, target = sum(sizes), sum(sizes) / k
        parts, cur, acc = [], [], 0
        for it, sz in zip(items, sizes):
            if cur and acc + sz / 2 > target * (len(parts) + 1) and len(parts) < k - 1:
                parts.append(cur)
                cur = []
            cur.append(it)
            acc += sz
        parts.append(cur)
        named = [("%s-%d" % (stem, i + 1), p) for i, p in enumerate(parts)]
        if all(len(render(n, p)[0]) <= CAP for n, p in named):
            return named
        k += 1
    return [("%s-%d" % (stem, i + 1), [it]) for i, it in enumerate(items)]


def pack_lines(stem, header, lines, cap=CAP):
    """Split a list of text blocks into files named stem, stem-1..; header is a function(part_no)."""
    files, cur = [], []
    for ln in lines:
        if cur and len(header(0)) + sum(len(x) + 1 for x in cur) + len(ln) + 1 > cap - 200:
            files.append(cur)
            cur = []
        cur.append(ln)
    files.append(cur)
    if len(files) == 1:
        return [(stem, header(0) + "\n".join(files[0]))]
    return [("%s-%d" % (stem, i + 1), header(i + 1) + "\n".join(f)) for i, f in enumerate(files)]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------- build
def cmd_build(args):
    audit, out_dir = args.audit, args.out
    corpus = os.path.join(audit, "corpus")
    glyphs = {"map": {}}
    gm = os.path.join(audit, "tools", "glyphmap.json")
    if os.path.isfile(gm):
        glyphs["map"] = json.loads(read(gm))
    topics, gaps = load_topics(audit)
    rows = read_map(args.map)
    tmap = {(r["lane"], r["heading"]): r["target"] for r in rows}
    urls = Urls(audit)
    problems = []

    by_target = {}
    for t in topics:
        tg = tmap.get((t["lane"], t["heading"]))
        if not tg or tg == "UNASSIGNED":
            problems.append("unassigned topic: %s | %s" % (t["lane"], t["heading"]))
            continue
        lines = []
        for ln in t["text"].split("\n"):
            lines.append(urls.line(ln) if ln.startswith("Sources:") else clean(ln, glyphs))
        t["out"] = "\n".join(lines)
        by_target.setdefault(tg, []).append(t)
    keys = {(t["lane"], t["heading"]) for t in topics}
    for r in rows:
        if (r["lane"], r["heading"]) not in keys:
            problems.append("map row matches no topic: %s | %s" % (r["lane"], r["heading"]))

    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".md"):
            os.remove(os.path.join(out_dir, f))

    files = []  # (name, kind, description, headings)
    split_map = {}
    for stem in sorted(by_target):
        for name, items in pack(stem, by_target[stem], render_topic_file):
            text, shown = render_topic_file(name, items)
            write(os.path.join(out_dir, name + ".md"), text)
            origins = []
            for it in items:
                o = origin(it["lane"])
                if o not in origins:
                    origins.append(o)
            files.append((name + ".md", "topic", "%s (%d topics; %s)." % (
                title_for(name), len(items), ", ".join(origins)), shown))
            for it in items:
                split_map[(it["lane"], it["heading"])] = name
    # record the final file (after any part split) in the map
    with open(args.map, "w", encoding="utf-8", newline="\n") as f:
        f.write("lane\theading\ttarget\thow\tfile\n")
        for r in rows:
            f.write("\t".join([r["lane"], r["heading"], r["target"], r["how"],
                               split_map.get((r["lane"], r["heading"]), "") + ".md"]) + "\n")

    files += build_contradictions(audit, corpus, gaps, urls, out_dir, glyphs)
    files += build_api(audit, out_dir, glyphs)
    files += build_doc_index(audit, corpus, out_dir, glyphs)
    files += build_index(out_dir, files)

    for name, *_ in files:
        n = len(read(os.path.join(out_dir, name)))
        if n > CAP:
            problems.append("over cap: %s (%d)" % (name, n))
    kinds = {}
    for _, k, _, _ in files:
        kinds[k] = kinds.get(k, 0) + 1
    print("built %d files in %s: %s" % (len(files), os.path.relpath(out_dir, REPO),
                                         ", ".join("%s=%d" % kv for kv in sorted(kinds.items()))))
    print("topics moved: %d of %d; private-use glyphs replaced: %d" % (
        len(split_map), len(topics), glyphs.get("count", 0)))
    for p in problems:
        print("PROBLEM: " + p)
    return 2 if problems else 0


def build_contradictions(audit, corpus, gaps, urls, out_dir, glyphs):
    lane_sets = {}
    for lane, _ in lanes(audit):
        sets = []
        for h, sec in split_sections(read(os.path.join(audit, "findings", lane + ".md"))):
            for ln in sec.split("\n"):
                if not ln.startswith("Sources:"):
                    continue
                for p in re.split(r"[,;]\s*|\s+", ln[8:].strip()):
                    if not p.endswith((".md", ".txt")):
                        continue
                    if "/print/" in p:
                        lab = (os.path.basename(re.sub(r"\.part\d+\.txt$", ".txt", p))[:-4] + ".pdf", urls.url(p))
                    else:
                        d, root = set_root(corpus, p)
                        lab = (d + " help", root)
                    if lab not in sets:
                        sets.append(lab)
        lane_sets[lane] = sets
    blocks = {}
    for lane, title, sec in gaps:
        area = next(a for a, pat in CONTRA_AREAS if re.search(pat, lane))
        body = clean(sec.split("\n", 1)[1].strip() if "\n" in sec else "", glyphs)
        src = "; ".join("%s (%s)" % (l, u) if u else l for l, u in lane_sets[lane])
        blocks.setdefault(area, []).append("## %s\n\nSource set: %s\n\n%s\n" % (title, src, body))
    out = []
    for area, _ in CONTRA_AREAS:
        if area not in blocks:
            continue

        def header(part, area=area):
            t = "Documentation contradictions and gaps: " + area.replace("-", " ")
            if part:
                t += " (part %d)" % part
            return ("# %s\n\nTungsten TotalAgility 2026.4. The \"Gaps and oddities\" notes of the audit lanes, "
                    "word for word: places where the official pages disagree, are silent or look odd.\n\n" % t)
        for name, text in pack_lines("doc-contradictions-" + area, header, blocks[area]):
            write(os.path.join(out_dir, name + ".md"), text)
            out.append((name + ".md", "contradictions", "Documentation gaps, contradictions and oddities: %s." % area.replace("-", " "), []))
    return out


def build_api(audit, out_dir, glyphs):
    out = []
    t = read(os.path.join(audit, "findings", "sdk-index.md"))
    for h, sec in split_sections(t):
        m = re.match(r"(\w+) \((\d+) methods\)", h)
        if not m:
            continue
        svc = m.group(1)
        doc = re.search(r"(?m)^Doc page: (\S+)", sec)
        rows = []
        for ln in sec.split("\n"):
            if ln.startswith("| `"):
                c = [x.strip() for x in ln.strip().strip("|").split("|")]
                rows.append("| %s | %s | %s |" % (c[0], c[1], c[2]))

        def header(part, svc=svc, n=m.group(2), doc=doc):
            tt = "API index: " + svc + (" (part %d)" % part if part else "")
            return ("# %s\n\nTungsten TotalAgility 2026.4. Generated from the official API documentation: "
                    "method names, parameters and return types only (%s methods).\n\n"
                    "Documentation: %s\n\n| Returns | Method | Parameters |\n|---|---|---|\n"
                    % (tt, n, doc.group(1) if doc else "not stated"))
        for name, text in pack_lines("api-index-" + slug(svc), header, rows):
            write(os.path.join(out_dir, name + ".md"), clean(text, glyphs))
            out.append((name + ".md", "api-index", "%s methods." % svc, []))
    t = read(os.path.join(audit, "findings", "sdk-models-index.md"))
    by_ns = {}
    for ln in t.split("\n"):
        m = re.match(r"- `[^`]+` \[([^\]]+)\]", ln)
        if m:
            by_ns.setdefault(m.group(1), []).append(ln)
    for ns in sorted(by_ns):
        def header(part, ns=ns):
            tt = "API model classes: " + ns + (" (part %d)" % part if part else "")
            return ("# %s\n\nTungsten TotalAgility 2026.4. Generated from the official API documentation. "
                    "One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...\n\n" % tt)
        for name, text in pack_lines("api-models-" + slug(ns), header, by_ns[ns]):
            write(os.path.join(out_dir, name + ".md"), clean(text, glyphs))
            out.append((name + ".md", "api-models", "Model classes, namespace %s." % ns, []))
    # design-time routes note
    note = read(os.path.join(audit, "notes", "api-design-time-surface.md")).split("\n")
    res, in_rest = [], False
    for i, ln in enumerate(note):
        nxt = note[i + 1] if i + 1 < len(note) else ""
        if ln.startswith("## "):
            in_rest = ln.startswith("## REST API as shown")
            if in_rest:
                ln = ln + " " + TENANT_LABEL
        elif (in_rest and ln.strip() and not ln.startswith("|") and not ln.startswith("Request and response")
              and (not nxt.strip() or nxt.startswith(("|", "## ", "- ")))):
            ln = ln + " " + TENANT_LABEL  # end of a paragraph or bullet in the tenant section
        res.append(ln)
    text = "\n".join(res)
    text = text.replace("Swagger page was only read.", "Swagger page was only read. " + TENANT_LABEL, 1)
    write(os.path.join(out_dir, "api-design-time-routes.md"), clean(text, glyphs))
    out.append(("api-design-time-routes.md", "api-routes",
                "What the API and MCP can create at design time, and the REST routes seen on a tenant (labelled as not documented).", []))
    return out


def toc_url(corpus, setdir, rel_md, root):
    p = os.path.join(corpus, setdir, rel_md)
    if os.path.isfile(p):
        with open(p, encoding="utf-8", errors="replace") as f:
            m = re.match(r"<!-- source: (\S+) -->", f.readline())
        if m:
            return m.group(1)
    return root + re.sub(r"\.md$", ".html", rel_md)


def build_doc_index(audit, corpus, out_dir, glyphs):
    out = []
    base = os.path.join(corpus, "2026.4")
    tocs = []
    for dp, dn, fn in os.walk(base):
        dn.sort()
        if "toc.md" in fn:
            tocs.append(os.path.relpath(dp, base))
    for setdir in sorted(tocs):
        t = read(os.path.join(base, setdir, "toc.md"))
        root = re.search(r"(?m)^Source root: (\S+)", t).group(1)
        lines = []
        for ln in t.split("\n"):
            m = re.match(r"^(\s*)- (.*) \(([^()]*\.md)\)$", ln)
            if m:
                lines.append("%s- %s: %s" % (m.group(1), clean(m.group(2), glyphs),
                                             toc_url(base, setdir, m.group(3), root)))

        def header(part, setdir=setdir, root=root):
            tt = "Documentation index: %s help" % setdir + (" (part %d)" % part if part else "")
            return ("# %s\n\nTungsten TotalAgility 2026.4. The official table of contents of this help set, "
                    "each entry with its public page URL. Root: %s\n\n" % (tt, root))
        for name, text in pack_lines("doc-index-" + slug(setdir), header, lines):
            write(os.path.join(out_dir, name + ".md"), text)
            out.append((name + ".md", "doc-index", "%s help contents with URLs." % setdir, []))
    # SDK pages: no table of contents was copied; list the pages from the manifest
    man = read(os.path.join(base, "SDK_Documentation", "manifest.tsv")).splitlines()[1:]
    lines = []
    for r in sorted(man, key=lambda r: r.split("\t")[4].lower() if len(r.split("\t")) > 4 else r):
        c = r.split("\t")
        if len(c) < 5 or c[1] != "200":
            continue
        rel = re.sub(r"\.html$", ".md", c[0])
        u = toc_url(base, "SDK_Documentation", os.path.basename(rel), "")
        if not u.startswith("https://"):
            continue
        lines.append("- %s: %s" % (clean(c[4], glyphs), u))

    def header(part):
        tt = "Documentation index: API (SDK) pages" + (" (part %d)" % part if part else "")
        return ("# %s\n\nTungsten TotalAgility 2026.4. Every copied page of the API documentation, by page title, "
                "with its public URL (no table of contents was copied for this set).\n\n" % tt)
    for name, text in pack_lines("doc-index-sdk-documentation", header, lines):
        write(os.path.join(out_dir, name + ".md"), text)
        out.append((name + ".md", "doc-index", "Every API (SDK) documentation page title with its URL.", []))
    # PDF guides
    man = read(os.path.join(base, "print", "manifest.tsv")).splitlines()
    pdf_lines = ["- %s: %s" % (c.split("\t")[0], c.split("\t")[1]) for c in man if c.strip() and c.split("\t")[1].startswith("https://")]
    only = read(os.path.join(audit, "findings", "index-only-pdfs.md"))
    first = ("# Documentation index: PDF guides\n\nTungsten TotalAgility 2026.4. The %d PDF guides with their public URLs, "
             "followed by the contents lists of the guides that were indexed but not distilled.\n\n## The PDF guides\n\n%s\n"
             % (len(pdf_lines), "\n".join(pdf_lines)))
    secs = only.split("\n## ")
    intro = re.sub(r"^# [^\n]*\n+", "", secs[0]).strip()
    blocks = ["## Guides indexed by contents only\n\n" + intro + "\n"] + ["## " + s.rstrip() + "\n" for s in secs[1:]]

    def header(part):
        if part <= 1:
            return first + "\n"
        return ("# Documentation index: PDF guides (part %d)\n\nTungsten TotalAgility 2026.4. Contents lists of the PDF guides "
                "indexed but not distilled (continued).\n\n" % part)
    for name, text in pack_lines("doc-index-pdf-guides", header, blocks):
        write(os.path.join(out_dir, name + ".md"), clean(text, glyphs))
        out.append((name + ".md", "doc-index", "The PDF guides with URLs, and contents lists of guides not distilled.", []))
    dev = read(os.path.join(audit, "findings", "index-only-device-apis.md"))
    dev = re.sub(r"^# ([^\n]*)", r"# Documentation index: device-client APIs\n\n\1", dev, count=1)
    write(os.path.join(out_dir, "doc-index-device-apis.md"), clean(dev, glyphs))
    out.append(("doc-index-device-apis.md", "doc-index", "Front Office Server device-client APIs indexed by class name only.", []))
    return out


def build_index(out_dir, files):
    kinds_order = ["topic", "contradictions", "api-routes", "api-index", "api-models", "doc-index"]
    topic_files = [f for f in files if f[1] == "topic"]
    # heading lists go to index-topics-<group>.md files, packed under the cap
    blocks = []
    for name, _, desc, heads in topic_files:
        blocks.append("## [%s](%s)\n\n%s\n\n%s\n" % (name, name, desc, "\n".join("- " + h for h in heads)))
    groups = {}
    for b, f in zip(blocks, topic_files):
        g = next((g for g in sorted(GROUP_TITLES, key=len, reverse=True) if f[0].startswith(g + "-") or f[0] == g + ".md"), "other")
        area = "processes-and-forms" if g.startswith(("process", "activities", "variables", "business", "cases", "form")) else \
            "capture-and-td" if g.startswith(("capture", "docai", "studio", "td-")) else \
            "integration-and-api" if g in ("web-services-and-dotnet", "import-sources", "generative-ai-and-knowledge-base",
                                           "mcp-and-oauth", "other-connectors", "api-calling") else "platform-and-practice"
        groups.setdefault(area, []).append(b)
    idx_files = []
    for area in ["processes-and-forms", "capture-and-td", "integration-and-api", "platform-and-practice"]:
        def header(part, area=area):
            tt = "Topic headings: " + area.replace("-", " ") + (" (part %d)" % part if part else "")
            return "# %s\n\nTungsten TotalAgility 2026.4. Every topic file in this area with its topic headings.\n\n" % tt
        for name, text in pack_lines("index-topics-" + area, header, groups.get(area, [])):
            write(os.path.join(out_dir, name + ".md"), text)
            idx_files.append((name + ".md", "index", "Topic headings of the %s topic files." % area.replace("-", " "), []))
    lines = ["# Reference index", "",
             "Tungsten TotalAgility 2026.4. Every file in this folder with one line on what it covers. "
             "The topic headings of each topic file are listed in the index-topics-*.md files; "
             "every topic ends with its official source pages.", ""]
    titles = {"topic": "Topic files (moved word for word from the checked notes)",
              "contradictions": "Documentation contradictions and gaps",
              "api-routes": "API design-time routes", "api-index": "API index (per service)",
              "api-models": "API model classes (per namespace)", "doc-index": "Documentation page indexes",
              "index": "Topic heading lists"}
    for k in kinds_order + ["index"]:
        sel = [f for f in files + idx_files if f[1] == k]
        if not sel:
            continue
        lines += ["## " + titles[k], ""]
        for name, _, desc, _ in sorted(sel):
            lines.append("- [%s](%s): %s" % (name, name, desc))
        lines.append("")
    write(os.path.join(out_dir, "INDEX.md"), "\n".join(lines))
    return idx_files + [("INDEX.md", "index", "This index.", [])]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["map", "build", "all"])
    ap.add_argument("--audit", default=os.environ.get("TA_AUDIT"), help="audit folder (or env TA_AUDIT)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="references folder to write")
    ap.add_argument("--map", default=DEFAULT_MAP, help="mapping TSV (lane, heading, target, how, file)")
    args = ap.parse_args()
    if not args.audit or not os.path.isdir(os.path.join(args.audit, "findings")):
        print("error: --audit must point at the audit folder (with findings/)", file=sys.stderr)
        return 1
    try:
        rc = 0
        if args.command in ("map", "all"):
            rc = cmd_map(args)
            if rc:
                return rc
        if args.command in ("build", "all"):
            rc = cmd_build(args)
        return rc
    except Problem as e:
        print("error: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
