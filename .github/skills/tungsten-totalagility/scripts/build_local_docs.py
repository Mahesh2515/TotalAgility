#!/usr/bin/env python3
"""build_local_docs.py - build a local text copy of the public TotalAgility documentation
and a full API reference from it, on your own machine.

Standard library only; runs on Windows, macOS and Linux. The command may be called
python, python3 or py on your machine.

  python build_local_docs.py copy --out docs-local                 all help sets, 2026.4
  python build_local_docs.py copy --out docs-local --set SDK_Documentation
  python build_local_docs.py copy --out docs-local --with-pdfs     also the PDF guides (needs pdftotext)
  python build_local_docs.py api-index --out docs-local            API index, per-service files, models
  python build_local_docs.py status --out docs-local               what is there, what is missing

COPYRIGHT: the copied text is Tungsten Automation's. It is for your personal reading on
your own machine, not for redistribution. Do not commit it to a repository or share it.

What `copy` does: plain GET requests at a polite rate (a short pause per page, a few
workers), restricted to one documentation root per help set. Raw HTML is not kept; each
page becomes a .md file with its source URL and title in a header, plus a toc.md and a
manifest.tsv per set. The manifest records, per page, the kept ratio: visible characters
kept divided by visible characters in the page's main content, so a low ratio flags a page
whose text was not fully copied. Topic pages nest <article> elements; the copy keeps
everything from the first opening to the last closing <article>. Icon-font glyphs are
rewritten as (icon: <name>) using glyphmap.json next to this script. A set whose
manifest exists is complete and is skipped on the next run, so `copy` can be resumed.

The PDF guides need the external program pdftotext (from poppler). If it is not
installed, the PDF step is skipped with a clear message; everything else still works.

Defaults are the documented 2026.4 values: --docs-base
https://docshield.tungstenautomation.com/TotalAgility/en_US and --version-folder
2026.4-h0tqjseu7p (--label 2026.4). For another version, pass its folder name from the
docs site's address bar and a new label.

Exit codes: 0 ok, 1 usage or fatal error, 2 finished but incomplete (failed pages,
skipped PDFs, a service page that could not be parsed, or status found gaps).
"""
import argparse
import concurrent.futures as cf
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_DOCS_BASE = "https://docshield.tungstenautomation.com/TotalAgility/en_US"
DEFAULT_VERSION_FOLDER = "2026.4-h0tqjseu7p"
DEFAULT_LABEL = "2026.4"
NOTICE = ("Copied from Tungsten Automation's public documentation for personal reading; "
          "not for redistribution.")
UA = "Mozilla/5.0 docs-reader/1.0 (local reading copy)"

# Help sets of the 2026.4 documentation (paths under <docs-base>/<version-folder>/help/).
DOC_SETS = [
    "AdvancedStudio", "CaptureClient/DocumentReviewActivity", "CaptureClient/ScanActivity",
    "CaptureClient/ScanCreateNewJobForm", "CaptureClient/ValidationActivity",
    "CaptureClient/VerificationActivity", "Devices", "DocumentConverter", "ExportConnector", "LW",
    "MessageConnector", "RW", "ReleaseNotes", "RepositoryBrowser", "SDK_Documentation",
    "ScriptDocumentation", "TenantManagementSystem", "TotalAgilityStudio", "TransformationDesigner",
    "Transformation_Converter", "TutorialCaptureStarterPack", "TutorialCaseManagement",
    "TutorialDataObjects", "TutorialFederatedSecurity", "TutorialOnlineLearning", "TutorialQuickWorkflow",
    "WebCaptureControl", "Workspace", "XDocBrowser",
]
SDK_SEEDS = ["index.html", "annotated.html", "concepts.html", "examples.html", "pages.html"]
# PDF guides of the 2026.4 documentation (under <docs-base>/<version-folder>/print/).
PDFS = [
    "TungstenTotalAgilityAdministratorsGuide_EN.pdf", "TungstenTotalAgilityArchitectureGuide_EN.pdf",
    "TungstenTotalAgilityBestPracticesGuide_EN.pdf", "TungstenTotalAgilityConfigurationUtilityGuide_EN.pdf",
    "TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf", "TungstenTotalAgilityFeaturesGuide_EN.pdf",
    "TungstenTotalAgilityInstallationGuide_EN.pdf",
    "TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf",
    "TungstenTotalAgilityOnPremiseMultiTenantInstallationGuide_EN.pdf",
    "TungstenTotalAgilityPrerequisitesGuide_EN.pdf", "TungstenTotalAgilityReportingTables_EN.pdf",
    "TungstenTotalAgilityReportingViews_EN.pdf", "TungstenTotalAgilityTables_EN.pdf",
    "TungstenTotalAgilityTechnicalSpecifications_EN.pdf",
    "TungstenTotalAgilityTenantManagementSystemInstallationGuide_EN.pdf",
]

