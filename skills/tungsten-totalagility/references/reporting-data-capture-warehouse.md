# Reporting data: Capture warehouse

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Reporting data warehouse: scope, access and conventions (Reporting Tables guide)
- Predefined dimension tables (date, time, product, recognition status, actions)
- Batch (root folder) dimensions: batch_dim, batch_class_dim
- Document, page and path dimensions: doc_dim, page_dim, path_dim, doc_class_dim
- Classification and extraction dimensions: tsf_class_dim, group_value_dim, ta_classif_group_dim, ta_categories_dim
- Who, where and with what: user_dim, station_dim, machine_dim, mod_dim, reject_note_dim
- Field dimensions: field_dim, field_column_dim
- Session snapshot facts: batch_sess_snapshot_fact, doc_sess_snapshot_fact
- Accumulative facts: batch_accum_fact, doc_accum_fact, field_accum_fact
- Audit and change facts: object_audit_fact, event_data_dim, field_changes_fact, batch_field_fact
- Reporting views: purpose, access and conventions (Reporting Views guide)
- Audit-runtime views (batches, documents, pages, operator sessions)
- Operational performance views: general, system and operator
- Transformation accuracy and timing views (classification, separation, recognition, extraction)
- Helper views (internal)
- Sample report queries and local-time conversion

## Reporting data warehouse: scope, access and conventions (Reporting Tables guide)
The Reporting Tables guide documents the dimension (`_dim`) and fact (`_fact`) tables of the TotalAgility Reporting data warehouse. These tables hold Capture Client activity data (batches = TotalAgility root folders, documents, pages, fields, sessions), filled by the Reporting ETL (Extract/Transform/Load) run by the Reporting Server.
**Where:** databases `TotalAgility_Reporting` (dimension and fact tables) and `TotalAgility_Reporting_Staging` (staging tables `wsa_retention_stamp`, `wsa_messages`, `kfx_db_version`, `existing_id_values`, `etl_agent`). `etl_job` and `etl_job_details` are listed under `TotalAgility_Reporting`, and `kfx_db_version` appears in both lists.
| Item | Stated rule |
|---|---|
| Read access | database role `kfx_advanced_reader` (read only) |
| Write access | database role `kfx_etl` |
| Time zone | all date and time values are UTC |
| Direct access | these are the only database tables for which direct read-only access is permitted |
| Deployment | tables are for TotalAgility on-premise use only; no database access in the TotalAgility Azure environment |
| Unknown foreign keys | every dimension maintained by the Reporting Server has an extra row with primary key -1; a foreign key of -1 means not yet known (for example `export_date_key` = -1 when a batch is not yet exported) |
| Date keys | `date_key` = Year * 10000 + Month * 100 + Day (for example 20150222) |
| Time keys | `time_key` = Hours * 10000 + Minutes * 100 + Seconds |
| `etl_job_key` | used internally; points to the last ETL session that changed the row (-1 on predefined tables) |
| `product_key` | currently all TotalAgility-related activities have `product_key` equal to 2 |

