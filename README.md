# tungsten-totalagility

An Agent Skill for AI coding agents (GitHub Copilot in VS Code, Claude Code, Codex) that
help an engineer build Tungsten TotalAgility solutions. It gives the agent checked facts
about TotalAgility 2026.4 and a way of working that fits how the product is built.

> Unofficial. Not affiliated with or endorsed by Tungsten Automation. "Tungsten" and
> "TotalAgility" are trademarks of their owner. The notes are summaries with links to the
> official pages; where they differ, the official documentation is right.

## Set up on a new device: paste this into your coding agent

1. Get the ZIP: download `tungsten-totalagility-skill-<version>.zip` from the Releases page
   of this repository. Or, on a machine with this repository, export it:
   `python3 install.py --export` (Windows: `py install.py --export`), which writes it to `dist/`.
2. Carry the ZIP to the new device.
3. Open the workspace in your coding agent, put the ZIP path on the `SOURCE:` line below, and
   paste the whole text. The same text is in `fallback/setup-prompt.txt`, and inside the ZIP.

```text
SOURCE: <path to tungsten-totalagility zip>
(Alternative: a git URL of the totalagility-skill repository may be given on the SOURCE line instead.)

Set up the tungsten-totalagility Agent Skill in this workspace. Follow these steps in order.
Rules for the whole task: do not contact any TotalAgility tenant, do not log in anywhere, do not
download anything except the SOURCE above, do not push or publish anything, do not install
packages, never create symbolic links. Never ask for, accept or store a password, token,
session ID or client secret.

1. Read the SOURCE line. If it is still the text in angle brackets, ask me for the path and stop.
2. Work out which harness you are: GitHub Copilot, Claude Code or Codex. If unsure, ask me.
   Skills folder in this workspace: .github/skills (Copilot), .claude/skills (Claude Code),
   .agents/skills (Codex). Only if I say "for all my projects", use the home-folder one instead:
   ~/.copilot/skills, ~/.claude/skills or ~/.agents/skills.
3. Check for Python 3 by trying python3, python and py.
   - ZIP and Python: read tungsten-totalagility/install.py from the ZIP (extract only that file
     to a temporary folder) and run it with: --from-zip and the ZIP path; --harness copilot,
     claude or codex; --target and the workspace root (or --personal in place of --target).
     Delete the temporary folder afterwards.
   - Git URL and Python: clone it to a temporary folder, then run install.py from the clone
     with --harness and --target the workspace root (or --personal).
   - No Python: unzip to a temporary folder with the tools this machine has, then copy only the
     folder tungsten-totalagility/ so it lands directly inside the skills folder.
4. Verify and show me the evidence: the installed folder has SKILL.md, references/INDEX.md and
   INSTALLED-VERSION.txt; print the version line. With Python, run
   python scripts/tta_find.py XOR from inside the installed folder and show the first lines.
   Then tell me how to confirm the skill is listed: Copilot - type /skills in the chat;
   Claude Code - start a new session and ask which skills are available; Codex - start a new
   session. Say plainly that a new chat or session is needed before the skill shows.
5. Create tenant-profile.local.md in the workspace root from assets/tenant-profile-template.md
   in the installed folder. Ask me at most six short questions: TotalAgility version,
   deployment type, licence tier, environment names, naming rules, design standards. Put each
   answer in place of the template's angle-bracket placeholder; where I skip a question,
   replace the placeholder with "not set". Make sure .gitignore in the workspace lists
   tenant-profile.local.md (add the line if missing; append only, no need to ask).
6. If this workspace cannot load Agent Skills, offer to append fallback/copilot-instructions-snippet.md
   (from the installed folder) to .github/copilot-instructions.md, or fallback/AGENTS-snippet.md
   to AGENTS.md. Append only, never overwrite, and ask me before touching a file that exists.
7. Finish with a five-line report: what was installed where; the version; what you verified;
   what you could not verify; the one next step for me.
```

Prompt tested per harness (2 December 2026, macOS):

- **Claude Code:** tested. A fresh agent followed the prompt in a clean folder with only the ZIP: it installed
  the skill, printed the version, ran the search and created the local profile. A new Claude Code session in
  that folder then listed `tungsten-totalagility`.
- **Codex:** partly tested. `install.py --harness codex` into a clean folder, then a new Codex session
  (CLI 0.172.0) listed the skill. The prompt itself was not run inside Codex.
- **GitHub Copilot in VS Code:** not yet tested. Nothing was run on a Windows laptop or inside VS Code.

## What it is

- One skill folder, `skills/tungsten-totalagility/`, in the Agent Skills format:
  `SKILL.md` (rules, routing table, working methods), `references/` (topic notes with links
  to the official pages), `scripts/` (Python 3 helpers) and `assets/` (templates the agent
  fills in).
- `evals/` at the top of this repository holds the test cases and their answer key. It is
  deliberately not part of the skill folder or the ZIP, so an agent under test cannot read it.
