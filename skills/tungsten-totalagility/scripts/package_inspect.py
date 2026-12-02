#!/usr/bin/env python3
"""package_inspect.py - list what is inside an exported TotalAgility package or item ZIP.

Standard library only; runs on Windows, macOS and Linux. The command may be called
python, python3 or py on your machine.

  python package_inspect.py export.zip
  python package_inspect.py export.zip --json

The ZIP layout of a TotalAgility export is not documented (the docs name only some folders,
such as Images and Assets, and say part of the data is proprietary and encrypted). So this
tool assumes nothing: for every entry it shows the name, size, compressed size, a kind
guessed from the file extension, and for XML entries the root element and the first few
top-level child element names.

Safety: entries are read in place from the archive; nothing is ever extracted to disk.
An archive with an unsafe entry name (.. parts, an absolute path, a drive letter, a
backslash) is refused as a whole and nothing is inspected.

Exit codes: 0 listed, 1 refused (unsafe entry names) or not a readable ZIP, 2 usage error.
"""
import argparse
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import PurePosixPath

KINDS = {
    ".xml": "xml", ".xpdl": "xml", ".config": "xml", ".xsd": "xml", ".resx": "xml",
    ".json": "json", ".txt": "text", ".csv": "text", ".md": "text", ".log": "text",
    ".js": "script", ".css": "stylesheet", ".html": "html", ".htm": "html", ".cs": "source",
    ".vb": "source", ".dll": "assembly", ".exe": "program", ".zip": "zip",
    ".png": "image", ".jpg": "image", ".jpeg": "image", ".gif": "image", ".bmp": "image",
    ".tif": "image", ".tiff": "image", ".svg": "image", ".ico": "image",
    ".pdf": "pdf", ".docx": "office", ".xlsx": "office", ".pptx": "office", ".dotx": "office",
    ".bin": "binary", ".dat": "binary",
}
MAX_XML_BYTES = 50 * 1024 * 1024
MAX_CHILDREN = 8


def unsafe_reason(name):
    """Return why an entry name is unsafe, or None."""
    if "\\" in name:
        return "backslash in name"
    if name.startswith("/"):
        return "absolute path"
    if re.match(r"^[A-Za-z]:", name):
        return "drive letter"
    if ".." in PurePosixPath(name).parts:
        return "parent folder (..) part"
    if "\x00" in name:
        return "NUL character"
    return None


def guess_kind(name):
    if name.endswith("/"):
        return "folder"
    suffix = PurePosixPath(name).suffix.lower()
    return KINDS.get(suffix, "unknown" if suffix else "no extension")


def local(tag):
    return tag.split("}", 1)[1] if isinstance(tag, str) and tag.startswith("{") else tag


def xml_outline(archive, info):
    """Root element and first top-level child names, read in place. Returns a dict."""
    if info.file_size > MAX_XML_BYTES:
        return {"note": "XML not parsed: larger than %d bytes" % MAX_XML_BYTES}
    root, children, depth = None, [], 0
    try:
        with archive.open(info) as handle:
            for event, element in ET.iterparse(handle, events=("start", "end")):
                if event == "start":
                    depth += 1
                    if depth == 1:
                        root = local(element.tag)
                    elif depth == 2 and local(element.tag) not in children:
                        children.append(local(element.tag))
                        if len(children) >= MAX_CHILDREN:
                            break
                else:
                    depth -= 1
                    if depth >= 2:
                        element.clear()
    except ET.ParseError as error:
        return {"root": root, "children": children,
                "note": "not well-formed XML (%s); may be encrypted" % error}
    except (zipfile.BadZipFile, RuntimeError, NotImplementedError) as error:
        return {"note": "cannot read entry: %s" % error}
    return {"root": root, "children": children}


def inspect(path):
    """Return (entries, refused). refused is a list of (name, reason)."""
    with zipfile.ZipFile(str(path)) as archive:
        infos = archive.infolist()
        refused = [(i.filename, unsafe_reason(i.filename)) for i in infos if unsafe_reason(i.filename)]
        if refused:
            return [], refused
        entries = []
        for info in infos:
            row = {"name": info.filename, "size": info.file_size, "compressed": info.compress_size,
                   "kind": guess_kind(info.filename), "encrypted": bool(info.flag_bits & 0x1)}
            if row["kind"] == "xml" and not row["encrypted"]:
                row.update(xml_outline(archive, info))
            entries.append(row)
        return entries, []


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="package_inspect.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("zip", help="exported package or item ZIP")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args(argv)
    try:
        entries, refused = inspect(args.zip)
    except (OSError, zipfile.BadZipFile) as error:
        print("package_inspect: cannot read %s as a ZIP: %s" % (args.zip, error), file=sys.stderr)
        return 1
    if refused:
        for name, reason in refused:
            print("package_inspect: REFUSED entry %r: %s" % (name, reason), file=sys.stderr)
        print("package_inspect: the archive has unsafe entry names; nothing was inspected.", file=sys.stderr)
        if args.json:
            print(json.dumps({"refused": [{"name": n, "reason": r} for n, r in refused]}, indent=2))
        return 1
    if args.json:
        print(json.dumps({"file": str(args.zip), "entries": entries}, indent=2, ensure_ascii=False))
        return 0
    kinds = {}
    for row in entries:
        kinds[row["kind"]] = kinds.get(row["kind"], 0) + 1
        extra = ""
        if row.get("root"):
            extra = "<%s> %s" % (row["root"], ", ".join(row.get("children") or []))
        elif row.get("note"):
            extra = row["note"]
        if row["encrypted"]:
            extra = ("encrypted " + extra).strip()
        print("%10d  %-12s %s%s" % (row["size"], row["kind"], row["name"], ("  :: " + extra) if extra else ""))
    print("%d entr%s, %d bytes uncompressed. Kinds: %s" % (
        len(entries), "y" if len(entries) == 1 else "ies", sum(r["size"] for r in entries),
        ", ".join("%s=%d" % kv for kv in sorted(kinds.items()))))
    print("Layout is not documented: kinds are guessed from extensions only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