Join pattern: fact tables hold measures plus foreign keys (date keys to `date_dim`, time keys to `time_dim`, `user_key` to `user_dim`, `station_key` to `station_dim`, `mod_key` to `mod_dim`, `batch_key` to `batch_dim`, `doc_key` to `doc_dim`, `page_key` to `page_dim`, `field_key` to `field_dim`). Columns starting with dt_ hold a date and time in SQL DateTime format; some pair with a date key / time key (for example `dt_action_time` with `date_key` / `time_key` on `object_audit_fact`), others have no key pair (for example `dt_last_change`, `dt_last_access`).
**Gotchas:** the preface's full table list names tables that have no description in the guide (`doc_export_fact`, `tmp_delete_doc_dim`, `retention_stamp`, `etl_job`, `etl_job_details` and the staging tables). Many identifiers come from the Capture API objects (`IBatchInfo`, `IDocument`, `IField`, `IEdit`, `IBatchSession`, `ISessionInfo`); the guide uses these to say where a value comes from.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Predefined dimension tables (date, time, product, recognition status, actions)
Filled by the database creation script, not by the ETL.
| Table | One row is | Key / notable columns |
|---|---|---|
| `date_dim` | a calendar date, 2009-01-01 to 2050-12-31 | `date_key`, `full_date`, `calendar_year`, `month_number_of_year`, `ym` (YYYYMM), `day_number_of_month`. Most fact tables reference it |
| `time_dim` | a time of day at 1-second granularity | `time_key`, `hour_of_day`, `min_of_hour`, `second_of_min`, `hh_mm_ss`, `full_time` |
| `product_dim` | a product that writes reporting records (TC, TT, TFS added by the script) | `product_key`, `product_text`, `product_descr`. If a new Tungsten Automation product is integrated with Reporting this table must get a matching row |
| `field_recog_status_dim` | a Transformation field recognition status | `field_recog_status_key`, `field_recog_status_name`, and the flag columns `valid_corr_num`, `valid_incorr_num`, `invalid_corr_num`, `invalid_incorr_num` (1 or 0, used like a bit field) |
| `object_action_dim` | an audit event type (event code) | `object_action_key`, `object_action_name` |

`field_recog_status_key` values: 1 valid and correct (extracted confidently, not changed in validation); 2 valid and incorrect (confident, changed in validation); 3 rejected and correct (not confident, not changed); 4 rejected and incorrect (not confident, changed); 5 unknown (no validation data yet).

`object_action_key` event codes that are in use (codes marked "not currently used" omitted):
| Range | Codes |
|---|---|
| Page 100xx | 10001 page scan, 10002 page move, 10003 page delete, 10004 page export, 10007 page replace, 10009 page rotate, 10010 page reject, 10011 page unreject, 10014 page annotate, 10015 page move out of batch, 10016 page move into batch, 10017 delete annotation from page |
| Document 200xx | 20002 doc move, 20003 doc delete, 20004 doc export, 20005 doc create via split, 20006 doc delete via merge, 20007 doc reject, 20008 doc unreject, 20009 sugg class change, 20010 sugg class accept, 20011 conf class change, 20013 doc copy, 20014 doc lost pages by split, 20015 doc gained pages by merge, 20016 doc create, 20018 doc move out of batch, 20019 doc move into batch, 20021 override document problem, 20022 restore document problem, 20023 doc system classified, 20024 pages moved between docs, 20025 capture complete |
| Batch 300xx | 30001 batch create, 30002 batch delete, 30003 batch open (interactive), 30004 batch close (interactive), 30006 batch timeout, 30007 batch export, 30008 batch open (not interactive), 30009 batch close (not interactive) |
| Other | 50001 delete document field row, 60001 manual field changed, 60002 single field change (internal, field change history) |
Not used: 0, 1, 2 (logon/logoff), 10008, 10012, 10013, 10018, 20001, 20012, 20017, 20020, 30005, 40001 to 40006.
**Gotchas:** in these docs "batch" means the TotalAgility root folder (for example 30001 = root folder is created; 30003 = opened in an attended activity, 30008 = in an unattended activity).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Batch (root folder) dimensions: batch_dim, batch_class_dim
| Table | One row is | Key columns and joins |
|---|---|---|
| `batch_dim` | the latest known state of one batch (TotalAgility root folder); updated on create, session open/close and batch edit actions | `batch_key` (internal), `batch_id` (from IBatchInfo.Id), `batch_name`; `batch_class_key` to `batch_class_dim`; create, export, delete and last-processing date/time keys to `date_dim`/`time_dim`; `create_station_key`, `create_user_key` and last-processing station, user and module keys (to `station_dim`, `user_dim`, `mod_dim`; names rebuilt from a line-wrapped PDF, verify in the database: last_proc_station_key, last_proc_user_key, last_proc_mod_key); `batch_state`; `batch_priority`; `batch_descr`; `is_exported`, `is_deleted` |
| `batch_class_dim` | a batch class seen in a batch event | `batch_class_key`, `batch_class` (IBatchInfo.Class), `batch_class_descr`, `product_key` |