- Facts come from the public TotalAgility 2026.4 documentation, checked as described in
  `docs/audit-method.md`.
- The skill folder is self-contained: nothing inside `skills/tungsten-totalagility/` depends
  on files outside it. You can copy that one folder anywhere.

## What it is not

- Not a copy of Tungsten's documentation. The full text stays on Tungsten's site.
- Not a replacement for Studio. The agent writes designs, code, request text and
  click-by-click steps; a person does the work in Studio.
- Not connected to your tenant. It holds no tenant names, addresses, credentials or customer
  data, and the agent does not run anything against a tenant unless you ask.

## Install with Python

For phase-specific VS Code agents, see
[TotalAgility SDLC agents](docs/totalagility-agents.md). This workspace includes
Requirements, Design, Development, dedicated Forms/UI, Testing, Review, Deployment,
Operations and a Coordinator, all sharing the TotalAgility skill. The agent setup is
workspace-only and is not included in the skill installer or exported ZIP.

Default, one line, from the repository root (installs for all three harnesses in this
workspace):

```text
python3 install.py --harness all --target .
```

One harness at a time (Windows: replace `python3` with `py`):

```text
python3 install.py --harness copilot --target .
python3 install.py --harness claude  --target .
python3 install.py --harness codex   --target .
```

These write `.github/skills/tungsten-totalagility`, `.claude/skills/tungsten-totalagility`
and `.agents/skills/tungsten-totalagility`.

```text
py install.py --harness copilot --target .
py install.py --harness claude  --target .
py install.py --harness codex   --target .
```

Other options:

- `--personal` in place of `--target .` installs for all your projects, in your home folder:
  `~/.copilot/skills`, `~/.claude/skills`, `~/.agents/skills`.
- `--from-zip <file.zip>` installs from an exported ZIP instead of the repository.
- `--dry-run` lists what would be copied and changes nothing.
- `--uninstall` removes only the files the script installed.
- `--force` replaces a newer installed version.
- `--help` shows everything. Exit codes: 0 done, 1 error, 2 usage error, 3 refused.

The script copies files; it never creates links. It writes `INSTALLED-VERSION.txt` inside
the installed folder with the version, the date and the list of files it wrote. The
installed folder also gets `install.py` and `fallback/`, so it can install itself again.

## No Python? Copy the folder

Unzip the exported ZIP (or take `skills/tungsten-totalagility/` from the repository) and
copy the folder `tungsten-totalagility` so it sits directly inside:

- GitHub Copilot: `.github/skills/` in your workspace
- Claude Code: `.claude/skills/` in your workspace
- Codex: `.agents/skills/` in your workspace

## Move it to another device

1. Export: `python3 install.py --export` (writes `dist/tungsten-totalagility-skill-<version>.zip`).
2. Copy the ZIP to the other device (USB stick, file share, mail to yourself).
3. Paste the setup prompt above into the coding agent there, or run `install.py --from-zip`.
4. With no Python, unzip and copy the folder as in "No Python? Copy the folder".
5. Check it loaded (next section), in a new chat or session.

## How an agent uses it

1. The harness reads the `name` and `description` in `SKILL.md` at the start of a session.
2. When a task is about TotalAgility, the agent loads `SKILL.md` and follows its rules.
3. It finds the topic in `references/INDEX.md` and opens only the files it needs.
4. It reads `tenant-profile.local.md` in your workspace, if present, for your version and
   deployment type. A blank one is in `assets/tenant-profile-template.md`.
5. For artefacts it starts from a template in `assets/`: process design sheet, Copilot
   request texts, C# activity and form JavaScript skeletons, XPDL outline, test plan,
   deployment and design review checklists.

## Use it: example requests

Once the skill is listed, ask the agent in your own words. For example:

- "Design a process for supplier onboarding with a review step and an exception path. We
  are on a cloud tenant, TotalAgility 2026.4."
- "Write the C# activity that reads FIRSTNAME and LASTNAME and sets FULLNAME."
- "Which import source can I use for files on a cloud tenant?"
- "Give me the checklist for moving this solution from development to test."
- "Is the built-in MCP server available in 2026.3?"

The agent answers from the checked notes and ends with links to the official pages.

## Create a workflow through the API (not the browser)

The one file to use is `scripts/ta.py` inside the installed skill folder. Paste this into
your coding agent, with your own description on the last line:

```text
Use the tungsten-totalagility skill. Create a TotalAgility process through the API with the
skill's helper script scripts/ta.py. Do not use the browser or the Studio screens, and do not
write your own HTTP calls. Follow the section "Create a process (workflow) on a tenant" in
SKILL.md: write the outline file, run "ta.py new --outline", run "ta.py import" without
--send and show me what it would create, then wait for my go-ahead before adding --send.
I log in myself in my own terminal; never ask for my password.
The process I want: <describe the steps, who does them and the decisions>
```

