# How the reference notes were made and checked

The files in `skills/tungsten-totalagility/references/` come from an audit of the public
Tungsten TotalAgility 2026.4 documentation. This page says how that audit worked, what it
found, and where it is weak. It holds no facts about any customer system.

## 1. What was read

| Source | Size | Depth |
|---|---|---|
| Advanced Studio help | 1,235 pages | Read in full (18 lanes) |
| Transformation Designer help and scripting | 761 pages | Read in full (8 lanes) |
| TotalAgility Studio help (DocAI, Workflow, RPA, AI Agent) | 268 pages | Read in full |
| Workspace help | 109 pages | Read in full |
| Capture client activities and Web Capture Control | 211 pages | Read in full |
| Six tutorials | 195 pages | Read in full, as recipes |
| Connectors and tools (six help sets) | 114 pages | Read in full |
| Tenant Management System and Devices help | 93 pages | Read in full |
| API documentation | 883 pages | Concept pages read; every service, method and model class indexed by script |
| Release notes 2026.1, 2026.2, 2026.3, 2026.4 | 65 pages | Read in full, every release attribution checked |
| Best Practices, Features, Administrator's, Architecture, Cloud InfoSec, DocAI Studio admin, Technical Specifications, Prerequisites, Integration Server, three reporting guides | 12 PDFs | Read in full |
| Agent Skills specification and GitHub Copilot, VS Code docs | 16 pages | Read |

In all: 4,531 help pages and 28 PDF guides (1,446 pages) copied, zero failed. 3,111 pages
were distilled into 1,772 topics in 47 note files. 16 PDF guides (on-premise installation
and multifunction-printer devices) and 2 device APIs got a contents list only. The API's
728 model classes are indexed by property name and type only.

## 2. The five steps

1. **Copy.** Each page was fetched from the public site and converted to text. Each page
   carries a completeness ratio (text kept against text on the page).
2. **Split.** The text was cut into 47 lanes that one reader can read in full. A script
   proves every page is in exactly one lane or on the index-only list.
3. **Read.** Each reader wrote notes with a source page on every topic.
4. **Name check.** A script looked up every bold or code name in the cited pages, ignoring
   upper and lower case.
5. **Claim check.** A second agent took a sample of topics in each lane (a random draw plus
   extra topics picked for numbers, limits and deployment restrictions), compared their
   statements with the source, fixed the notes and logged its verdicts.

## 3. Results of the checks

| Check | Result |
|---|---|
| Pages copied | 4,531 help pages, 28 PDFs, 0 failed |
| Lanes passed | 47 of 47 |
| Names verified | 20,135, none unfound; 28 found on another page of the lane than the one cited |
| Topics checked by critics | 969 of 1,772 (a sample) |
| Statements checked by critics | 6,285 |
| Wrong | 21 |
| Unsupported by the cited page | 59 |
| Incomplete | 92 |
| Error rate (wrong plus unsupported only) | 1.3%, highest single lane 7.3% |
| Topics not claim-checked | 803; probably a similar rate, uncorrected |

The 1.3% counts wrong plus unsupported statements; the 92 incomplete ones come on top.
Every one of the 172 has a fix recorded in the critic logs.

### Critic totals per lane

The per-lane summary below is produced by a script over the critic logs. Its total shows
6,288 statements and 95 incomplete: it counts 3 incomplete statements too many (lanes
00-version-deltas and as-workflow-3). The figures in the table above (6,285 and 92) are
taken from the critic logs themselves.