`batch_state` values (also in `batch_sess_snapshot_fact`): 2 Ready (ready for the next module), 32 Error, 256 Deleted (deleted in this session).
**Gotchas:** a time stamp on each action reported by the API guarantees that `batch_dim` holds the latest information. The export date is documented as set when the Export module closes the batch with status Deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Document, page and path dimensions: doc_dim, page_dim, path_dim, doc_class_dim
| Table | One row is | Key columns and joins |
|---|---|---|
| `doc_dim` | latest known status of one document | `doc_key`, `doc_id` (natural key, IDocument.Id); initial class from the classification session (name rebuilt from a line-wrapped PDF, verify in the database: initial_doc_class_key) and `doc_class_key` (latest) to `doc_class_dim`; initial and reviewed Transformation class (`tsf_class_key`) to `tsf_class_dim`; `group_value_key` to `group_value_dim`; `path_key` to `path_dim`; create, export, last-processing, classified and reviewed date/time keys; `review_user_key`; `display_name`; flags `is_exported`, `is_deleted`, `is_sys_classified`, and a flag set to true when the document's batch is marked as completed (name rebuilt from a line-wrapped PDF, verify in the database: is_processing_completed); positions in root folder and nearest subfolder |
| `page_dim` | latest known status of one page | `page_key`, `page_id`, `original_page_id` (ID in another Tungsten product if the page was exported from it; lets you track page history across products); `doc_key` and `batch_key` of the current owner (-1 if none); `in_doc_position`; initial and current `tsf_class_key`; create, last-processing, classified and reviewed keys; `is_exported`; `doc_key_sys_clsf` (owner document at last system classification) |
| `path_dim` | a folder path a document lives in, composed of root folder and subfolder names | `path_key`, `root_folder_id`, `full_path_wo_closest` (format Root\Subfolder\SubSubfolder), closest subfolder name `path_closest_subfolder` (split in the column list, but spelled whole in the `full_path` description, so confirmed), `full_path` (natural key), `dt_last_access` (updated when a processed document belongs to the path) |
| `doc_class_dim` | a document class name (TotalAgility document type) met in a batch close event | `doc_class_key`, `doc_class` (IDocument.Class), `product_key` |

