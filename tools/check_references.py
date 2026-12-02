#!/usr/bin/env python3
"""Check skills/tungsten-totalagility/references/ (maintainer tool).

Always checked, for every file in the references folder:
  - file names: lowercase letters, digits, hyphens and dots, ending `.md`, at most 60
    characters, no two names that differ only by case (INDEX.md is the one allowed
    upper-case name); every path inside the skill folder at most 100 characters;
    no sub-folders under references/;
  - UTF-8, LF line endings only, no private-use Unicode characters;
  - size at most 40,000 characters (any exception is listed);
  - forbidden strings (tenant and personal names, tenant build numbers, local paths);
  - links: every Markdown link target is either an https URL or the plain name of another
    file in references/ (no tools/, audit or absolute paths);
  - topic files (files with a `## Contents` section): every topic has a `Sources:` line with
    at least one https URL on the official documentation site; with --audit every URL must be
    the source URL of a copied page (corpus) or a known PDF URL;
  - INDEX.md lists every file.
With --audit AUDIT also: every topic body (the text between its heading and its Sources
line) occurs word for word in the lane file it came from (after the build's two mechanical
substitutions), and every topic of every lane landed in exactly one file.

Usage: check_references.py [--refs DIR] [--map TSV] [--audit AUDIT]
Exit codes: 0 clean, 1 usage error, 2 problems found.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SKILL = os.path.join(REPO, "skills", "tungsten-totalagility")
CAP = 40000
PDF_BASE = "https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9.-]*\.md$")
ALLOWED_UPPER = {"INDEX.md"}
# (pattern, case-insensitive?)
# The literal strings are assembled from pieces so this file does not itself contain them.
FORBIDDEN = [("rabo" + "bank", True), ("tta" + "eu", True), ("tungsten" + "cloud", True),
             ("example_" + "dar" + "yl", True), ("dar" + "yl", True), (r"2026\.3\.2\.\d+", False),
             ("/" + "Users/", False)]
SUBSTITUTIONS = [("tungsten" + "cloud", "[cloud-domain]")]  # split so this file holds no forbidden string
PUA_RE = re.compile("[-\U000f0000-\U000ffffd\U00100000-\U0010fffd]")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
URL_RE = re.compile(r"https://[^\s,;)]+")


# Reference files that were written from the other references instead of being moved word
# for word from a lane note. They keep the Sources and size checks but have no provenance.
WRITTEN_PREFIXES = ("cloud-and-deployment-limits-",)
written_sections = [0]

def transform(text):
    for a, b in SUBSTITUTIONS:
        text = text.replace(a, b)
    return PUA_RE.sub("[icon]", text)


def topics_of(text):
    """[(heading, body_without_heading_and_sources, [sources lines])] for '## ' sections."""
    out = []
    for p in re.split(r"(?m)^(?=## )", text):
        if not p.startswith("## "):
            continue
        lines = p.rstrip().split("\n")
        head = lines[0][3:].strip()
        src = [l for l in lines[1:] if l.startswith("Sources:")]
        body = "\n".join(l for l in lines[1:] if not l.startswith("Sources:")).strip()
        out.append((head, body, src))
    return out


def text_topic(text, head):
    """The text of one '## head' topic without its heading line (Sources lines kept)."""
    for p in re.split(r"(?m)^(?=## )", text):
        if p.startswith("## ") and p.split("\n", 1)[0][3:].strip() == head:
            return p.split("\n", 1)[1] if "\n" in p else ""
    return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refs", default=os.path.join(SKILL, "references"))
    ap.add_argument("--skill", default=SKILL, help="skill folder for the path-length rule")
    ap.add_argument("--map", default=os.path.join(HERE, "reference-map.tsv"))
    ap.add_argument("--audit", help="audit folder: enables URL lookup in the corpus and the word-for-word checks")
    ap.add_argument("--max-report", type=int, default=30)
    args = ap.parse_args()
    if not os.path.isdir(args.refs):
        print("error: no references folder at %s" % args.refs, file=sys.stderr)
        return 1
    if args.audit and not os.path.isdir(os.path.join(args.audit, "findings")):
        print("error: --audit must point at the audit folder", file=sys.stderr)
        return 1
    problems = []

    def bad(msg):
        problems.append(msg)

    # ---- folder layout, names, path lengths
    entries = sorted(os.listdir(args.refs))
    names = []
    for e in entries:
        full = os.path.join(args.refs, e)
        if os.path.isdir(full):
            bad("sub-folder under references/: %s" % e)
            continue
        names.append(e)
        if not (NAME_RE.match(e) or e in ALLOWED_UPPER):
            bad("file name not lowercase letters/digits/hyphens/dots ending .md: %s" % e)
        if len(e) > 60:
            bad("file name longer than 60 characters: %s" % e)
    lower = {}
    for e in names:
        lower.setdefault(e.lower(), []).append(e)
    for k, v in lower.items():
        if len(v) > 1:
            bad("names differ only by case: %s" % ", ".join(v))
    for dp, dn, fn in os.walk(args.skill):
        for f in fn + dn:
            rel = os.path.relpath(os.path.join(dp, f), args.skill).replace(os.sep, "/")
            if len(rel) > 100:
                bad("path longer than 100 characters inside the skill: %s" % rel)

    # ---- known URLs
    known = set()
    if args.audit:
        corpus = os.path.join(args.audit, "corpus")
        for dp, dn, fn in os.walk(corpus):
            for f in fn:
                if f.endswith(".md") and f != "toc.md":
                    with open(os.path.join(dp, f), encoding="utf-8", errors="replace") as fh:
                        m = re.match(r"<!-- source: (\S+) -->", fh.readline())
                    if m:
                        known.add(m.group(1))
                if f.endswith(".txt") and "print" in dp:
                    known.add(PDF_BASE + re.sub(r"(\.part\d+)?\.txt$", ".pdf", f))

    # ---- per-file checks
    texts, exceptions = {}, []
    n_topics = 0
    for e in names:
        path = os.path.join(args.refs, e)
        raw = open(path, "rb").read()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            bad("%s: not UTF-8" % e)
            continue
        texts[e] = text
        if b"\r" in raw:
            bad("%s: CR characters (line endings must be LF)" % e)
        n_pua = len(PUA_RE.findall(text))
        if n_pua:
            bad("%s: %d private-use Unicode characters" % (e, n_pua))
        if len(text) > CAP:
            exceptions.append("%s (%d)" % (e, len(text)))
            bad("%s: %d characters, over the %d cap" % (e, len(text), CAP))
        for pat, nocase in FORBIDDEN:
            m = re.search(pat, text, re.I if nocase else 0)
            if m:
                bad("%s: forbidden string %r" % (e, m.group(0)))
        for tgt in LINK_RE.findall(text):
            if tgt.startswith("https://"):
                continue
            if tgt.startswith("#"):
                continue
            if "/" in tgt or "\\" in tgt or tgt not in names:
                bad("%s: link target is not a sibling reference file: %s" % (e, tgt))
        if re.search(r"(?m)^## Contents$", text):
            for head, body, src in topics_of(text):
                if head == "Contents":
                    continue
                n_topics += 1
                urls = [u for s in src for u in URL_RE.findall(s)]
                if not urls:
                    bad("%s: topic without a Sources line with an https URL: %s" % (e, head))
                for u in urls:
                    if not args.audit:
                        if not u.startswith("https://docshield.tungstenautomation.com/"):
                            bad("%s: source URL outside the official documentation site: %s" % (e, u))
                    elif u not in known:
                        bad("%s: source URL not known from the corpus or PDF list: %s" % (e, u))
    idx = texts.get("INDEX.md", "")
    if not idx:
        bad("INDEX.md missing")
    for e in names:
        if e != "INDEX.md" and "](%s)" % e not in idx:
            bad("INDEX.md does not list %s" % e)

    # ---- word-for-word and exactly-once checks
    n_lane = 0
    if args.audit:
        rows = []
        with open(args.map, encoding="utf-8") as fh:
            for line in fh.read().splitlines()[1:]:
                c = line.split("\t")
                if len(c) >= 5:
                    rows.append({"lane": c[0], "heading": c[1], "file": c[4]})
        lane_files = {}
        lane_topics = []
        with open(os.path.join(args.audit, "lanes", "lanes.tsv"), encoding="utf-8") as fh:
            lane_ids = [l.split("\t")[0] for l in fh.read().splitlines()[1:] if l.strip()]
        for lane in lane_ids:
            with open(os.path.join(args.audit, "findings", lane + ".md"), encoding="utf-8") as fh:
                t = transform(fh.read())
            lane_files[lane] = t
            for head, body, src in topics_of(t):
                if head.startswith("Coverage") or head.startswith("Gaps"):
                    continue
                lane_topics.append((lane, head, body))
        n_lane = len(lane_topics)
        # reference topics indexed by body
        ref_bodies = {}
        ref_by_file = {}
        for e, text in texts.items():
            if not re.search(r"(?m)^## Contents$", text):
                continue
            for head, body, src in topics_of(text):
                if head == "Contents":
                    continue
                ref_bodies.setdefault(body, []).append((e, head))
                ref_by_file.setdefault(e, []).append((head, body))
        for lane, head, body in lane_topics:
            hits = ref_bodies.get(body, [])
            hits = [h for h in hits if h[1] == head or h[1].startswith(head + " (")]
            if len(hits) != 1:
                bad("lane topic landed in %d files (expected 1): %s | %s" % (len(hits), lane, head))
        prov = {}
        for r in rows:
            prov.setdefault(r["file"], []).append(r)
        for e, items in ref_by_file.items():
            if e.startswith(WRITTEN_PREFIXES):
                # written from the other references, not moved from a lane: no word-for-word check
                written_sections[0] += len(items)
                continue
            cands = prov.get(e, [])
            for head, body in items:
                lanes = [r["lane"] for r in cands if head == r["heading"] or head.startswith(r["heading"] + " (")]
                if not lanes:
                    bad("%s: topic has no provenance row in the map: %s" % (e, head))
                    continue
                segs = [x.strip() for x in re.split(r"(?m)^Sources:.*$", text_topic(texts[e], head)) if x.strip()]
                if not any(all(sg in lane_files[l] for sg in segs) for l in lanes):
                    bad("%s: topic body not found word for word in its lane file: %s" % (e, head))
        if len(rows) != n_lane:
            bad("map has %d rows, lanes have %d topics" % (len(rows), n_lane))

    for p in problems[:args.max_report]:
        print("PROBLEM: " + p)
    if len(problems) > args.max_report:
        print("... %d more problems" % (len(problems) - args.max_report))
    print("Cap exceptions: %s" % (", ".join(exceptions) if exceptions else "none"))
    print("check_references: files=%d topic_files_topics=%d lane_topics=%s problems=%d" % (
        len(names), n_topics, n_lane if args.audit else "not checked (no --audit)", len(problems)))
    return 2 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
