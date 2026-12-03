# Reporting data: Reporting service

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 2: Tungsten Reporting for the Capture Client
- Chapter 3: Reporting service performance improvement
- Chapter 4: TotalAgility Reporting database replication and growth thresholds

## Chapter 2: Tungsten Reporting for the Capture Client
Tungsten Reporting records usage (scanning, review, validation, verification, import, export) to track system and user efficiency. The server records Capture Client activities and sends them to the reporting library whenever a reportable activity occurs.
- Recorded: all document and page editing, including from custom .NET activities. Document actions: Create, Delete, Override/restore document problem, Reject/unreject document. Page actions: Annotate/Remove annotation, Delete, Rotate.
- Special labels: page creation by scan or import is recorded as Page scan; moving a document (within or across folders, or moving a folder with a document) is a Document move; moving pages within/between documents, splitting with the `MovePages` parameter, or combining documents is a Page move.
- Validation and Document Review keep separation statistics (correct, wrong, missing splits), reported on activity completion.
- Keystrokes: counted per document and per field; on Complete, documents with positive key counts go into the event data and the counter resets to zero. Folder-operation keystrokes are not reported.
| Counted on document | Counted on field | Not counted |
|---|---|---|
| Field navigation (Tab, Up/Down Arrow); keys on read-only/disabled fields; keys that change a document field; keys on the Document Type field; Enter pressed to bring focus back from Navigator/Image View/Thumbnails/Current Error panels | Confirmation keys (Enter, Ctrl+Enter to force validation); keys bringing focus from those panels to the active field (except Enter); all other keys sent to a field (also counted on document) | Keys on the Folder and Activities tabs; Alt, Shift, Ctrl, Print Screen |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 3: Reporting service performance improvement
Reporting service performance drops as data accumulates in the Staging and Warehouse databases. Hardware guidance:
| Change | Effect |
|---|---|
| More CPUs on the Reporting service machine | No effect (Reporting service is single-threaded) |
| More CPUs for SQL Server | Slight improvement, mainly when SQL serves many applications |
| Bigger disk for Reporting databases | No performance gain |
| Faster disk I/O for Reporting databases | Improves performance regardless of database size |
| More RAM on SQL Server | Avoids major degradation as databases grow (for Reporting 7.10 mainly the Warehouse database) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 4: TotalAgility Reporting database replication and growth thresholds
Reporting uses two databases, Staging and Warehouse (on-premise defaults `TotalAgility_Reporting_Staging` and `TotalAgility_Reporting`). On-premise multi-tenant: one database per tenant holding both Staging and Warehouse tables.
- Replication: create the Reporting databases on the target server (run the installer with the create-databases-only option), and exclude the temporary tmp_ tables (about 39 listed, for example `tmp_batch_edit`, `tmp_doc_dim`, `tmp_field_dim`, `tmp_workstation`) from the publication articles. Sample scripts `Replication_Reporting_Staging.sql` and `Replication_Reporting_Warehouse.sql` ship under `\\TotalAgility\TotalAgilityInstall\DatabaseScripts\SQL Server\Reporting`.
- Database growth: monitor Reporting table growth with a custom Microsoft SQL Agent job; the job query has parameters for warning thresholds. Example under `TotalAgilityInstall\DatabaseScripts\SQL Server\Reporting\DB Growth Scripts`.
**Gotchas:** this is the only database-growth guidance in the guide; no retention or purge policy for Reporting data is described.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