SKIP_TAGS = {"script", "style", "nav", "button", "svg", "noscript"}
BLOCK_TAGS = {"p", "div", "section", "article", "ul", "ol", "dl", "table", "tr", "blockquote",
              "h1", "h2", "h3", "h4", "h5", "h6", "pre", "li", "dt", "dd", "br", "hr",
              "thead", "tbody", "figure", "figcaption"}
VOID_TAGS = {"br", "hr", "img", "input", "meta", "link", "area", "base", "col", "embed", "source", "wbr"}
GLYPH = re.compile("(?:\\(icon: unnamed\\))?([-])")


def configure_streams():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


def log(message):
    print(message, file=sys.stderr, flush=True)


# ---------------------------------------------------------------- fetch and convert

def fetch(url, timeout=40, tries=3):
    """Return (status, bytes). Never raises for HTTP errors."""
    last = (0, b"")
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                if r.headers.get("Content-Encoding", "") == "gzip":
                    data = gzip.decompress(data)
                return r.status, data
        except urllib.error.HTTPError as e:
            last = (e.code, b"")
            if e.code in (403, 404, 410):
                return last
        except Exception:
            last = (0, b"")
        time.sleep(1.5 * (attempt + 1))
    return last


class TextExtractor(HTMLParser):
    """Convert an HTML fragment to compact markdown-like text."""

    def __init__(self, base_url, root_url, keep_image_names=False):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.base_url, self.root_url = base_url, root_url
        self.keep_image_names = keep_image_names
        self.out, self.skip, self.pre = [], 0, 0
        self.lists, self.href, self.links = [], None, []
        self.cell_open = False

    def _nl(self, n=1):
        tail = "".join(self.out[-3:])
        have = len(tail) - len(tail.rstrip("\n"))
        if self.out and have < n:
            self.out.append("\n" * (n - have))

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS and tag not in VOID_TAGS:
            self.skip += 1
            return
        if self.skip:
            return
        a = dict(attrs)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._nl(2)
            self.out.append("#" * int(tag[1]) + " ")
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
            self._nl(1)
        elif tag == "li":
            self._nl(1)
            indent = "  " * max(0, len(self.lists) - 1)
            if self.lists and self.lists[-1][0] == "ol":
                self.lists[-1][1] += 1
                self.out.append("%s%d. " % (indent, self.lists[-1][1]))
            else:
                self.out.append(indent + "- ")
        elif tag == "pre":
            self._nl(1)
            self.out.append("```\n")
            self.pre += 1
        elif tag == "tr":
            self._nl(1)
            self.out.append("| ")
        elif tag in ("td", "th"):
            self.cell_open = True
        elif tag == "br":
            self.out.append("\n" if not self.cell_open else " ")
        elif tag == "dt":
            self._nl(1)
            self.out.append("**")
        elif tag == "dd":
            self._nl(1)
            self.out.append("  : ")
        elif tag == "a" and a.get("href"):
            self.href = a["href"]
            self.out.append("[")
        elif tag == "img":
            alt = (a.get("alt") or a.get("title") or "").strip()
            if not alt and self.keep_image_names:
                src = (a.get("src") or "").split("?")[0].split("#")[0]
                alt = "file " + os.path.basename(src) if src else ""
            if alt:
                self.out.append("(image: %s)" % alt)
        elif tag in ("code", "samp", "kbd") and not self.pre:
            self.out.append("`")
        elif tag in ("b", "strong"):
            self.out.append("**")
        elif tag in ("span", "i") and self.keep_image_names and "icon" in (a.get("class") or ""):
            names = [c for c in (a.get("class") or "").split() if c not in ("icon", "icon-colored", "img-inline")]
            label = " ".join(n[5:] if n.startswith("icon-") else n for n in names)
            self.out.append("(icon: %s)" % (label or "unnamed"))
        elif tag in BLOCK_TAGS and not self.cell_open:
            self._nl(1)

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and tag not in VOID_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._nl(2)
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self._nl(1)
        elif tag == "pre":
            self.pre = max(0, self.pre - 1)
            self._nl(1)
            self.out.append("```\n")
        elif tag in ("td", "th"):
            self.cell_open = False
            self.out.append(" | ")
        elif tag == "tr":
            self._nl(1)
        elif tag == "dt":
            self.out.append("**")
        elif tag == "a" and self.href is not None:
            target = urllib.parse.urljoin(self.base_url, self.href)
            clean = target.split("#")[0].split("?")[0]
            if clean.startswith(self.root_url):
                self.links.append(clean)
                shown = clean[len(self.root_url):]
            else:
                shown = clean
            self.out.append("](%s)" % shown)
            self.href = None
        elif tag in ("code", "samp", "kbd") and not self.pre:
            self.out.append("`")
        elif tag in ("b", "strong"):
            self.out.append("**")
        elif tag in ("p", "div", "section", "table", "blockquote", "dl", "dd") and not self.cell_open:
            self._nl(1)

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre:
            self.out.append(data)
        else:
            text = re.sub(r"\s+", " ", data)
            if text.strip() or (self.out and not self.out[-1].endswith(("\n", " "))):
                self.out.append(text)

    def text(self):
        s = "".join(self.out)
        s = re.sub(r"\[\s*\]\([^)]*\)", "", s)
        s = re.sub(r"[ \t]+\n", "\n", s)
        s = re.sub(r"\n{3,}", "\n\n", s)
        s = re.sub(r"\*\*\s*\*\*", "", s)
        return s.strip() + "\n"


