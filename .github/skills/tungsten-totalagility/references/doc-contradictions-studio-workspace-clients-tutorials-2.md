# Documentation contradictions and gaps: studio workspace clients tutorials (part 2)

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Tenant management system and devices help

Source set: 2026.4/TenantManagementSystem help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/); 2026.4/Devices help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/)

- LOST IMAGE: 2026.4/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_upgradeprocess.md: "Select  for the tenant" (expand icon missing, twice).
- LOST IMAGE: 2026.4/Devices/KFS_adminconsole/c_introadminconsole.md and c_usingkfsadminconsolewindow.md: Display Help and user name icons missing.
- LOST IMAGE: 2026.4/Devices/KFS_adminconsole/c_adminconsoletoolbars.md: the Button column is empty for every row (toolbar icons).
- LOST IMAGE: 2026.4/Devices/KFS_adminconsole/t_downloadingmfpsoftware.md, screens/c_downloadmfpclientsoftware.md, screens/c_devicesdownloadmfpclientsoftware.md: Accept and Close button icons missing.
- LOST IMAGE: 2026.4/Devices/KFS_adminconsole/t_addshortcutstoprofile.md, screens/c_associateddestinationsstab.md, screens/c_associateddevicestab.md, screens/c_deviceprofileassocshortcuttab.md: the add/remove arrow buttons are missing.
- t_createdbserver.md labels the login creator password row "Database Creator Password" (duplicate label).
- t_messageconnectorpools.md: the comparison table's second row repeats "Add additional Message Connectors to the existing pool"; from its content it describes creating a new pool.
- t_configtenantgensettings.md: retention lead-in says "TCM Packs", table says "KCM Packs". Password regex shown contains a stray space "(? =". Several reporting settings are described loosely (ETL wording).
- t_tenantactions.md: both the "activate all" and "deactivate all" bullets say Tenant Actions > Activate All Tenants; the individual activate procedure also starts from Activate All Tenants. Deactivate All Tenants is only named in the note.
- t_managemailconfig.md: placeholder list has `{DocAIStudioRLs}` while the warning names DocumentAIURLs; likely a typo; exact placeholder spelling is uncertain.
- t_manageusers.md: the password row is labelled "Confirm Password" twice; the Standard user type description says it can create, update, delete users, which differs from the "standard user can only view" statements on other pages.
- Core Worker profile table: **Archive delete retry interval (seconds)** has a copied description (thread pool name); its real meaning is Not stated in the docs.
- t_zerodowntimeupgradetms.md (2026.4 help) still uses the example "2026.1 only supports zero-downtime upgrade from 2025.2"; the supported source version for 2026.4 is Not stated in the docs.
- t_managesystemtaskoverview.md: menu says System Tasks Overdue; the dashboard list page calls it System Task Overdue; it also mentions clicking a bar in a chart though the dashboard is a table.
- c_perfortuning.md mentions `MaximumIngestImportThreads` once (per mailbox limit); not defined elsewhere; likely means `MaxConcurrentPolls`, but the docs do not say.
- Devices failed-job pages disagree slightly: t_definingaprocessforfailedjobs.md says True means the job fails permanently; the Advanced tab says True deletes the job and shows an error, False requeues it.
- mfp.ricoh.properties `sso.mapped.activedirectory.attributes` description is a copy of the domain description. Konica Minolta `resolution.value` lists "Dpi400x40" (likely typo).
- c_createassociateeditdeviceprofiles.md and the intro talk of shortcuts and destinations, while the screens use Associated Forms; Associated Destinations has its own screen page but is not listed in the tabs tour. Which one 2026.4 shows is unclear.
- Devices variables for the failed-job process: the sentence "should be as during process initialization" is garbled; the exact requirement is Not stated in the docs.
- Not stated in the docs: whether TMS, Management Console or Devices exist on Azure cloud tenants; how a cloud builder reaches Devices (URL or menu).
- No text in my pages addressed an AI or asked for actions.
