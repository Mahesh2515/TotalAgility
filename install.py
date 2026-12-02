#!/usr/bin/env python3
"""Install the tungsten-totalagility Agent Skill into a harness folder.

Copies the skill folder (files only, never links) to:
  copilot  <target>/.github/skills/tungsten-totalagility
  claude   <target>/.claude/skills/tungsten-totalagility
  codex    <target>/.agents/skills/tungsten-totalagility
With --personal (for all your projects) it uses your home folder instead:
  copilot  ~/.copilot/skills/tungsten-totalagility
  claude   ~/.claude/skills/tungsten-totalagility
  codex    ~/.agents/skills/tungsten-totalagility

The installed folder also gets install.py, fallback/ (instruction snippets and
the setup prompt) and INSTALLED-VERSION.txt with the version, the date and the
list of files this script wrote. --uninstall removes only those files.

This script runs from the repository (source: skills/tungsten-totalagility/ and
VERSION) or from an installed or unzipped skill folder (source: that folder and
its INSTALLED-VERSION.txt).

Examples (use "py" in place of "python3" on Windows):
  python3 install.py --harness all --target .
  python3 install.py --harness copilot --target . --dry-run
  python3 install.py --harness claude --personal
  python3 install.py --harness claude --target . --uninstall
  python3 install.py --export        (writes dist/tungsten-totalagility-skill-<version>.zip)
  python3 install.py --from-zip tungsten-totalagility-skill-0.1.0.zip --harness codex --target .

Exit codes:
  0  done (or nothing to do)
  1  error: missing source, bad ZIP, unreadable file
  2  usage error (wrong or missing arguments)
  3  refused: a newer version is installed (use --force), or the folder
     was not written by this script

Python 3 standard library only. Runs unchanged on Windows, macOS and Linux.
"""

import argparse
import datetime
import io
import sys
import zipfile
from pathlib import Path, PurePosixPath

SKILL_NAME = "tungsten-totalagility"
MARKER = "INSTALLED-VERSION.txt"
HARNESS_DIRS = {
    "copilot": (".github", "skills"),
    "claude": (".claude", "skills"),
    "codex": (".agents", "skills"),
}
PERSONAL_DIRS = {
    "copilot": (".copilot", "skills"),
    "claude": (".claude", "skills"),
    "codex": (".agents", "skills"),
}
# Repository files copied into every installed or exported skill folder,
# so the folder can set itself up on a device that has only the ZIP.
EXTRA_FILES = {
    "install.py": "install.py",
    "fallback/copilot-instructions-snippet.md": "fallback/copilot-instructions-snippet.md",
    "fallback/AGENTS-snippet.md": "fallback/AGENTS-snippet.md",
    "fallback/setup-prompt.txt": "fallback/setup-prompt.txt",
}
ZIP_README = "README.txt"  # the one entry allowed at the top of the ZIP, next to the folder
ZIP_README_TEXT = """tungsten-totalagility Agent Skill, version {version}

1. Keep this ZIP on the new device; do not unzip it by hand unless you have no coding agent.
2. Open your workspace in VS Code (GitHub Copilot agent mode), Claude Code or Codex.
3. Open {folder}/fallback/setup-prompt.txt, put the path of this ZIP on its SOURCE line.
4. Paste the whole prompt into the agent; it installs the skill and asks a few questions.
5. No agent? Unzip and copy {folder}/ into .github/skills/, .claude/skills/ or .agents/skills/.
"""
EXCLUDED_DIRS = {"__pycache__", ".git", ".pytest_cache", "dist"}
EXCLUDED_NAMES = {".DS_Store", "Thumbs.db", MARKER}
EXCLUDED_SUFFIXES = (".pyc", ".pyo", ".local.md")

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_USAGE = 2
EXIT_REFUSED = 3


class InstallError(Exception):
    def __init__(self, message, code=EXIT_ERROR):
        super().__init__(message)
        self.code = code


