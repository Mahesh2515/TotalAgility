# Documentation contradictions and gaps: release notes

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Release notes 2026.1 to 2026.4

Source set: 2026.1/ReleaseNotes help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/); 2026.2/ReleaseNotes help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/); 2026.3/ReleaseNotes help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/); 2026.4/ReleaseNotes help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/)

- System requirements pages of all four releases only point to the Technical Specifications document; no requirement values are in the release notes. Not stated in the docs here: supported SQL Server, .NET, browser versions (except .NET 8 for Reporting Server, Visual C++ 2017 - 2026, and Chrome/Edge for multi-screen undock).
- Security enhancements pages of all four releases are generic with no items; security fixes appear only in resolved issues (2026.4).
- The 2026.1 revision history dates the initial 2026.1 release notes December 11, 2024, which cannot be right for a 2026.1 release.
- Build-number wording differs: 2026.1 and 2026.2 say the last three digits are the build number; 2026.3 and 2026.4 say the last two digits.
- 2026.1 says **Max Sync Processing Duration In Seconds** is on the Web, Core Worker and Transformation Server tabs; 2026.4 resolved issue 2254393 says it was wrongly listed under the Web tab in the Configuration Utility Guide.
- 2026.3 upgrade path (via base 2026.1) is stated; 2026.4 pages do not state an upgrade path.
- 2026.2 general enhancements has a stray sentence ("Disabling this option helps avoid repetitive prompts during login") under token-consumption logging; it belongs to the federated session override prompt item.
- 2026.4 resolved issues: 2252646 is listed twice; its solution (LF line endings) does not match its description (PDF portfolio attachment); 2253849's solution (job activity filter) does not match its description (HTTP 400 handling); 2262081 is used both for a Kodak flatbed fix and for an unauthenticated-access fix; 2250300's text contains a stray "2250301".
- 2026.3 data model length item: the heading says field name limit, the body says data model names.
- 2026.3 resolved issue ID 224820 has only six digits (others seven).
- 2026.3 known issues 2247638/2247635 (.NET 8 for Reporting Server) are listed as resolved in 2026.4. Known issue 2235223 (Auto Upgrader via FTP) persists from 2026.2 to 2026.4.
- 2026.1 known issue 2202685: installed versions show as 26.1.0.0 in Control Panel for some components.
- Patch builds are referenced only in resolved issues (e.g. 2026.1.2.24177.204, 2026.2.1.0.140, 2026.2.3, 2026.3.1); their release notes are not in this lane.
- No page in this lane addressed an AI or contained instructions to the reader.
