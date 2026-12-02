# Updating the skill for a new TotalAgility version

Do this when Tungsten publishes a new TotalAgility release (for example after 2026.4).
It repeats the audit in `docs/audit-method.md`: copy, split, read, check, re-cut. Plan for
the reading step to take most of the time.

## Before you start

- Work on a machine where you may download the public documentation. Nothing here contacts
  a TotalAgility tenant.
- Python 3, standard library only. `pdftotext` is needed for the PDF guides.
- Keep the text copy of the documentation outside version control (`docs-local/` is in
  `.gitignore`). It is Tungsten's text and must not be redistributed.
- Tools in this repository: `skills/tungsten-totalagility/scripts/build_local_docs.py` (copy),
  `tools/build_references.py` (re-cut) and `tools/check_references.py` (check the result).
  The split, name-check, lane-status and critic-summary tools of the audit are not in this
  repository; those steps are described below and stay manual (or reuse the audit's own
  tools on the maintainer's machine). Run any tool with `--help` before use.

## 1. Copy

Build a local text copy of the new version's documentation in `docs-local/`.

```text
python3 skills/tungsten-totalagility/scripts/build_local_docs.py copy --out docs-local --with-pdfs \
    --version-folder <folder name from the docs site address bar> --label <version>
python3 skills/tungsten-totalagility/scripts/build_local_docs.py api-index --out docs-local
python3 skills/tungsten-totalagility/scripts/build_local_docs.py status --out docs-local
```

`copy` sends plain GET requests at a polite rate inside one documentation root per help set.
The PDF guides need `pdftotext`. Exit code 2 means the copy is incomplete (failed pages,
skipped PDFs, a service page that could not be parsed): run `copy` again, it resumes.

Check every page's kept ratio in each `manifest.tsv`. A low ratio means text was lost.
Spot-check a few long pages against the live site; this is how cut-short pages were caught
last time.

## 2. Split (manual, or the audit's tools)

- Cut the copy into reading lanes small enough for one reader to read in full. Every page
  must land in exactly one lane or on an index-only list (installation and printer guides).
- Join each lane's pages into a few bundle files, each page marked with its path so notes
  can cite it.
- Start from the release notes of the new version: they say which topics changed.

## 3. Read

One reader per lane writes a note file. Each topic ends with a `Sources:` line naming the
pages it came from. Readers copy names exactly, write "Not stated in the docs" instead of
guessing, and do not turn "recommended" into "must".

## 4. Check (manual, or the audit's tools)

- Name check: every topic has a `Sources:` line, every cited page exists, and every
  **bold** and `code` name is found in the cited pages (ignoring case). A name found
  nowhere must be fixed by hand.
- Claim check: a second agent samples topics in each lane (a random draw plus topics with
  numbers, limits and deployment restrictions), compares each statement with the source,
  fixes the note and logs verdicts (correct, wrong, unsupported, incomplete).
- Sum the critic logs per lane and compare the totals with the logs themselves; last time
  the summary script over-counted 3 incomplete statements.

## 5. Re-cut into the references

```text
python3 tools/build_references.py all --audit <audit folder>
python3 tools/check_references.py --audit <audit folder>
```

`build_references.py` moves the checked topics word for word into
`skills/tungsten-totalagility/references/`, puts public URLs on the `Sources:` lines, and
writes `INDEX.md`, the API index and model files, the documentation-contradictions files
and the page index. `tools/reference-map.tsv` says which topic goes to which file; `map`
regenerates its rule rows. Exit code 2 means a topic was not assigned or a file is over the
40,000-character cap.

`check_references.py` must report nothing. It checks file names, size, forbidden strings,
links and `Sources:` lines, and with `--audit` that every topic is word for word in its lane.

Then check the templates in `skills/tungsten-totalagility/assets/`: each names, at its top,
the note file its facts came from. Re-read those facts in the new notes and update the
quotes. `assets/design-review-checklist.md` is generated line by line from the Best
Practices note; rebuild it the same way if that note changed.

## 6. Release

1. Raise the number in `VERSION` (for example `0.1.0` to `0.2.0`).
2. Run the tests:

   ```text
   python3 -m unittest tests.test_install -v
   ```

   (Windows: `py -m unittest tests.test_install -v`.)
3. Search the repository for customer names, host names, environment names and
   credentials. There must be none.
4. Export the ZIP: `python3 install.py --export`. It is written to `dist/`.
5. Install it on each device as the README says. `install.py` refuses to replace a newer
   installed version unless you add `--force`.