| Lane | Statements checked | Correct | Wrong | Unsupported | Incomplete | Error rate |
|---|---|---|---|---|---|---|
| 00-version-deltas | 68 | 63 | 0 | 2 | 3 | 2.9% |
| as-basics | 276 | 268 | 0 | 3 | 5 | 1.1% |
| as-workflow-1 | 97 | 94 | 0 | 0 | 3 | 0.0% |
| as-workflow-2 | 107 | 102 | 1 | 1 | 3 | 1.9% |
| as-workflow-3 | 64 | 60 | 0 | 1 | 3 | 1.6% |
| as-workflow-4 | 58 | 55 | 0 | 3 | 0 | 5.2% |
| as-ui-1 | 175 | 171 | 1 | 0 | 3 | 0.6% |
| as-ui-2 | 205 | 203 | 0 | 0 | 2 | 0.0% |
| as-ui-3 | 156 | 154 | 0 | 0 | 2 | 0.0% |
| as-ui-4 | 70 | 69 | 0 | 0 | 1 | 0.0% |
| as-capture-1 | 128 | 127 | 0 | 1 | 0 | 0.8% |
| as-capture-2 | 98 | 98 | 0 | 0 | 0 | 0.0% |
| as-integration-1 | 148 | 145 | 0 | 0 | 3 | 0.0% |
| as-integration-2 | 104 | 103 | 0 | 0 | 1 | 0.0% |
| as-integration-3 | 142 | 140 | 0 | 0 | 2 | 0.0% |
| as-deploy-system-1 | 205 | 194 | 1 | 3 | 7 | 2.0% |
| as-deploy-system-2 | 148 | 135 | 1 | 4 | 8 | 3.4% |
| as-data-bench-1 | 228 | 225 | 0 | 2 | 1 | 0.9% |
| as-data-bench-2 | 24 | 22 | 1 | 0 | 1 | 4.2% |
| studio-1 | 99 | 95 | 0 | 3 | 1 | 3.0% |
| studio-2 | 93 | 89 | 1 | 0 | 3 | 1.1% |
| studio-3 | 88 | 87 | 0 | 1 | 0 | 1.1% |
| workspace | 203 | 199 | 0 | 4 | 0 | 2.0% |
| sdk-concepts | 109 | 98 | 2 | 6 | 3 | 7.3% |
| td-1 | 84 | 83 | 0 | 0 | 1 | 0.0% |
| td-2 | 99 | 97 | 0 | 2 | 0 | 2.0% |
| td-3 | 71 | 66 | 0 | 4 | 1 | 5.6% |
| td-4 | 73 | 70 | 1 | 1 | 1 | 2.7% |
| td-5 | 76 | 73 | 0 | 2 | 1 | 2.6% |
| td-6 | 77 | 75 | 0 | 0 | 2 | 0.0% |
| td-7 | 236 | 234 | 0 | 1 | 1 | 0.4% |
| tdscript | 210 | 209 | 0 | 0 | 1 | 0.0% |
| capclient-1 | 193 | 189 | 0 | 1 | 3 | 0.5% |
| capclient-2 | 137 | 134 | 1 | 1 | 1 | 1.5% |
| tutorials-1 | 261 | 254 | 1 | 0 | 6 | 0.4% |
| tutorials-2 | 57 | 56 | 0 | 0 | 1 | 0.0% |
| connectors | 230 | 229 | 0 | 0 | 1 | 0.0% |
| platform | 251 | 246 | 1 | 3 | 1 | 1.6% |
| pdf-best-practices | 194 | 190 | 0 | 1 | 3 | 0.5% |
| pdf-architecture | 168 | 160 | 3 | 1 | 4 | 2.4% |
| pdf-features-1 | 84 | 82 | 0 | 0 | 2 | 0.0% |
| pdf-features-2 | 105 | 103 | 0 | 0 | 2 | 0.0% |
| pdf-features-3 | 52 | 52 | 0 | 0 | 0 | 0.0% |
| pdf-admin | 105 | 100 | 0 | 2 | 3 | 1.9% |
| pdf-integration-server | 142 | 137 | 3 | 2 | 0 | 3.5% |
| pdf-reporting-1 | 189 | 182 | 3 | 1 | 3 | 2.1% |
| pdf-reporting-2 | 101 | 96 | 0 | 3 | 2 | 3.0% |
| **All lanes** | **6288** | **6113** | **21** | **59** | **95** | **1.3%** |