def slice_main(html):
    """Main content of a help page: from the FIRST <article to the LAST </article>.

    Topic pages nest <article> elements (one per sub-topic); a non-greedy match would stop
    at the first nested sub-topic and silently drop the rest of the page.
    """
    a, b = html.find("<article"), html.rfind("</article>")
    if a != -1 and b > a:
        return html[a:b + len("</article>")]
    for pat in (r'<div class="header">.*?(?=<!-- start footer part -->|<hr class="footer"|</body>)',
                r'<div class="contents">.*?(?=<!-- start footer part -->|<hr class="footer"|</body>)',
                r"<main\b.*</main>", r"<body\b.*</body>"):
        m = re.search(pat, html, re.S | re.I)
        if m:
            return m.group(0)
    return html


def plain_len(fragment):
    """Length of the visible text of an HTML fragment, measured without the parser."""
    t = re.sub(r"(?is)<(script|style|nav|button|svg|noscript)\b.*?</\1>", " ", fragment)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = re.sub(r"&[a-zA-Z#0-9]+;", "x", t)
    return len(re.sub(r"\s+", "", t))


def kept_ratio(text, fragment):
    kept = len(re.sub(r"\s+", "", re.sub(r"\]\([^)]*\)", "", text)))
    whole = plain_len(fragment)
    return round(kept / whole, 3) if whole else 1.0


def html_to_text(html, url="", root_url="", keep_image_names=False):
    """Return (text, links, kept ratio) for one help page."""
    fragment = slice_main(html)
    ex = TextExtractor(url, root_url, keep_image_names=keep_image_names)
    ex.feed(fragment)
    ex.close()
    text = ex.text()
    return text, ex.links, kept_ratio(text, fragment)


def page_title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def toc_tree(html, base_url, root_url):
    m = re.search(r'<nav role="toc">(.*?)</nav>', html, re.S)
    if not m:
        return []
    rows, depth = [], 0
    for tok in re.finditer(r"<(/?)(ul|a)\b([^>]*)>([^<]*)", m.group(1)):
        closing, tag, attrs, text = tok.groups()
        if tag == "ul":
            depth += -1 if closing else 1
        elif tag == "a" and not closing:
            h = re.search(r'href="([^"]+)"', attrs)
            if h:
                target = urllib.parse.urljoin(base_url, h.group(1)).split("#")[0].split("?")[0]
                rel = target[len(root_url):] if target.startswith(root_url) else target
                rows.append((max(0, depth - 1), re.sub(r"\s+", " ", text).strip(), rel))
    return rows