**Gotchas:** `is_exported` on a document or page is set only if it is part of a completely exported batch. Document `create_date_key` is set from IEdit.CreateDocument or IEdit.SplitDocument; page creation comes from the first ScanPage or CopyDocument.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Classification and extraction dimensions: tsf_class_dim, group_value_dim, ta_classif_group_dim, ta_categories_dim
| Table | One row is | Key columns and joins |
|---|---|---|
| `tsf_class_dim` | a Transformation class name (TotalAgility document type / extraction group type) | `tsf_class_key`, `tsf_class`, `ta_document_type_id`, document group name, version and ID, category key to `ta_categories_dim`, `class_group_version` (natural key = class + group name + group version), `product_key` |
| `group_value_dim` | a Transformation group value | `group_value_key`, `group_value` (IDocument.GroupValue) |
| `ta_classif_group_dim` | a classification group (version) | `classification_group_key`, `classification_group_name`, `classification_group_id`, `classification_group_version`, `classif_group_cat_key` to `ta_categories_dim`, `classification_group_id_vers` (natural key) |
| `ta_categories_dim` | a TotalAgility category | `category_key`, `category_id`, `category_name` |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Who, where and with what: user_dim, station_dim, machine_dim, mod_dim, reject_note_dim
| Table | One row is | Key columns |
|---|---|---|
| `user_dim` | a user from batch or admin sessions | `user_key`, `user_logon_name` (ISessionInfo.UserId), `user_fullname`, `user_type` (always 2 for TotalAgility), `logon_name_type` (natural key) |
| `station_dim` | a Capture station, or the server when station data is not available or the action runs on the server | `station_key`, `station_name`, `site_id` (always 0 for TotalAgility), `site_name`; natural key = station name + site ID |
| `machine_dim` | a computer (with domain) that sent information | `machine_key`, `machine_name` |
| `mod_dim` | a module, or an export connector used to export documents | `mod_key`, `mod_type` (0 = normal module, 2 = export connector), `mod_name`, `mod_id`, `mod_id_type` (natural key) |
| `reject_note_dim` | a distinct reject note text from a document or page reject | `reject_note_key`, `reject_note` (truncated if longer than 255 symbols) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Field dimensions: field_dim, field_column_dim
| Table | One row is | Key columns |
|---|---|---|
| `field_dim` | a known document or batch field name | `field_key`, `field_name` (IField.Name or IBatchField.Name) |
| `field_column_dim` | a known table field column | `field_column_key`, `field_column_name` |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Session snapshot facts: batch_sess_snapshot_fact, doc_sess_snapshot_fact
Use these for per-session (per activity) throughput, duration and correction measures.
| Table | One row is | Joins | Main measures |
|---|---|---|---|
| `batch_sess_snapshot_fact` | one IBatchSession.Close call: in TotalAgility each activity completed or canceled, or each SDK call completed outside the Capture Client forms | `mod_key`, `station_key`, `user_key`, `batch_key`, start and end date/time keys, `ta_job_id` (binary(16) TotalAgility job ID), classification group key | `session_type`, attended flag (name rebuilt from a line-wrapped PDF, verify in the database: is_attended_sess; 1 if attended), `batch_state`, `sess_duration_sec`, documents created/deleted/completed, pages scanned/replaced/deleted/added, `key_strok_num`, class changes and accepts, split point counts, rule failure and problem counts, `docs_num`, `pages_num`, `ms_in_class_sep` (Transformation only) |
| `doc_sess_snapshot_fact` | one document in one IBatchSession.Close call | `batch_sess_snapshot_key` to `batch_sess_snapshot_fact`; `mod_key`, `station_key`, `user_key`, `batch_key`, `doc_key`, end date/time keys | `session_type`, `key_strok_num`, `ms_in_ocr`, `ms_in_extr`, `ms_in_class`, total processing milliseconds, `is_confly_classified`, `class_confidence_perc`, `page_num`, `field_num` |

