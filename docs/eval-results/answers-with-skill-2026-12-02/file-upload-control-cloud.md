# File upload control on a Tungsten-hosted Azure tenant (2026.4)

## Answer

You cannot do the "save straight to a folder path on our office file server, with Overwrite" part on your tenant. The 2026.4 documentation says that on Azure (and on-premise multi-tenant) the File upload control is "repository only; no file path; Store in repository option absent". The **Destination** path and **Overwrite** settings belong to the clear-**Store in repository** mode, which a cloud tenant does not offer. The documentation also says **Overwrite** is not available for repository storage.

The other two requirements work: several files in one go (**File selection mode** = **Multiple**) and PDF only (**File types**). Files land in the TotalAgility document repository, not on your file server.

I assumed Azure cloud tenant, 2026.4, desktop form, because you gave no tenant profile. If your tenant is not an Azure tenant, the file-path option may exist, so tell me.

## Configure the control (cloud-valid settings)

1. In the form designer, add a **File upload** control (Advanced controls). It is on desktop forms with **Multiple** supported.
2. **Configuration** tab:
   - **File selection mode** = **Multiple**.
   - **File types**: use the **Allowed** list and add only `.pdf`. The control has an **Allowed** (default) or **Restricted** extension list; it applies to desktop forms only. Check the exact entry format in the designer; the references do not give it.
   - Imported forms default to **Restricted**, so check which list the control uses.
   - **Auto save**: leave it clear if you want a File upload action to control the upload (see below), or select it to upload on OK without an action.
   - **Drag and drop**: optional, clear by default.
3. **General** tab: **Session ID** is mandatory if the system setting **Require session ID** is on (it is clear by default; added in 2026.1).
4. If a restricted type is included at upload, a message asks whether to upload only the allowed files (Yes) or cancel (No). So a wrong file type is filtered or cancelled by the user, not silently rejected.

## What triggers the upload

Two documented triggers:
- **Auto save** selected: the upload happens on OK, without a File upload action.
- **Auto save** clear: add a **File upload** form action (Type = **File upload**, default name `FileUpload1`; **Add** the File upload controls under Fields, then **Done**), and run it from an event such as a button click. The action uploads the files chosen in the control to its configured location. It only exists on forms that already contain a File upload control.

After upload, the control raises an **Upload complete** event (desktop, phone and tablet), which you can use to run further actions.

## Getting the files to the office file server

Not stated in the TotalAgility 2026.4 documentation: the references do not describe a documented way to write from a cloud tenant to a customer file-server path via this control. In the product-map I found only that in a tenant environment the Standard tier includes an Integration Server for importing files from on-premise systems. That is import, not export. Nearest pages are in the Advanced Studio documentation index (`doc-index-advancedstudio-3`: File upload control, Configuration, File upload action). Options to raise with Tungsten support or your architect (not verified):
- Keep uploads in the repository (Store in repository, Folder ID / Document ID) and move them out with a process step or an export connector after the upload.
- Ask Tungsten whether file-server access from your tenant is possible at all.

## Limits that apply

- Overwrite of same-named files is not available for repository storage. Each upload becomes a document in the repository (the document is named after the file for a Create new job or Activity form), so same-name handling is a repository concern, not a file-system overwrite.
- Max file size 2GB, changeable in Web.config. The related upload size page names `MaxAIImageFileSizeKb` (default 20MB), and the documentation contradicts itself on whether that key governs File upload. Cloud handling of this is Not stated in the docs.
- 2026.4: upload settings are no longer sent as HTTP request parameters; they are read server-side from a repository by form ID and control ID.
- The control is not context-aware: it cannot add documents to the current folder during a capture activity (the folder is locked).
- On touch-enhanced phone/tablet forms, File upload is supported but the **File types** setting is for desktop forms only.

## Sources

- File upload control: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileupload.html
- Properties: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileuploadprop.html
- Configuration: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileuploadconfig.html
- File upload action: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionfileupload.html
- Upload size limit: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_fileuploadsizelimit.html