def version_key(text):
    parts = text.strip().split(".")
    try:
        return tuple(int(p) for p in parts)
    except ValueError:
        raise InstallError("not a version number: %r" % text)


def is_excluded(rel):
    parts = PurePosixPath(rel).parts
    if any(p in EXCLUDED_DIRS for p in parts[:-1]):
        return True
    name = parts[-1]
    if name in EXCLUDED_NAMES:
        return True
    return name.endswith(EXCLUDED_SUFFIXES)


def collect_folder(src):
    """Return {relative posix path: bytes} for every file in a folder."""
    files = {}
    for path in sorted(src.rglob("*")):
        if path.is_symlink():
            raise InstallError("symbolic link in the skill folder, refusing: %s" % path)
        if not path.is_file():
            continue
        rel = path.relative_to(src).as_posix()
        if is_excluded(rel):
            continue
        files[rel] = path.read_bytes()
    return files


def collect_source(here):
    """Find the skill next to this script. Return (files, version, source folder)."""
    repo_skill = here / "skills" / SKILL_NAME
    if repo_skill.is_dir():
        version_file = here / "VERSION"
        if not version_file.is_file():
            raise InstallError("VERSION file not found at %s" % version_file)
        version = version_file.read_text(encoding="utf-8").strip()
        version_key(version)
        files = collect_folder(repo_skill)
        for rel, repo_rel in EXTRA_FILES.items():
            extra = here.joinpath(*repo_rel.split("/"))
            if extra.is_file():
                files[rel] = extra.read_bytes()
        source = repo_skill
    elif (here / "SKILL.md").is_file() and (here / MARKER).is_file():
        version = parse_marker((here / MARKER).read_text(encoding="utf-8")).get("version", "")
        version_key(version)
        files = collect_folder(here)
        source = here
    else:
        raise InstallError("no skill found: expected %s or SKILL.md and %s in %s"
                           % (repo_skill, MARKER, here))
    if not files:
        raise InstallError("skill folder is empty: %s" % source)
    return files, version, source


def safe_member(name):
    """Return the path inside the skill folder for a ZIP entry, or raise."""
    if "\\" in name or ":" in name or name.startswith("/"):
        raise InstallError("unsafe path in ZIP: %r" % name)
    parts = PurePosixPath(name).parts
    if not parts or parts[0] != SKILL_NAME:
        raise InstallError("ZIP entry outside %s/: %r" % (SKILL_NAME, name))
    if any(p in ("..", ".", "") for p in parts):
        raise InstallError("unsafe path in ZIP: %r" % name)
    return "/".join(parts[1:])


def collect_from_zip(zip_path):
    """Return (files, version) from a ZIP made by --export. Nothing is extracted."""
    if not zip_path.is_file():
        raise InstallError("ZIP not found: %s" % zip_path)
    files = {}
    version = None
    try:
        with zipfile.ZipFile(str(zip_path)) as archive:
            for info in archive.infolist():
                if info.filename == ZIP_README:
                    continue
                rel = safe_member(info.filename)
                if info.is_dir() or rel == "":
                    continue
                data = archive.read(info)
                if rel == MARKER:
                    version = parse_marker(data.decode("utf-8")).get("version")
                    continue
                if is_excluded(rel):
                    continue
                files[rel] = data
    except zipfile.BadZipFile:
        raise InstallError("not a ZIP file: %s" % zip_path)
    if not files:
        raise InstallError("ZIP holds no skill files: %s" % zip_path)
    if not version:
        raise InstallError("ZIP has no %s/%s; make it with --export" % (SKILL_NAME, MARKER))
    version_key(version)
    return files, version


def parse_marker(text):
    info = {"files": []}
    in_files = False
    for line in text.splitlines():
        if in_files:
            if line.startswith("  "):
                info["files"].append(line.strip())
                continue
            in_files = False
        if line.strip() == "files:":
            in_files = True
        elif ":" in line:
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    return info


