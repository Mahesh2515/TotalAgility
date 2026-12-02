# Worked examples: Capture starter pack

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture Starter Pack: what it is, where it is, how to import
- Capture Starter Pack: components after import
- Capture Starter Pack: site, navigation, logon and Export activity
- Capture Starter Pack: processing documents and customising the components
- Capture Starter Pack: configuring ingestion sources (MFP, mobile, Import Connector) and the Export Connector
- Capture exception handling (branching on rejections)

## Capture Starter Pack: what it is, where it is, how to import
A sample package of predefined capture components to create and process jobs: a process map with ingestion, image processing, classification, document review, extraction, validation, verification and export, with built-in error handling; a companion Transformation Designer project with trained documents; two document types with index fields and sample documents; classification and extraction groups (the extraction group covers all field types including tables); ingestion from Thin Client, Tungsten Import Connector, MFP and mobile.
Relationships: extraction groups describe fields; they are associated with classification groups, which describe documents; the classification group is linked to the process; process and activities are used to create forms.
**Where:** installation folder `\\TotalAgilityInstall\Sample Processes\Capture Starter Pack` (the import page gives `\\TotalAgility\Install\Sample Processes\Capture Starter Pack`). Contents: Sample Images, Sample Images - Japanese, Capture Starter Pack Package - Japanese (zip), Capture Starter Pack Package (zip, English).
Import: Advanced Studio > **Import** > browse or drag `Capture Starter Pack Package.zip` into **File to import** > **Import** > **OK**. Resolve any import errors or warnings before going on. Some features need extra configuration after import.
Later you can import images from Tungsten Capture or Tungsten Mobile Capture to process in TotalAgility.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_captstartpackoverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_importcapstartpack.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_importcapstartpack.html

## Capture Starter Pack: components after import
| Component | Where | Contents and behaviour |
|---|---|---|
| Category | **System** > **Categories** | Capture Starter Pack; holds the other components |
| Folder type | **Capture** > **Folders**, Category filter | Capture Starter Pack folder type with a Text-type Process field |
| Extraction group | **Capture** > **Extraction groups** | Document types Order Forms (parent) with Northwest and Tri-Spectrum inheriting its Order Fields field group; both trained in Transformation Designer; the Extraction activity uses the training to populate fields |
| Classification group | **Capture** > **Classification groups** | Uses the extraction group; Classification activity uses the trained results |
| Process | **Workflow** > **Business processes** | Activities Classification, Document Review, Extraction, Validation, Verification, Export, Rescan |
| Scan/VRS profile | **Capture** > **Scan/VRS profile** | Used by the process and the Device and Scan create-new-job forms; images are processed by VRS after scanning |
| Forms | **User interface** > **Forms** | see below |
| Site | **User interface** > **Sites** | see Site topic |
| Navigation | **User interface** > **Navigations** | see Site topic |

Order Fields fields: CustomerName Text (RS_MachineAlphanum, RecoStar 5.0); SourceNumber Number (Bar Code Locator); CheckMoneyOrder Boolean (OMR_Manual); LineItems Table with Quantity, Article Code, Description, Unit Price, Total Price (FR_HandNum / FR_HandAlphanum); OrderDate Date (RS_HanNnum, RecoStar 5.0); CardType Choice (Visa, MasterCard, American Express; default OMR per option). The verification configuration decides which fields appear in Verification; CustomerName, SourceNumber and CheckMO need configuration.
Process routing: Validation and Extraction use branching rules: if completed with rejected documents or pages the folder goes to Rescan (a Scan activity configured for rescan, equivalent to Quality control in Tungsten Capture), otherwise onward.

Forms:

| Name | Type |
|---|---|
| CaptureStarterPack_Document Review | Document review |
| CaptureStarterPack_Rescan | Scan activity (Import Connector, Capture Client) |
| CaptureStarterPack_Scan | Scan create new job (Import Connector, Capture Client) |
| CaptureStarterPack_Validation | Validation |
| CaptureStarterPack_Verification | Verification |
| ManualLogon | Logon |
| CaptureStarterPack_DeviceScan | Device create new job (MFP and mobile) |
Generated capture forms are dynamic, so no fields show at design time. The DeviceScan form shows fields at design and run time; table fields are not supported in it.
**Gotchas:** Device scanning is asynchronous, so the job is created before images arrive; the first activity (Classification) has a [SCANNED] event precondition. Every other ingestion point must raise [SCANNED] (for example a custom form action on the Scan Create New Job form's `OnCreateNewJob` event), or the job never passes Classification. If you do not ingest through a Device Create New Job form, remove the precondition.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_capstartpackcomponents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_category.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_foldertype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_extractgrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_classifigrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_process.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_scanvrsprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_forms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_site.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_workspace.html

## Capture Starter Pack: site, navigation, logon and Export activity
Site CaptureStarterPack (Category Capture Starter Pack): **Languages** (add Japanese here); Desktop/Tablet/Phone settings with **Theme** TotalAgility Workspace, **Header form** WorkspaceHeader, **Horizontal navigation** Capture Starter Pack, **Default form** LogonForm. URL `http://<servername>/TotalAgility/forms/capturestarterpack/` redirects to `http://<server name>/TotalAgility/forms/capturestarterpack/LogonForm.form`. Default Workspace uses Windows authentication; a manual logon form lets different users log on. Any form can be the site default.
Navigation Capture Starter Pack (**Width** 150, **Height** 30), menu items:

| Item | Redirect type | Target |
|---|---|---|
| Scan > New | Form | CaptureStartersPack_Scan |
| Work Queue | URL | GeneralWorkQueue.form |
| Jobs > Create | URL | CreateNewJob.form |
| Jobs > Find | URL | findjobs.form |
All open in the same window. The Scan > New target is spelled CaptureStartersPack_Scan on the navigation page, while the forms page names the form CaptureStarterPack_Scan. The menu is for Thin Client; it is not available for Tungsten Import Connector, Tungsten Mobile Capture or MFPs. Activities: Workspace **Work Queue** > **Shared Queries** > Capture Starter Pack.
Export: jobs are not executed unless the Tungsten Export Connector for Text is installed and configured on the **Export Connector - Setup** screen.
**Gotchas:** The Export activity is not supported in an Azure environment: a job on a process with an Export activity suspends with an error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_site.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_workspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_export.html

## Capture Starter Pack: processing documents and customising the components
Runtime walk-through:
1. Open the Capture Starter Pack_Scan form (used for Web file import). On a fresh installation the first visit prompts you to install the file import service and pick file import as the scan source.
2. Classification classifies the images automatically.
3. Review (document review) lets you fix invalid documents, folders or fields.
4. Extraction recognises document and folder fields.
5. Validation: manual check of field values.
6. Verification: in the sample only CustomerName, SourceNumber and CheckMoneyOrder are configured for verification.
7. Export writes to `c:\Export\Northwest` and `c:\Export\Tri-Spectrum`, each with an Export.txt listing document and folder fields.

Customise (details in TotalAgility Help):

| Change | How |
|---|---|
| Folder type | Open the process > modeling bar **Variables** > Folder variable > **Edit variable**: on **Value** remove Capture Starter Pack, pick another folder > **Update**. The folder variable is initialised when a job is created |
| Classification group | Open the process > properties panel **Capture** tab > **Classification Group**: replace the default > **Save** |
| Extraction group | Via the classification group: **Capture** > **Classification groups** > Capture Starter Pack > **Edit classification group** > **Extraction groups**: replace > **Save** (extraction group links to classification group, which links to the process) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_process_documents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_customizecomponents.html

## Capture Starter Pack: configuring ingestion sources (MFP, mobile, Import Connector) and the Export Connector
Default settings process the included sample documents; your own documents may need configuration changes. Thin Client uses the forms in the package; MFP, Mobile and Tungsten Import Connector need manual configuration after import.

| Source | Steps |
|---|---|
| MFP | Advanced Studio **System** > **System Settings** > **Capture** > **Devices** > **Download** > **Manufacturer** (for example MFP Emulator) > download (icon lost) a zip with PDF install instructions; install and configure. In the MFP Emulator **Main Menu** pick Capture Starter Pack_DeviceScan; **Settings** > **Devices** > **Device Profiles** > edit **Default Profile** > **Associated Forms** tab: associate the Device form > **Save** |
| Mobile | Tungsten Mobile Capture (Android, iOS): log on > **Main Menu** > Capture Starter Pack_DeviceScan; the form's fields show on **Field Details** |
| Tungsten Import Connector | Install and configure the connector; the page's step 2 then says to pick Capture Starter Pack_DeviceScan on the **Main Menu** (as in the MFP steps); **Integration** > **Import settings** > **New** > **New import connection**: **Name** Capture Starter Pack, **Active** (default on), **Message Connector URL**, add **File** import source under **Import sources** and configure it > save. Email can also be an import source (from an inbox) |

Mobile gotcha: jobs from mobile devices do no image processing or separation on the server, and the Imaging volume is decremented for every page from a mobile device using a Device Create New Job form.

Export Connector (required for Capture Starter Pack jobs to execute): install Tungsten Export Connector for Text 1.0 manually; it ships in the per-language TotalAgility zip from the Tungsten Automation Fulfillment Site (the page's examples are `TungstenTotalAgility-8.1.0_EN.zip`, `TungstenTotalAgility-8.1.0_DE.zip`).
1. Start menu **Tungsten TotalAgility** > **Tungsten Export Connector** > **Setup**.
2. **Export Connectors - Setup**: **Select Category** Capture Starter Pack, **Select Process** Capture Starter Pack; move Tri-Spectrum and Northwest from **Available Document Types** to **Assigned Document Types**.
3. Pick a document type > **Connectors** > add from **Available Export Connectors**; a connector setup window opens. Order in **Assigned Export Connectors** is the execution order.
4. Map **Document Index Fields** to document fields and **Tungsten Capture Values** to system fields; **Save**. At runtime an Export activity converts documents to images and exports them in the configured format.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_configcapstartpack.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_configingestion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configMFPset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configmobileset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configKICconnset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configKECset.html

## Capture exception handling (branching on rejections)
All capture activities support alternative execution paths chosen at runtime by the activity's branching rules. Typical pattern: route the documents with errors to an exception path whose activities fix the problem (for example a Scan activity that rescans), then restart the job from the beginning. In rescan, the scan activity jumps to the next rejected document or page and completes only when none are left.
Automatic capture activities: skip failed documents or pages and finish the rest; reject the failed item and show the reason; skip items already processed and process only new ones.
A capture process has an input variable of type Folder or Document; use its `HasRejections` and `RejectedByFailure` properties in the activity's branching rules to send the batch down the exception branch.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_exceptionhandling.html