`session_type` is a bit field: 1 Recognition, 2 Validation, 4 Classification, 8 Tungsten Transformation Correction, 16 Tungsten Transformation Document Review (5 = recognition + classification).
**Gotchas:** keystrokes are counted per field (IField.KeyStrokes) or per document, not both; when field-level counts exist the document-level count is ignored. `sess_duration_sec` runs from OpenBatch or CreateBatch to Close. The folder split/merge/created/deleted counters are not used, deprecated and will be deleted in further releases. `field_num` applies only to modules that provide field-level information. Where the `batch_sess_snapshot_fact` counters come from: documents created = count of IEdit.CopyDocument, CreateDocument and SplitDocument calls; documents deleted = IEdit.DeleteDocument and MergeDocument calls; documents completed = documents with IsCompleted = true in IBatchSession.Close; pages scanned = IEdit.ScanPage and CopyPage calls plus NewPages in CopyDocument; `pages_deleted_num` = IEdit.DeletePage calls plus DeletedPages in DeleteDocument; correct/wrong/missed split points come from ISeparation in IBatchSession.EndDocumentReview; unclassified documents and batch/document/folder rule failures and problems come from IRules in IBatchSession.StartDocumentReview; `pages_added_num` and `docs_added_num` count pages or documents scanned, copied or moved from another batch. The classification group column (name rebuilt from a line-wrapped PDF, verify in the database: ta_classification_group_key) is documented as referencing "ta_classification_groups" (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Accumulative facts: batch_accum_fact, doc_accum_fact, field_accum_fact
Life-of-object totals that sum counters over several module sessions.
| Table | One row is | Joins | Notes |
|---|---|---|---|
| `batch_accum_fact` | one batch over its life | `batch_key` | `docs_num`/`pages_num` from the last close; `end_to_end_sec_num` (creation to last close); `processing_sec_num` (sum of `sess_duration_sec`); other counters summed from `batch_sess_snapshot_fact` |
| `doc_accum_fact` | one document over its life | `batch_key`, `doc_key` | OCR/extraction/classification milliseconds and keystrokes summed from `doc_sess_snapshot_fact`; `page_num`, `field_num` and classification confidence from the last record |
| `field_accum_fact` | one index field of a document (unique per document ID + field name + row number) | `batch_key`, `doc_key`, `field_key`, `field_column_key` (-1 for non-table fields), `group_value_key`, recognition status key to `field_recog_status_dim`, extraction and manual session keys to `batch_sess_snapshot_fact` | `field_value` (current), `original_value` (recognized), field recognition confidence from the last recognition session (name rebuilt from a line-wrapped PDF, verify in the database: field_confidence_perc), `chars_recognized_num` (length of `original_value`; split in the tables guide, confirmed by the spelling in `v_field_acc`), `chars_validated_num`, `key_strok_num`, `is_sys_extracted`, `dt_last_recog`, `dt_last_valid`, `dt_last_correc`, `dt_last_review`, `dt_last_class`, `dt_last_sess`, `field_tbl_index` |

**Gotchas:** `field_accum_fact` rows are deleted when a document loses the field (reclassification, or rows removed from a table field). The recognition status starts at 5 and is set in the validation session from IField.IsValid (valid) and IField.IsChanged (correct when false). The extraction and manual session keys are inherited on document split when the field is copied.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Audit and change facts: object_audit_fact, event_data_dim, field_changes_fact, batch_field_fact
| Table | One row is | Joins and columns |
|---|---|---|
| `object_audit_fact` | one audited batch-edit event (batch create/delete/export/open/close and explicit IEdit calls); rows are never updated | `batch_key`, `doc_key`, `page_key` (each -1 if not involved), `date_key`, `time_key`, `dt_action_time`, `user_key`, `mod_key`, `station_key`, `machine_key`, `object_action_key` (event code, see `object_action_dim`), `reject_note_key`, `export_mod_key` (export connector in `mod_dim`), `is_interactive`, `sequence_num`, `comments` (for a split: the page range), `event_data_key` to `event_data_dim` |
| `event_data_dim` | extra parameters for one audit event | `event_data_key`, `event_param1`, `event_param2`, `event_param3`, `doc_sess_snapshot_key` (always filled with the matching document session) |
| `field_changes_fact` | one manual field change (only filled if the module provides this on batch session complete) | `field_change_key`, `object_audit_key` (event with `object_action_key` 60001), `doc_sess_snapshot_key`, `field_key`, `field_column_key`, `field_tbl_index`, `field_old_value`, `field_new_value` |
| `batch_field_fact` | one batch + batch field name + value | not used by TotalAgility; deprecated and will be deleted |

Meaning of the event parameters by event code:
| Event (code) | event_param1 | event_param2 | event_param3 / other |
|---|---|---|---|
| System classified (20023) | previous type key in `tsf_class_dim` or -1 | classified type key | confidence percentage, positive if confident, negative if not |
| Split (20005) | previous document in `doc_dim` | new document | 1 if system classified at split; page range in the comment; first page in `page_key` |
| Merged (20006) / pages moved (20024) | previous document | destination document | page range in the comment, such as "(2,4)-(1,3)" |
| Suggested class changed (20009) / confident class changed (20011) | previous type | new type | |
| Suggested class confirmed (20010) | document type | | |
| Document or page rejected (20007, 10010) | | | `reject_note_key` in `object_audit_fact` |
| Page deleted (10003) | page number | | |
| Fields changed (60001) | number of fields | number of keystrokes | |
| Document exported (20004) | | | `export_mod_key` = connector |
| Delete row in table field (50001) | reference to the table field in `field_dim` | | |
| Document deleted by retention (20026) | none | | |
**Gotchas:** code 20026 (document deleted by retention) appears in the event table but not in the `object_action_dim` code list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf

## Reporting views: purpose, access and conventions (Reporting Views guide)
Tungsten Reporting ships sample views over the reporting tables, meant as the base for custom reports; each view's description names the old Tungsten Capture or Transformation report it replaces.
| Item | Stated rule |
|---|---|
| Roles | report authors should be granted `kfx_reader` or `kfx_advanced_reader`; with either they can copy a view's query, change it and test it as a report query |
| Deployment | on-premise only; no database access in the TotalAgility Azure environment |
| Time | all timestamps are UTC; converting to local time and grouping is the report author's job |
| Filtering | every view with dates also carries `date_key` / `time_key` style keys to `date_dim` and `time_dim`; these keys are indexed, so filter by them when filtering by day or time |
| Keys | `date_key` = day + month * 100 + year * 10000 (2012-10-31 = 20121031); `time_key` = second + minute * 100 + hour * 10000 (0 to 235959) |
| Primary key | columns that form a view's primary key are underlined in the original (lost in the text conversion) |
| Grouping | most views say the report author is responsible for additional grouping and summarizing |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Audit-runtime views (batches, documents, pages, operator sessions)
| View | One row is | Key columns |
|---|---|---|
| `v_batch_audit` | one completed batch (replaces the Capture Batch Summary report) | `batch_id`, `batch_name`, `create_date_time`, `batch_class`, `processing_time`, `end_to_end_time`, `docs`, `pages` |
| `v_doc_audit` | one completed document (replaces Document Summary); carries audit events | `doc_id`, `event_time`, `sequence_num`, `action_id`, `action_name`, `is_interactive` (0 automatic, 1 interactive), `user_logon_name`, `station_name`, `mod_name`, `machine_name`, `export_mod`, `reject_note`; optional event types: listed codes 20001 to 20016 and 20018 to 20026 |
| `v_page_audit` | one page in a completed document, with page events | `page_id`, `event_time`, `action_id`, `site_name`, `station_name` (scanner name for TFS page create events), `reject_note`; optional event types: listed codes 10001 to 10004, 10007 to 10017, and 10019 |
| `v_page_audit_compare` | one completed batch: pages scanned, deleted, exported | `batch_key`, `batch_id`, `pages_scanned`, `pages_deleted`, `pages_exported`, `full_date` (export date) |
| `v_batch_completion` | the current status of every batch | `batch_id`, `is_deleted`, `numeric_state` (2 Ready, 256 Deleted), `mod_name` (last module), `last_proc_time` |
| `v_op_audit` | one interactive batch open or close event (30003, 30004) | `user_logon_name`, `batch_id`, `action_id`, `action_time`, `station_name`, `mod_name` |
| `v_tsf_user_perf` | one attended session on a document with index fields (Capture edit user performance) | `user_key`, `doc_key`, `batch_key`, `key_strok`, `field_num`, `sec`, `full_date` |
| `v_tsf_user_perf_by_mod` | one attended batch session (time per user per module) | `user_key`, `mod_key`, `mod_name`, `sec` |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Operational performance views: general, system and operator
General views underpin several report types (Module Productivity, System Throughput by Module / Day / Day by Module, Operator Productivity Summary and by Module, Transformation Performance per Module, Transformation Server Performance).
| View | One row is | Key columns and joins |
|---|---|---|
| `v_batch_session` | one completed batch session | `mod_key`, `user_key`, `batch_key`, `end_date_and_time`, `docs_compl_num`, `key_strok_num`, `sess_duration_sec`, `pages_num`, `docs_num`, `ms_in_class_sep`, `batch_sess_snapshot_key` (join to `v_doc_session`, for example to count distinct documents) |
| `v_doc_session` | one completed document session | `doc_sess_snapshot_key`, `batch_sess_snapshot_key`, `doc_key`, `mod_key`, `ms_in_ocr`, `ms_in_extr`, `ms_in_class`, `doc_sess_duration_ms` |
| `v_pages_scanned` | one batch session (replaces Pages Scanned) | `full_date`, `site_name`, `station_name`, `pages_scanned_num` |
| `v_op_prod_by_mod_details` | one batch session with operator detail (US-WrkMgt03, US-WrkMgt05) | `op`, `batch_key`, `mod_name`, `start_time`, `end_time`, `distinct_docs`, `processing_time`, `avg_time_per_dist_doc` |
| `v_op_prod_by_batch_summary` | one batch + operator (US-WrkMgt04) | `user_logon_name`, `batch_key`, `sesss` (number of batch sessions), number of used modules (printed as "mo ds"; name rebuilt from a line-wrapped PDF, verify in the database: mods), `sum_docs` (completed documents), `distinct_docs`, `processing_time`, `avg_sess_time`, `avg_mod_time`, `distinct_doc_time` (average time per document), `batch_create_time` (with `date_key` / `time_key` matching it) |
| `v_sla_monitoring` | one batch: end-to-end time (to completion, or to the last event if not completed), completion status, counts, class, creating station and operator | `batch_id`, `time_created` (creation time of the oldest document), `is_exported`, `batch_state`, `scan_user`, `create_user_key`, `scan_station`, `create_station_key`, `end_to_end_sec_num`, `docs_num`, `pages_num` |
| `v_sla_monitoring_bf` | same as `v_sla_monitoring` plus a batch field value | adds `field_value` |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Transformation accuracy and timing views (classification, separation, recognition, extraction)
The completed-only scope is stated per view (in the grain column below); `v_field_confidence` and `v_recog_acc_by_field` say nothing about completion.
| View | Grain | Measures |
|---|---|---|
| `v_tsf_class_vs_review` (US-CRA01) | one page, completed batches | `initial_tsf_class` (classification session) vs `tsf_class` (review session), `op` / `review_user_key`, `review_date`, `classify_date`, `is_confly_classified`, `class_confidence_perc` |
| `v_tsf_class_acc` | one completed document | `corr_and_conf`, `corr_and_unconf`, `incorr_and_conf`, `incorr_and_unconf` (1/0 flags), `class_date_time`, `group_value` |
| `v_tsf_sep_acc_by_batch_class` | one completed batch | `corr_splits`, `wrong_splits`, `missed_splits`, `is_corrly_split` (0 if any wrong or missed split) |
| `v_field_acc` (US-CRA04) | one named field per completed batch | `chars_recognized_num`, `chars_validated_num`, `chars_changed_num`, `chars_changed_perc` |
| `v_field_confidence` (US-CRA05) | one index field (several rows per name for table fields) | `recognition_date`, `batch_class`, `doc_class`, `chars_conf_perc` |
| `v_tsf_statistics` | one completed document (daily statistics) | `group_value`, `doc_key`, `page_num`, valid/rejected correct/incorrect field counts, `field_num` |
| `v_recog_acc_by_batch` | batch + field name (completed documents only) | `field_valid_corr_perc`, `field_valid_incorr_perc`, `field_rejected_corr_perc`, `field_rejected_incorr_perc`, `field_total_num` |
| `v_recog_acc_grouped` | group value + field name (completed documents only) | field counts by status |
| `v_recog_acc_by_field` | batch class + field name (aggregated data) | `field_invalid_corr_perc`, `field_invalid_incorr_perc` and the valid percentages |
| `v_recog_acc_by_batch_grouped` | batch ID + group value (works for completed documents) | `valid_corr`, `valid_incorr`, `invalid_corr`, `invalid_incorr`, `field_num`, `doc_num`, `page_num` |
| `v_field_recog_acc_grouped` | batch ID + group value + field name (works for completed documents) | the same four counts and `field_num` |
| `v_tsf_extr_acc_grouped` | batch + group value + field name (works for completed documents) | `fields`, `characters`, `valid_corr_fields`, `valid_incorr_fields`, `invalid_corr_fields`, `invalid_incorr_fields` |
| `v_recog_timing_by_batch` | one completed batch | `doc_num`, `page_num`, `sec_in_ocr`, `sec_in_extr` |
| `v_recog_timing_grouped` | one completed document | `batch_class`, `group_value`, `sec_in_ocr`, `sec_in_extr` |
| `v_doc_volume_by_batch` | one completed document | `doc_num`, `page_num` |
| `v_doc_volume_grouped` | per batch, by group value (works for completed documents) | `doc_num`, `page_num` |
**Gotchas:** `v_field_acc` computes changed characters with a Levenshtein distance in the `fn_chars_changed` function for every field, so the docs warn the query may be slow. `v_recog_acc_by_batch` is based on field detail data that is only kept in the database for a limited time (how long is not stated in the docs).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Helper views (internal)
Some views are for internal use and their backward compatibility is not guaranteed: `v_batch_duration_hlp` (batch summary for batches with scanned pages), `v_dist_docs` (distinct documents in all document sessions), `v_field_chars_changed` (changed characters per field), `v_last_batch_event` (latest batch action), `v_object_audit_hlp` (used by other audit views), `v_open_batch_sess` (open batch sessions; not supported because data is reported only when a session completes), `v_batch_completed_hlp` (batches with documents marked Capture completed).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf

## Sample report queries and local-time conversion
The guide gives T-SQL samples (for MS SQL Server 2022) that group view data by local date. Local date from a UTC value:
```sql
CAST( SWITCHOFFSET(TODATETIMEOFFSET (date_time_utc,'+00:00'),
  DATENAME(TZoffset, SYSDATETIMEOFFSET()) ) as date) as date_local
```
For another time zone pass an explicit offset (for example `'+08:00'`) as the second argument of SWITCHOFFSET.
| Sample | Built on | Grouped by |
|---|---|---|
| Batch audit | `v_batch_audit` | batch class, day |
| TotalAgility user performance | `v_tsf_user_perf` | operator, day (keystroke rates per field, document, batch) |
| User performance per module | `v_tsf_user_perf_by_mod` | user, day, module |
| Module productivity | `v_batch_session` | module, day |
| System throughput | `v_batch_session` + `v_doc_session` | module, day |
| Operator productivity summary (and per module) | `v_batch_session` + `v_doc_session` | operator, day (or operator, module) |
| Module performance | `v_batch_session` | module, day |
| Server performance | `v_batch_session` + `v_doc_session`, filtered on `mod_name like 'TT Server%'` | day |
| Pages scanned | `v_pages_scanned` | day, station, site |
| Daily statistics | `v_tsf_statistics` | day, group value |
| Recognition timing by month / day | `v_recog_timing_grouped` | batch class, group value, month (month sample) / batch class, day (day sample) |
| Recognition accuracy by month / day | `v_recog_acc_by_batch_grouped` | batch class (, group value), month / day |
| Field recognition accuracy by month / day | `v_field_recog_acc_grouped` | batch class, field (, group value), month / day |
| Classification accuracy by month | `v_tsf_class_acc` | batch class, group value, month |
| Separation accuracy | `v_tsf_sep_acc_by_batch_class` | batch class, month created |
| Extraction accuracy by month / day | `v_tsf_extr_acc_grouped` | batch class, group value, field, month (month sample) / batch class, day, field (day sample) |
| Misclassified document types (US-CRA02, US-CRA03) | `v_tsf_class_vs_review` where `initial_tsf_class != tsf_class` | batch, operator, classes, dates |
**Gotchas:** count distinct documents by joining `v_batch_session` to `v_doc_session` on `batch_sess_snapshot_key`. Treat -1 date keys as "no date" (the misclassified sample maps `reviewed_date_key` -1 to NULL). Several samples are not runnable as printed (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf
