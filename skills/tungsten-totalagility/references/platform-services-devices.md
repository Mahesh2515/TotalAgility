# Platform services: Devices

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Devices: overview and window
- Devices: registering, adding, editing and removing MFPs
- Device profiles: forms, logon mode, default, custom metadata
- Devices global settings (Settings - General tab)
- Process for failed MFP scan jobs
- Devices advanced settings: general namespaces (kfs.properties, mfp.properties)
- Devices advanced settings: vendor namespaces
- Create New Advanced Setting window
- Device profile screens (list, General, Associated Devices, Associated Forms)
- Device VRS Settings Mapping and client download screen

## Devices: overview and window
Devices is a browser-based app for managing MFPs (multifunction printers) and mobile devices connected to TotalAgility. Configuration flow: register devices (self-registration or manual), then create device profiles and associate them with shortcuts or destinations (forms) and devices. Supported device list: Tungsten TotalAgility Support pages. Related docs, including the MFP administrator's guides, are online; offline docs are configured per the Installation Guide.
Window: user name, **Display active sessions** (sign out of sessions), **Display Help**, Navigation panel (**Devices**, **Device Profiles**, **Settings**), Properties panel with tabs, buttons, check boxes (header box selects all).
Tabs:

| Area | Tab | Purpose |
|---|---|---|
| Devices | **Devices** | List, edit, remove devices |
| Devices | **Download MFP Client Software** | Client software download (**Download** on Devices tab) |
| Devices | **General** | View/edit a device or add one manually (**Create**) |
| Devices | **Device VRS Settings Mapping** | Use .ini files for per-device image settings |
| Device Profiles | **Device Profiles**, **General** | List / create / edit profiles |
| Device Profiles | **Associated Devices** | Devices that use the profile |
| Device Profiles | **Associated Forms** | Forms included in the profile |
| Device Profiles | **Custom Metadata Fields** | Fields a shortcut can reference |
| Settings | **General** | Global settings |
| Settings | **Advanced** | Property values per configuration namespace |
| Settings | **Create New Advanced Setting** | Settings an MFP administrator's guide tells you to add (e.g. model image settings) |

Toolbar shortcuts: Display active sessions Ctrl+Alt+K; Help Ctrl+Alt+H; Refresh Ctrl+Shift+R; Create Ctrl+Shift+A; Edit Ctrl+Shift+E; Delete Ctrl+Shift+D; Save Ctrl+Shift+S; Cancel Ctrl+Shift+C; Deploy Ctrl+Alt+U; Download / Download Log Ctrl+Alt+O; Connect Ctrl+Alt+C; Discover Ctrl+Alt+F; Upload Ctrl+Shift+U. Some buttons depend on permissions. **Deploy** pushes client software only to MFPs that support it and only when the TotalAgility web server can reach the device directly. Settings provided with TotalAgility cannot be deleted on the Advanced tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_introadminconsole.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_usingkfsadminconsolewindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_touradminconsoletabs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_adminconsoletoolbars.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/All_Shared/c_accessrelateddocumentation.html

## Devices: registering, adding, editing and removing MFPs
Discovery works only on the same network; devices on other subnets or behind a firewall can still connect and self-register.
Set-up of a device: find its MFP administrator's guide, download the client software from Devices, install it per the guide, register the device. A Tungsten button appears on the MFP front panel; pressing it connects to TotalAgility, which adds the MFP to the available devices list. Then, depending on settings: with self-registration enabled the device is added; if a default device profile exists, the device shows that profile's elements.
Download client software: **Devices** > **Download** > **Manufacturer** (or **(All)**) > Accept > save the .zip > extract and install per the guide. The extracted [Content_Types].xml file is not needed and can be deleted.
Add manually: **Devices** > **Create** > **IP Address** (IPv6 in square brackets) > **Discover** > fill any missing fields (all required except **Description**) > **Save**.
Edit: select the device; on **General** change the IP if it changed, **Discover**, complete fields, **Save**. If a device's IP changes, update it in Devices so TotalAgility recognises it.
Remove: tick devices (header box for all) > **Delete** > **OK**.
Device fields (list and General tab): **Device Name** (shown when associating with profiles), **Host Name**, **Vendor**, **Model** (used to decide available features), **IP Address**, **MAC Address**, **Device Profiles** / **Profile**, **Last Access**.
**Gotchas:** IP address, MAC address, device name and host name must be unique, otherwise saving fails. Discovery relies on Apple's Bonjour service over UDP; enable UDP if discovery fails. **Download Log** retrieves the device log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_managingmfpdevices.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_downloadingmfpsoftware.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_addingmfpmanually.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_vieweditmfpproperties.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_editmfpprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_removingmfps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_devicesavailabledeviceslist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_devicesgeneraltab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_downloadmfpclientsoftware.html

## Device profiles: forms, logon mode, default, custom metadata
A device profile holds a set of buttons for forms so MFP users can send documents straight to a defined form; associate it with the MFPs where those forms should appear (example: an HR profile with vacation request and review forms only on HR MFPs). Forms can be in several profiles. An associated MFP picks up a changed profile when it next connects. Add MFPs and forms before creating profiles (profiles can be changed later).
**Where:** **Device Profiles** > **Create** (General tab).

| Field | Notes |
|---|---|
| **Name** | Required, unique |
| Description | Optional |
| **Logon** | **No Login Allowed**: no logon at the MFP. **Allow Login**: adds a **Logon** button for personal shortcuts. **Allow Split Login**: on supporting devices, user enters a name only; password only when a shortcut requires it or on first connection to a device that requires authentication for registration |
| **Default** | Applies the profile to devices with no profile. Only one default; selecting it elsewhere removes it from the previous one. Devices fetch their associated or default profile when added and on each connection |

Associate items: open the profile, choose the tab (**Associated Devices**, **Associated Forms**, or on another screen page **Associated Destinations** with **Available Destinations** / **Associated Destinations**), select items (Ctrl/Shift-click) and use the arrow buttons to associate or remove.
Custom metadata: **Custom Metadata Fields** tab > **Create** > **Name** (required) and **Value** (optional) > **OK**; editable and deletable. A shortcut can refer to the field by name and retrieve its value.
Edit: change name/description/**Default** and associations, **Save**. Remove: tick profiles > **Delete** > **OK**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/c_createassociateeditdeviceprofiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_creatingnewprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_addshortcutstoprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_addingcustommetadata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_editingprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_removingprofiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_associateddestinationsstab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_deviceprofilescustommetadatafields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_associateddevicestab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_deviceprofileassocshortcuttab.html

## Devices global settings (Settings - General tab)
Apply to all connected devices; cannot be enabled per MFP.
**Where:** **Settings** > **General** (and **Advanced**), **Save**.

| Setting | Notes |
|---|---|
| **Enable MFP Self-Registration** | All MFPs register on connecting to the server |
| **Require Authentication for Device Registration** | User must log on at an unregistered device (name and password even with split login) before it registers |
| **Disable MFP Single-Sign-On without password** | Blocks password-less SSO (e.g. proximity cards) to MFP web services; cleared by default |
| **Display Confirmation Messages** | Front-panel feedback when each scan reaches the server or fails; only on MFPs that support it |
| **Scan History Retention Period** | Days to keep scan history (default 30); 0 deletes all, -1 never deletes |
| **Scan History Display Limit** | Transactions on the MFP Scan History list; default 20, max 50 (some MFPs lower); effective immediately |
| **API Key** | Key for the MFP registration web service; may be changed to protect the system |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_configuringglobalsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_displayingconfirmationmessages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_settingupscanhistory.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_settingsglobalsettingstab.html

## Process for failed MFP scan jobs
A TotalAgility process that runs when a scan job fails; it creates a new job carrying details of the failed one.
1. Create the process in TotalAgility with these string variables (initialized at process start): `UserID`, `FailureReason`, `FailureTime`, `FormName`, `ProcessName`, `Hostname`, `JobID`, `FolderID`, `DocID`.
2. In Devices **Settings - Advanced** set namespace `mfp.properties`, name `failed.job.transmission.process.name`, value = the process name.
3. Optionally set `mfp.properties` / `fail.job.after.retry`: True to fail permanently after the retry count, False (default) not to.
**Gotchas:** The retry count itself is Not stated in the docs on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/t_definingaprocessforfailedjobs.html

## Devices advanced settings: general namespaces (kfs.properties, mfp.properties)
Property overrides for the system, devices and clients. Filter by typing in the box above a column (e.g. `mfp.hp` in Namespace). **Create** opens the Create New Advanced Setting window; only settings you created can be deleted.
**Where:** Devices **Settings** > **Advanced**.

`kfs.properties`:

| Property | Meaning / default |
|---|---|
| `datetimemacro.timezone` | 0 = UTC, 1 = server local time for the current-date macro |
| `enable.scan.activity.shortcuts` | Show shortcuts for existing cases after logon; false (default). A Scan activity for the user always appears on the MFP main menu. Certain devices only |
| `scan.activity.shortcuts.todisplay` | How many such shortcuts; default 100; 0 or negative shows none |
| `failed.login.attempts.allowed` | Default 5 |
| `locked.users.reset.interval` | Minutes; default 30 |
| `job.entry.confirmation` | Confirm when sending a job with no pages; false (default). Certain devices only |
| `ProxyServer` | How TotalAgility identifies itself: server host name, or cluster proxy / load balancer host name |
| `ProxyServerPath` | Virtual directory name, if used |
| `ProxyServerPort` / `ProxyServerSecurePort` | 80 / 443 |
| `UseProxyServerProtocol` | false (default) = automatic; true = use `ProxyServerProtocol` (https or http) when MFP-to-proxy needs a different protocol |
| `terminate.sessions.when.password.changed` | false (default); true ends open Capture Client and MFP sessions on password change |
| `Whitelist.Dns.Interaction.Discover.Device` | Semicolon-separated IPs/domains allowed for discovery (e.g. `172.26.0.*;*.tungstenautomation.com`); blank = same domain as server |

`mfp.properties`:

| Property | Meaning / default |
|---|---|
| `enable.anonymous.user.cancel.job` | Anonymous MFP user may cancel jobs in scan history; false, but true by default after upgrade from a previous version |
| `enable.federated.security.login` | Allow access with an active federated authentication (external identity provider) on certain devices; False (default). The MFP emulator needs Microsoft Edge WebView2 for this |
| `failed.job.transmission.process.name` | Process run when a scan job fails to reach the server |
| `fail.job.after.retry` | True: failed job deleted and error shown after `mfp.retry.count`; False (default): requeued behind other active jobs |
| `mfp.retry.count` | 0 to 5, default 3 (above 5 uses 5, below 0 uses 0). With `mfp.retry.interval` applies to Canon, Lexmark, Fujitsu, Kyocera, MFP Emulator, and Ricoh when the Ricoh count is disabled |
| `mfp.retry.interval` | Seconds between retries; 0 = no delay |
| `mfp.root.category` | Top-level categories on the device screen: comma separates, slash marks sublevels, backslash escapes (example `A,B/C1\,C2`) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_settingsadvancetab.html

## Devices advanced settings: vendor namespaces
Per-vendor overrides on the same tab. Highlights (all from the Advanced tab page):
- `mfp.canon.properties`: `mfp.logger.level` 0 DEBUG to 4 FATAL (default 1 INFO); `mfp.scan.preview` (false); `mfp.selectionlist.max` (ScanFront); `server.max.job.age.mins` 60 (ScanFront incomplete job submit); `timeout.scancomplete.mins` 5; `sso.mapped.activedirectory.attributes` key/value list for Equitrac (values `singleSignOnCanonCN` or `singleSignOnCanonMail`, e.g. `mail=singleSignOnCanonMail,displayName=singleSignOnCanonMail`, tried in order).
- `mfp.hp.properties`: `activedirectory.domains` (semicolon list); `days.to.retain.failed.scan.images`; `mfp.assembly` true; `mfp.duplex` false; `mfp.image.preview` false; `mfp.password`; `mfp.protocol` http; `mfp.retry.count` 5 and `mfp.retry.interval` 5 (minutes; invalid values fall back to `mfp.properties`); `mfp.scan.color.mode` Grayscale; `mfp.scan.crop.mode` Off; `mfp.scan.crop.setting` False; `mfp.scan.file.type` TIF; background cleanup 0 (0 to 8), darkness 4 (0 to 8), sharpness 2 (0 to 4); `mfp.scan.output.quality` Medium; `mfp.scan.optimize.text.photo` Mixed2; `mfp.scan.page.size` Letter; `mfp.scan.resolution` 200; `mfp.selectionlist.max` 50; `server.protocol`; `server.authmode` **none** (default, prompt for name and password for personal shortcuts), semi (password only), full (single sign-on; domain user taken from the MFP as WindowsDomainName\Username; LDAP needs `userPrincipalName` as username@domain; SafeCom needs the email domain to match; SecureJet needs the domain in the LDAP login profile, and for SecureJet 6.2 install OXPd first).
- `mfp.konica_minolta.properties`: `color.value` (1 FullColor, 2 Black(Bitonal), 4 GrayScale); `default.user.auth.option` and `require.user.auth`; `enable.image.encryption`; FTP settings (`ftp.server.address`, port, user, password, `ftp.server.upload.folder`, passive/anonymous/proxy modes, `ftp.server.lock.timeout` which the docs recommend not changing unless Technical Support says so); WebDAV settings (`webdav.server`, `webdav.port` 80, `webdav.protocol` http, `webdav.path` must exist, `webdav.trust.all.certificates` false); `imagetransfer.method` webdav (default) or ftp; `mfp.scan.page.size` LetterLef; `mfp.scan.side` simplex; `mfp.scan.blank.page.removal.override` false; `resolution.value`; `sso.activedirectory.domain` (domain\username).
- `mfp.kyocera.properties`: `mfp.scan.preview` false, `mfp.selectionlist.max`.
- `mfp.lexmark.properties`: `mfp.scan.crop.setting` false (shows Enable Auto Crop in the Lexmark Android client); `sso.activedirectory.domain`.
- `mfp.ricoh.properties`: `delay.inactivity.timeout` 0; `inactivity.timeout.auto.send.job` true (false cancels jobs on timeout); `job.empty.submit.enabled` false; `mfp.android.repin.certificate` false; client deployer `mfp.password` (default ricoh), `mfp.port`, `mfp.protocol`; `mfp.scan.preview`; `mfp.hide.new.scanned.pages.on.first.scan` false; `mfp.root.category`; `mfp.retry.count` default -1 (-1 = disabled, use `mfp.properties` and requeue; 0 = no retries; other negative = retry forever; positive = fail and delete); `mfp.retry.interval` seconds.
- `mfp.xerox.properties`: `http.scan.enabled` (true HTTP(s), false FTP scanning); `mfp.inactivity.timeout.seconds`; `mfp.scan.color.mode` BLACK_AND_WHITE (XSM_TIFF_V6 allows only BLACK_AND_WHITE; JFIF_JPEG only GRAYSCALE or FULL_COLOR); `mfp.scan.file.type` XSM_TIFF_V6; `mfp.scan.compression.quality` 127 (0 to 255); contrast, darkness, sharpness -100 to 100 (0); `mfp.scan.image.mode` MIXED; `mfp.scan.orientation` PORTRAIT; `mfp.scan.sides` ONE_SIDED; `mfp.scan.resolution`; `template.max.chars.per.metadata.entry` 100 (longer index values split into several metadata items); `server.max.job.age.mins` 60 (incomplete job flagged failed).
**Gotchas:** The same property name can mean different units per namespace (`mfp.retry.interval` is seconds in `mfp.properties` and Ricoh, minutes in HP).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_settingsadvancetab.html

## Create New Advanced Setting window
Adds settings not shipped with TotalAgility (e.g. image settings for a specific MFP model, as an MFP administrator's guide instructs) or overrides shipped ones.
Fields: **Namespace**, **Name** (must match the shipped property name to override it), **Value**, **Masked** (hide value with dots; recommended for passwords and confidential values), **Description** (optional). **OK** saves; **Cancel** closes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_createnewadvancedsetting.html

## Device profile screens (list, General, Associated Devices, Associated Forms)
- Device Profiles list columns: **Name**, **Description**, **Default** (true/false); tick to remove.
- General tab: **Name** (required), **Description**, **Logon** (**No Login Allowed**, **Allow Login**, **Allow Split Login**), **Default**, **Auto Logout Time (Fujitsu only)** (MFP inactivity timeout in seconds).
- Associated Devices tab: **Available Devices** (added but not in this profile) and **Associated Devices**; Ctrl/Shift-click and arrow buttons to add or remove.
- Associated Forms tab: **Available Forms** and **Associated Forms**, same mechanism. These forms become the buttons on the MFP.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_availabledeviceprofilestab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_deviceprofilegeneraltab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_associateddevicestab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_deviceprofileassocshortcuttab.html

## Device VRS Settings Mapping and client download screen
Keeps legacy per-model .ini image settings working: maps vendor and model to files named `<vendor>_<model>.ini`; a match passes the settings to VRS for image processing. No vendor match: looks for OTHER as vendor; no model match: UNKNOWN as model (the field shows OTHER); no file: a warning in the log. Files must stay in their original location, the `Kofax\Vrs\Devices` folder under the user profile; for custom .ini files contact Tungsten Technical Services.
Fields: **Vendor**, **Model**, **Vendor Setting in VRS**, **Model Setting in VRS**.
Download MFP Client Software tab: **Manufacturer** (or All), accept button downloads a .zip; Close cancels.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_devices_vrs_map_tab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Devices/KFS_adminconsole/screens/c_devicesdownloadmfpclientsoftware.html