## 4. Faults found in the method and fixed

- **Pages cut short.** The first copy dropped everything after the first sub-topic of a
  page. A spot check against the live release notes caught it. A quarter of the Advanced
  Studio text had been lost, in 244 of its pages (353 pages across all 2026.4 help sets).
  The tool was fixed, the completeness ratio added, everything copied again and the one
  lane already read was redone.
- **Readers overstating.** Critics found readers turning "recommended" into "must" and one
  sample's behaviour into a rule. Later readers got an explicit rule against it.

## 5. Known weak spots

- 803 of 1,772 topics were not claim-checked. Expect a similar error rate there.
- Icons: the help draws icons as font characters, and some images carry no text. Table
  cells that held only an icon were repaired on 21 pages; on 26 other pages the icon is
  still missing and only the text beside it remains. Icons inside sentences are missing;
  there the action is named in words. Diagrams and screenshots were not read.
- PDF tables: long column names wrap across lines in the PDFs. Rebuilt names are marked
  "verify in the database".
- 2026.1 to 2026.3 were audited through their release notes only.
- The API documentation has two editions. The `latest` edition was copied; it leaves out
  deprecated methods. The `fullbuild` edition was not copied.
- Readers and critics logged about 715 gaps and oddities. Several dozen are places where
  two official pages contradict each other (31 worded as a contradiction outright; a wider
  word search finds 77).

## 6. Baseline: an agent without the skill

Ten realistic tasks with 46 checkable assertions were given to Claude Sonnet with no
documentation and no tools. A separate grader scored each answer against the checked notes
and listed every claim a developer would act on.

| Case | Checks passed | Invented names | Wrong facts | Could not be confirmed |
|---|---|---|---|---|
| Authenticate and create a job by API | 3 of 6 | 1 | 4 | 2 |
| C# activity script | 0 of 5 | 1 | 2 | 2 |
| Custom .NET on a cloud tenant | 1 of 4 | 3 | 3 | 2 |
| Create a process by API or MCP | 1 of 6 | 5 | 0 | 4 |
| Move a solution from dev to test | 0 of 6 | 5 | 5 | 3 |
| Form JavaScript | 0 of 4 | 1 | 2 | 2 |
| MCP on 2026.3 against 2026.4 | 1 of 6 | 1 | 0 | 1 |
| Validation rule not firing | 0 of 2 | 2 | 2 | 1 |
| XOR and sub-process versions | 0 of 3 | 1 | 2 | 0 |
| Generative AI activity after export | 2 of 4 | 1 | 0 | 3 |
| **Total** | **8 of 46 (17%)** | **21** | **20** | **20** |

What went wrong without the skill: plausible names in place of real ones (it wrote
`LoginUser`, `CreateProcess`, `DesignService`, `GetTask`, `Form.getFieldValue` and
`Variables["..."]`; the real names `LogOnWithPassword2`, `PackageService`, `TakeActivity`,
`Forms.SDK.GetControlValue` and `sp.InputVariables` never appeared), product rules missed
or stated the other way round, invented settings, no knowledge of the built-in MCP server,
Copilot, GitHub integration, deployment servers and schedules or XPDL import, and hedging
in place of facts.

Limits of this baseline: one model, one run per task, and not the model GitHub Copilot
uses. The grader found nine assertions too loose or resting on something other than the
documentation, so the answer key was tightened (now 47 assertions). Regraded on that key,
the same answers score **7 of 47 (15%)**. That is the figure a run with the skill is
compared with. It shows the direction; it is not a benchmark.

## 7. Where the evidence lives

The audit's working files (the text copy of the documentation, the lane plans, the note
files, the critic logs and the baseline answers) stay on the maintainer's machine and are
not in this repository, because the copy is Tungsten's text and may not be redistributed.
What this repository carries is the result: the reference files, each topic with links to
the official pages. To rebuild the evidence for a new version, follow
`docs/update-procedure.md`.