def marker_text(version, source, files):
    lines = [
        "skill: %s" % SKILL_NAME,
        "version: %s" % version,
        "date: %s" % datetime.date.today().isoformat(),
        "source: %s" % source,
        "files:",
    ]
    lines += ["  %s" % rel for rel in sorted(files)]
    return "\n".join(lines) + "\n"


def install_dir(base, harness, personal):
    first, second = (PERSONAL_DIRS if personal else HARNESS_DIRS)[harness]
    return base / first / second / SKILL_NAME


def read_installed(dest):
    marker = dest / MARKER
    if not marker.is_file():
        return None
    return parse_marker(marker.read_text(encoding="utf-8"))


def remove_empty_dirs(dest):
    for path in sorted(dest.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_dir() and not path.is_symlink() and not any(path.iterdir()):
            path.rmdir()
    if dest.is_dir() and not any(dest.iterdir()):
        dest.rmdir()


def check_install(dest, version, force, source_folder):
    """Raise if installing here must be refused; return what is installed now."""
    if source_folder is not None and dest.resolve() == source_folder.resolve():
        raise InstallError("%s is the folder this script runs from; pick another target." % dest,
                           EXIT_REFUSED)
    installed = read_installed(dest)
    if dest.exists() and installed is None and not force:
        raise InstallError(
            "%s exists but has no %s, so this script did not write it. "
            "Move it away or use --force." % (dest, MARKER), EXIT_REFUSED)
    if installed is not None and installed.get("version"):
        if version_key(installed["version"]) > version_key(version) and not force:
            raise InstallError(
                "%s holds version %s, newer than %s. Use --force to replace it."
                % (dest, installed["version"], version), EXIT_REFUSED)
    return installed


def do_install(files, version, source, dest, dry_run, force):
    installed = check_install(dest, version, force, None)
    stale = []
    if installed is not None:
        stale = [rel for rel in installed["files"] if rel not in files]
    if dry_run:
        print("Would install version %s to %s" % (version, dest))
        for rel in sorted(files):
            print("  copy   %s" % rel)
        for rel in stale:
            print("  remove %s (no longer in the skill)" % rel)
        print("  write  %s" % MARKER)
        return
    for rel in stale:
        old = dest.joinpath(*rel.split("/"))
        if old.is_file():
            old.unlink()
    for rel, data in sorted(files.items()):
        out = dest.joinpath(*rel.split("/"))
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.is_symlink():
            out.unlink()
        out.write_bytes(data)
    (dest / MARKER).write_text(marker_text(version, source, files), encoding="utf-8")
    if stale:
        remove_empty_dirs(dest)
        dest.mkdir(parents=True, exist_ok=True)
    print("Installed version %s (%d files) to %s" % (version, len(files), dest))


def do_uninstall(dest, dry_run):
    installed = read_installed(dest)
    if installed is None:
        if not dest.exists():
            print("Nothing installed at %s" % dest)
            return
        raise InstallError(
            "%s has no %s; not removing a folder this script did not write." % (dest, MARKER),
            EXIT_REFUSED)
    listed = installed["files"] + [MARKER]
    if dry_run:
        print("Would remove from %s:" % dest)
        for rel in listed:
            print("  remove %s" % rel)
        return
    for rel in listed:
        path = dest.joinpath(*rel.split("/"))
        if path.is_file() or path.is_symlink():
            path.unlink()
    remove_empty_dirs(dest)
    kept = dest.exists()
    print("Removed version %s from %s%s" % (
        installed.get("version", "?"), dest,
        " (files you added there were kept)" if kept else ""))


def do_export(files, version, zip_path, dry_run):
    if dry_run:
        print("Would write %s with %s/ (%d files plus %s)" % (zip_path, SKILL_NAME, len(files), MARKER))
        for rel in sorted(files):
            print("  %s/%s" % (SKILL_NAME, rel))
        return
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel, data in sorted(files.items()):
            archive.writestr("%s/%s" % (SKILL_NAME, rel), data)
        archive.writestr("%s/%s" % (SKILL_NAME, MARKER), marker_text(version, "zip", files))
        archive.writestr(ZIP_README, ZIP_README_TEXT.format(version=version, folder=SKILL_NAME))
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    zip_path.write_bytes(buffer.getvalue())
    print("Wrote %s (version %s, %d files). Carry it to the other device and paste "
          "%s/fallback/setup-prompt.txt into the coding agent there." % (zip_path, version, len(files), SKILL_NAME))


def build_parser():
    parser = argparse.ArgumentParser(
        prog="install.py",
        description="Install the %s Agent Skill into a harness folder. "
                    "Copies files, never links." % SKILL_NAME,
        epilog="Exit codes: 0 done, 1 error, 2 usage error, 3 refused "
               "(newer version installed, or folder not written by this script). "
               "On Windows run it as: py install.py ...")
    parser.add_argument("--harness", choices=["copilot", "claude", "codex", "all"],
                        help="which harness folder to install into")
    parser.add_argument("--target", help="repository or workspace folder (for example .)")
    parser.add_argument("--personal", action="store_true",
                        help="install for all your projects, in your home folder "
                             "(~/.copilot/skills, ~/.claude/skills, ~/.agents/skills)")
    parser.add_argument("--dry-run", action="store_true", help="list what would happen, change nothing")
    parser.add_argument("--force", action="store_true",
                        help="replace a newer version, or a folder this script did not write")
    parser.add_argument("--uninstall", action="store_true",
                        help="remove only the files this script installed")
    parser.add_argument("--export", metavar="FILE.zip", nargs="?", const="",
                        help="write a ZIP holding the folder %s/ and README.txt; without a path it "
                             "writes dist/tungsten-totalagility-skill-<version>.zip (from an installed "
                             "folder: into the current folder)" % SKILL_NAME)
    parser.add_argument("--from-zip", metavar="FILE.zip",
                        help="install from a ZIP made by --export")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    here = Path(__file__).resolve().parent
    try:
        if args.export is not None:
            if args.harness or args.target or args.personal or args.uninstall or args.from_zip:
                parser.error("--export takes no other action options")
            files, version, source_folder = collect_source(here)
            zip_name = "tungsten-totalagility-skill-%s.zip" % version
            if args.export:
                zip_path = Path(args.export).expanduser().resolve()
            elif source_folder == here:
                zip_path = Path.cwd() / zip_name  # running from a skill folder: never write into it
            else:
                zip_path = here / "dist" / zip_name
            do_export(files, version, zip_path, args.dry_run)
            return EXIT_OK
        if not args.harness or bool(args.target) == bool(args.personal):
            parser.error("give --harness and one of --target or --personal (or use --export)")
        if args.uninstall and args.from_zip:
            parser.error("--uninstall does not take --from-zip")
        base = Path.home() if args.personal else Path(args.target).expanduser().resolve()
        if not base.is_dir():
            raise InstallError("target folder not found: %s" % base)
        harnesses = list(HARNESS_DIRS) if args.harness == "all" else [args.harness]
        dests = [install_dir(base, h, args.personal) for h in harnesses]
        if args.uninstall:
            for dest in dests:
                do_uninstall(dest, args.dry_run)
            return EXIT_OK
        if args.from_zip:
            files, version = collect_from_zip(Path(args.from_zip).expanduser().resolve())
            source, source_folder = "zip", None
        else:
            files, version, source_folder = collect_source(here)
            source = "repository" if source_folder != here else "folder"
        for dest in dests:  # refuse before writing anything
            check_install(dest, version, args.force, source_folder)
        for dest in dests:
            do_install(files, version, source, dest, args.dry_run, args.force)
        return EXIT_OK
    except InstallError as error:
        print("install.py: %s" % error, file=sys.stderr)
        return error.code
    except OSError as error:
        print("install.py: %s" % error, file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())
