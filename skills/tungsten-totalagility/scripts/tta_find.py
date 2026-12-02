#!/usr/bin/env python3
"""tta_find.py - search the skill's reference files for a term.

Standard library only; runs on Windows, macOS and Linux. The command may be called
python, python3 or py on your machine.

  python tta_find.py ImportXpdl
  python tta_find.py "test plan" --prefix api- --limit 20
  python tta_find.py "Release(Process)?" --regex --case
  python tta_find.py locator --word

Searches every .md file under the skill's references/ folder (found next to this script's
folder, so the skill works wherever it was copied or unzipped). Each hit is printed as
    <file> :: <topic heading> :: <matching line>
where the topic heading is the nearest markdown heading above the line. The last line
gives the count.

Exit codes: 0 found, 1 nothing found, 2 usage error (bad regex, no references folder).
"""
import argparse
import re
import sys
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "references"
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def build_pattern(term, regex=False, word=False, case=False):
    source = term if regex else re.escape(term)
    if word:
        source = r"\b(?:%s)\b" % source
    return re.compile(source, 0 if case else re.IGNORECASE)


def search(root, pattern, prefix=None, limit=None):
    """Yield (relative file, heading, line) for every matching line."""
    root = Path(root)
    count = 0
    for path in sorted(root.rglob("*.md")):
        if prefix and not path.name.lower().startswith(prefix.lower()):
            continue
        heading = "(no heading)"
        with open(str(path), encoding="utf-8", errors="replace") as handle:
            for line in handle:
                line = line.rstrip("\r\n")
                match = HEADING.match(line)
                if match:
                    heading = match.group(2)
                if pattern.search(line):
                    yield path.relative_to(root).as_posix(), heading, line.strip()
                    count += 1
                    if limit and count >= limit:
                        return


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="tta_find.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("term", help="text to find (a regular expression with --regex)")
    ap.add_argument("-w", "--word", action="store_true", help="whole words only")
    ap.add_argument("-c", "--case", action="store_true", help="case-sensitive")
    ap.add_argument("-r", "--regex", action="store_true", help="treat the term as a regular expression")
    ap.add_argument("-p", "--prefix", help="only files whose name starts with this prefix, e.g. api-")
    ap.add_argument("-n", "--limit", type=int, help="stop after this many hits")
    ap.add_argument("--root", help="folder to search (default: the skill's references/ folder)")
    args = ap.parse_args(argv)
    root = Path(args.root) if args.root else DEFAULT_ROOT
    if not root.is_dir():
        print("tta_find: no references folder at %s" % root, file=sys.stderr)
        return 2
    try:
        pattern = build_pattern(args.term, args.regex, args.word, args.case)
    except re.error as error:
        print("tta_find: bad regular expression: %s" % error, file=sys.stderr)
        return 2
    hits = 0
    for rel, heading, line in search(root, pattern, args.prefix, args.limit):
        print("%s :: %s :: %s" % (rel, heading, line))
        hits += 1
    print("%d match(es)." % hits)
    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main())