Before that, log in once in your own terminal (you type the password at the prompt):

```text
python scripts/ta.py login <UserId> --base https://<your-tenant>
```

## The command line tool: ta.py

`scripts/ta.py` inside the installed skill folder talks to the TotalAgility JSON SDK
services. It needs only Python 3 and has no tenant address built in. Use `python3`,
`python` or `py`, whichever your machine has.

```text
cd <skills folder>/tungsten-totalagility
python scripts/ta.py login <UserId> --base https://<your-tenant>   # you type the password at the prompt
python scripts/ta.py check                                         # is the saved session still valid?
python scripts/ta.py list invoice                                  # processes whose name contains "invoice"
python scripts/ta.py new "My Flow" "Check request" "Approve"       # writes My_Flow.xpdl, sends nothing
python scripts/ta.py import My_Flow.xpdl                           # prints the request only
python scripts/ta.py import My_Flow.xpdl --send                    # really imports it
python scripts/ta.py export "My Flow"                              # saves the process to a file
python scripts/ta.py logout                                        # ends the session, deletes the saved session file
```

- Set the address once with `--base` on login, or with the `TA_BASE` environment variable.
- Every command that changes a tenant only prints what it would send. Add `--send` to send it.
- The password is typed at the prompt and is never stored. The session ID is kept in
  `<home>/.config/totalagility/session.json`; `TA_SESSION_FILE` moves it.
- More commands: `call`, `package`, `process release`, `test plan`, `test suite`, `job`.
  `python scripts/ta.py --help` lists them and says which have been run on a tenant and
  which are unverified.
- An imported XPDL file gives plain manual steps, roles and variables. Activity settings
  specific to TotalAgility cannot travel in XPDL, and forms cannot be created through the SDK.
- Exported files hold tenant content. Keep them out of shared drives and repositories.

Other helpers in `scripts/`: `tta_find.py <term>` searches the notes,
`package_inspect.py <zip>` lists what is inside an exported package, and
`build_local_docs.py` builds a local text copy of the public documentation for your own reading.

## Check that it loaded

Start a new chat or session after installing: harnesses read skills when a session starts.
Then do the checks for your harness. None of these steps has been verified yet; mark
each one when you have done it.

**All harnesses.** Ask: "Which JavaScript functions does the TotalAgility Forms.SDK
document?" An agent using the skill names functions such as `Forms.SDK.GetControlValue` and
cites the reference file. An agent without it usually invents names.

**GitHub Copilot in VS Code.** Not verified on the work laptop.
1. Open the workspace that holds `.github/skills/tungsten-totalagility/`.
2. In the Copilot chat, type `/skills` and look for `tungsten-totalagility`.
3. If it is not listed, Agent Skills may be switched off in that VS Code. Use the fallback
   below.

**Claude Code.** Not verified yet, on any machine.
1. Start a new session in the workspace (or anywhere, for a `--personal` install).
2. Ask which skills are available and look for `tungsten-totalagility`.

**Codex.** Not verified yet, on any machine.
1. Start a new session in the workspace.
2. Ask which skills are available and look for `tungsten-totalagility`.

## If Agent Skills are switched off

Append the text of `fallback/copilot-instructions-snippet.md` to
`.github/copilot-instructions.md`, or of `fallback/AGENTS-snippet.md` to `AGENTS.md`.
Append, do not overwrite. The text points the agent at `SKILL.md` and
`references/INDEX.md` in the installed folder, so it uses the same facts.

## Update

1. Get the new version (pull the repository, or a new ZIP).
2. Run the same install command again. It replaces the files it wrote before and removes
   files that are no longer in the skill. It refuses to replace a newer installed version
   unless you add `--force`.
3. Start a new chat or session.

To rebuild the references for a new TotalAgility version, see `docs/update-procedure.md`.

## Where the audit evidence lives

- `docs/audit-method.md`: how the notes were copied, read and checked, with the figures and
  the baseline result (an agent without the skill passed 8 of 46 checks).
- Each topic in `references/` ends with links to the official pages it came from.
- Each template in `assets/` names, at its top, the note file its facts came from.
- The working files of the audit (the text copy of the documentation, critic logs, baseline
  answers) stay on the maintainer's machine. They are not in this repository.

## What never goes in this repository

- Passwords, tokens, session IDs, client secrets, API keys.
- Tenant host names, environment names, version numbers of a specific tenant.
- Customer or employer names, naming rules or design standards that belong to one
  organisation. They go in `tenant-profile.local.md`, which stays local (`.gitignore`).
- Exported processes, packages or forms from a real tenant.
- Copies of Tungsten's documentation text (`docs-local/` stays local).
- Chat exports.

## Licence

No licence file is included, so all rights are reserved. Ask before reusing the content.
The helper scripts call only documented TotalAgility methods and never contact a tenant
unless you tell them to.