def name_glyphs(folder, glyph_map):
    """Rewrite private-use icon glyphs in every .md under folder as (icon: name)."""
    counts = {"files": 0, "named": 0, "unknown": 0}

    def sub(m):
        cp = "%04x" % ord(m.group(1))
        names = glyph_map.get(cp)
        if names:
            counts["named"] += 1
            return "(icon: %s)" % names[0]
        counts["unknown"] += 1
        return "(icon: unknown glyph U+%s)" % cp.upper()

    for path in Path(folder).rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        new = GLYPH.sub(sub, text)
        if new != text:
            counts["files"] += 1
            path.write_text(new, encoding="utf-8")
    return counts


def load_glyph_map(path=None):
    path = Path(path) if path else HERE / "glyphmap.json"
    if not path.exists():
        log("glyph map not found at %s: icons stay as raw glyphs" % path)
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- copy

def crawl(root_url, out_dir, seeds, workers, max_pages, keep_image_names):
    if not root_url.endswith("/"):
        root_url += "/"
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    seen, queue, lock = set(), [], threading.Lock()
    manifest, failed = [], []

    def norm(u):
        u = u.split("#")[0].split("?")[0]
        if not u.startswith(root_url) or not re.search(r"\.html?$", u, re.I):
            return None
        if u.endswith("-members.html"):
            return None
        return u

    def add(u):
        u = norm(u)
        if u and u not in seen and len(seen) < max_pages:
            seen.add(u)
            queue.append(u)

    for s in seeds:
        url = urllib.parse.urljoin(root_url, s)
        st, data = fetch(url)
        html = data.decode("utf-8", "replace")
        m = re.search(r'var firstTopic = "([^"]+)"', html)
        if m:
            url = urllib.parse.urljoin(url, m.group(1))
            st, data = fetch(url)
            html = data.decode("utf-8", "replace")
        if st != 200:
            log("seed failed %s HTTP %s" % (url, st))
            continue
        rows = toc_tree(html, url, root_url)
        if rows:
            with open(str(out_dir / "toc.md"), "w", encoding="utf-8") as f:
                f.write("# Table of contents\n\n<!-- %s -->\nSource root: %s\n\n" % (NOTICE, root_url))
                for depth, title, rel in rows:
                    f.write("%s- %s (%s)\n" % ("  " * depth, title, re.sub(r"\.html?$", ".md", rel)))
            for _, _, rel in rows:
                add(urllib.parse.urljoin(root_url, rel))
        add(url)
        for h in re.findall(r'href="([^"]+)"', html):
            add(urllib.parse.urljoin(url, h))

    def work(url):
        st, data = fetch(url)
        time.sleep(0.12)
        if st != 200:
            return url, st, 0, 0, "", [], "0"
        html = data.decode("utf-8", "replace")
        try:
            text, links, ratio = html_to_text(html, url, root_url, keep_image_names)
        except Exception as e:  # keep going on malformed pages
            return url, -1, len(data), 0, "parse error: %s" % e, [], "0"
        title = page_title(html)
        articles = len(re.findall(r"<article\b", html))
        rel = url[len(root_url):]
        dest = out_dir / re.sub(r"\.html?$", ".md", rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(str(dest), "w", encoding="utf-8") as f:
            f.write("<!-- source: %s -->\n<!-- title: %s -->\n<!-- %s -->\n\n%s" % (url, title, NOTICE, text))
        return url, st, len(data), len(text), title, links, "%s|articles=%d" % (ratio, articles)

    done = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        pending = set()
        while queue or pending:
            while queue and len(pending) < workers * 2:
                pending.add(pool.submit(work, queue.pop(0)))
            finished, pending = cf.wait(pending, return_when=cf.FIRST_COMPLETED)
            for fut in finished:
                url, st, raw, chars, title, links, ratio_tag = fut.result()
                done += 1
                manifest.append((url[len(root_url):], st, raw, chars, title, ratio_tag))
                if st != 200:
                    failed.append((url, st))
                with lock:
                    for l in links:
                        add(l)
                if done % 100 == 0:
                    log("  %d fetched, %d queued" % (done, len(queue)))
    manifest.sort()
    if not manifest:
        return {"pages": 0, "ok": 0, "failed": 1, "low_ratio": 0}
    with open(str(out_dir / "manifest.tsv"), "w", encoding="utf-8") as f:
        f.write("relpath\thttp\traw_bytes\ttext_chars\ttitle\tkept_ratio|articles\n")
        for row in manifest:
            f.write("\t".join(str(x) for x in row) + "\n")
    ok = sum(1 for r in manifest if r[1] == 200)
    low = [r for r in manifest if r[1] == 200 and float(str(r[5]).split("|")[0]) < 0.9]
    for r in low[:10]:
        log("  LOW RATIO %s %s" % (r[0], r[5]))
    for u, st in failed[:20]:
        log("  FAILED %s HTTP %s" % (u, st))
    return {"pages": len(manifest), "ok": ok, "failed": len(failed), "low_ratio": len(low)}


def copy_pdf(url, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    name = os.path.basename(urllib.parse.urlparse(url).path)
    st, data = fetch(url, timeout=120)
    if st != 200 or not data.startswith(b"%PDF"):
        log("PDF FAILED %s HTTP %s" % (name, st))
        return False
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "doc.pdf")
        with open(src, "wb") as f:
            f.write(data)
        dest = out_dir / re.sub(r"\.pdf$", ".txt", name, flags=re.I)
        r = subprocess.run(["pdftotext", "-layout", src, str(dest)], capture_output=True, text=True)
        if r.returncode != 0:
            log("PDF CONVERT FAILED %s: %s" % (name, r.stderr.strip()[:200]))
            return False
    return True


def cmd_copy(args):
    out = Path(args.out) / args.label
    help_root = "%s/%s/help/" % (args.docs_base.rstrip("/"), args.version_folder)
    sets = args.set or DOC_SETS
    glyph_map = load_glyph_map(args.glyph_map)
    summary, incomplete = [], False
    log(NOTICE)
    for name in sets:
        dest = out / name
        if (dest / "manifest.tsv").exists() and not args.again:
            log("SET %s already complete, skipped (use --again to copy it again)" % name)
            continue
        if name == "SDK_Documentation":
            result = crawl(help_root + "SDK_Documentation/latest/", dest, SDK_SEEDS, args.workers,
                           args.max_pages, args.keep_image_names)
        else:
            result = crawl(help_root + name + "/", dest, ["index.html"], args.workers, args.max_pages,
                           args.keep_image_names)
        if glyph_map and dest.exists():
            result["glyphs"] = name_glyphs(dest, glyph_map)
        result["set"] = name
        summary.append(result)
        incomplete = incomplete or result["failed"] > 0
    if args.with_pdfs:
        if shutil.which("pdftotext") is None:
            log("PDF step SKIPPED: the program pdftotext is not installed (it comes with poppler). "
                "Install it, or run without --with-pdfs. The help sets above are not affected.")
            incomplete = True
        else:
            base = "%s/%s/print/" % (args.docs_base.rstrip("/"), args.version_folder)
            ok = 0
            for pdf in PDFS:
                if (out / "print" / pdf.replace(".pdf", ".txt")).exists():
                    ok += 1
                    continue
                if copy_pdf(base + pdf, out / "print"):
                    ok += 1
                time.sleep(1)
            summary.append({"set": "print", "pdfs": len(PDFS), "ok": ok})
            incomplete = incomplete or ok != len(PDFS)
    print(json.dumps({"out": str(out), "notice": NOTICE, "sets": summary}, indent=2))
    return 2 if incomplete else 0


# ---------------------------------------------------------------- api-index

def unlink(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_service(text):
    """(service, source url, description, [(returns, method, params, brief)]) or None."""
    src = re.search(r"<!-- source: (\S+) -->", text)
    title = re.search(r"<!-- title: TotalAgility: (\w+) Class Reference -->", text)
    m = re.search(r"(?ms)^##\s+Public Member Functions\s*$(.*?)^## ", text)
    desc = re.search(r"(?ms)^## Description\s*$(.*?)^## ", text)
    if not (title and m):
        return None
    rows, lines = [], [l for l in m.group(1).split("\n") if l.startswith("|")]
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        sig = re.match(r"^\[(\w+)\]\([^)]*\)\s*\((.*)\)\s*\|?$", cells[-1]) if len(cells) >= 2 else None
        if sig:
            brief = ""
            if i + 1 < len(lines):
                nxt = [c.strip() for c in lines[i + 1].strip().strip("|").split(" | ")]
                if nxt and not nxt[0]:
                    brief = unlink(" ".join(nxt[1:])).replace("More...", "").strip(" |")
            rows.append((unlink(cells[0]), sig.group(1), unlink(sig.group(2)), brief))
    return title.group(1), src.group(1) if src else "", unlink(desc.group(1)) if desc else "", rows


def clean_reference(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).replace("More...", "")
    m = re.search(r"(?ms)^## Member Functions\s*$(.*)", text)
    body = m.group(1) if m else text
    body = re.sub(r"(?m)^\| (.*?)\b(\w+)\s+\| \( \|",
                  lambda k: "\n### %s\n| %s%s | ( |" % (k.group(2), k.group(1), k.group(2)), body)
    return re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"


def model_classes(sdk):
    out = []
    for path in sorted(Path(sdk).glob("class_agility_1_1_sdk_1_1_model*.md")):
        text = path.read_text(encoding="utf-8")
        title = re.search(r"<!-- title: TotalAgility: (\w+) Class Reference -->", text)
        if not title:
            continue
        m = re.search(r"(?ms)^##\s+Properties\s*$(.*?)(?=^## |\Z)", text)
        props = []
        if m:
            for line in m.group(1).split("\n"):
                k = re.match(r"^\| (.*?)\s*\| \[(\w+)\]\([^)]*\)`? ?\[(get|set|get, set)\]", line)
                if k:
                    props.append((unlink(k.group(1)), k.group(2)))
        ns = re.search(r"model_1_1_(.*?)_1_1_[^_]", path.name)
        out.append((title.group(1), ns.group(1).replace("_1_1_", ".") if ns else "", props))
    return out


def cmd_api_index(args):
    sdk = Path(args.out) / args.label / "SDK_Documentation"
    if not sdk.is_dir():
        log("no copied API pages at %s. Run first: python build_local_docs.py copy --out %s --set SDK_Documentation"
            % (sdk, args.out))
        return 1
    api = Path(args.out) / args.label / "api"
    (api / "services").mkdir(parents=True, exist_ok=True)
    pages = sorted(p for p in sdk.glob("*.md") if re.search(r"_services_1_1_.*\.md$", p.name))
    head_rows, sections, failed, total = [], [], [], 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        parsed = parse_service(text)
        if not parsed or not parsed[3]:
            failed.append(page.name)
            continue
        name, src, desc, rows = parsed
        total += len(rows)
        head_rows.append("| %s | %d | %s |" % (name, len(rows), desc[:160].replace("|", "\\|")))
        sections.append("\n## %s (%d methods)\n\n%s\n\nDoc page: %s\n\n| Returns | Method | Parameters | Description |"
                        "\n|---|---|---|---|" % (name, len(rows), desc[:600], src))
        for ret, meth, params, brief in rows:
            sections.append("| `%s` | `%s` | %s | %s |" % (ret or "void", meth, params.replace("|", "\\|"),
                                                          brief.replace("|", "\\|")))
        (api / "services" / (name + ".md")).write_text(
            "# %s: method details\n\n<!-- %s -->\nVersion %s. Doc page: %s\n\n%s"
            % (name, NOTICE, args.label, src, clean_reference(text)), encoding="utf-8")
    head = ["# TotalAgility API index", "", "<!-- %s -->" % NOTICE,
            "Version %s. Built by build_local_docs.py from the copied API pages." % args.label,
            "Services: %d. Methods: %d." % (len(head_rows), total), "",
            "| Service | Methods | What the docs say it is for |", "|---|---|---|"]
    (api / "api-index.md").write_text("\n".join(head + head_rows + sections) + "\n", encoding="utf-8")
    models = model_classes(sdk)
    with open(str(api / "models-index.md"), "w", encoding="utf-8") as f:
        f.write("# TotalAgility API model classes\n\n<!-- %s -->\nVersion %s. One line per class: "
                "`Class` [namespace under Agility.Sdk.Model]: Property (type).\nClasses: %d.\n\n"
                % (NOTICE, args.label, len(models)))
        for name, ns, props in models:
            f.write("- `%s` [%s]: %s\n" % (name, ns, "; ".join("%s (%s)" % (pn, pt) for pt, pn in props)
                                            or "no properties listed"))
    print(json.dumps({"out": str(api), "services": len(head_rows), "methods": total, "models": len(models),
                      "failed_pages": failed}, indent=2))
    return 2 if failed else 0


# ---------------------------------------------------------------- status

def read_manifest(path):
    rows = []
    with open(str(path), encoding="utf-8") as f:
        next(f, None)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 6:
                rows.append(parts)
    return rows


def cmd_status(args):
    out = Path(args.out) / args.label
    report, gaps = [], 0
    for name in args.set or DOC_SETS:
        manifest = out / name / "manifest.tsv"
        if not manifest.exists():
            report.append({"set": name, "state": "missing"})
            gaps += 1
            continue
        rows = read_manifest(manifest)
        ok = sum(1 for r in rows if r[1] == "200")
        low = 0
        for r in rows:
            try:
                low += r[1] == "200" and float(r[5].split("|")[0]) < 0.9
            except ValueError:
                pass
        state = "complete" if ok == len(rows) else "failed pages"
        gaps += state != "complete"
        report.append({"set": name, "state": state, "pages": len(rows), "ok": ok, "low_kept_ratio": int(low)})
    pdf_dir = out / "print"
    pdfs = len(list(pdf_dir.glob("*.txt"))) if pdf_dir.exists() else 0
    api = out / "api" / "api-index.md"
    print(json.dumps({"out": str(out), "sets": report, "pdf_texts": pdfs, "api_index": api.exists(),
                      "notice": NOTICE}, indent=2))
    return 2 if gaps or not api.exists() else 0


def build_parser():
    ap = argparse.ArgumentParser(prog="build_local_docs.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command")
    sub.required = True
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--out", default="docs-local", help="output folder (default: docs-local)")
    common.add_argument("--label", default=DEFAULT_LABEL, help="version label, a sub-folder of --out (default 2026.4)")
    p = sub.add_parser("copy", parents=[common], help="copy the public help sets to text (network)")
    p.add_argument("--docs-base", default=DEFAULT_DOCS_BASE, help="default %s" % DEFAULT_DOCS_BASE)
    p.add_argument("--version-folder", default=DEFAULT_VERSION_FOLDER, help="default %s" % DEFAULT_VERSION_FOLDER)
    p.add_argument("--set", action="append", help="one help set (repeatable); default: all %d" % len(DOC_SETS))
    p.add_argument("--with-pdfs", action="store_true", help="also the PDF guides (needs pdftotext)")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--max-pages", type=int, default=6000)
    p.add_argument("--keep-image-names", action="store_true",
                   help="write (image: file x) and (icon: name) where an image or icon has no text")
    p.add_argument("--glyph-map", help="default: glyphmap.json next to this script")
    p.add_argument("--again", action="store_true", help="copy sets again even if complete")
    p.set_defaults(run=cmd_copy)
    p = sub.add_parser("api-index", parents=[common], help="build the API index from copied API pages (offline)")
    p.set_defaults(run=cmd_api_index)
    p = sub.add_parser("status", parents=[common], help="show what is copied and what is missing (offline)")
    p.add_argument("--set", action="append")
    p.set_defaults(run=cmd_status)
    return ap


def main(argv=None):
    configure_streams()
    args = build_parser().parse_args(argv)
    if getattr(args, "workers", 1) < 1 or getattr(args, "workers", 1) > 8:
        log("--workers must be between 1 and 8 (be polite to the docs site)")
        return 1
    try:
        return args.run(args)
    except KeyboardInterrupt:
        log("interrupted; run copy again to resume")
        return 1


if __name__ == "__main__":
    sys.exit(main())
