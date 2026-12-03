# GitHub integration

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- GitHub source control for packages and items
- GitHub integration (repository and OAuth)
- GitHub file manager
- Ch. 11 System: GitHub card (Repository, Check out status search) and GitHub file manager

## GitHub source control for packages and items
Requires GitHub integration configured in System settings.
Add to GitHub:
- Existing package: **Packages** context menu > **Add to GitHub** > **Comment**, optional **Set as working folder** > **Add to GitHub**. A folder named after the package is created; an existing folder name gives a warning (rename the package).
- New package: modeling bar **Add to GitHub** (saves, closes, unlocks). Name cannot contain special characters.
- Local mirror: `\\ProgramData\Tungsten\TotalAgility\GIT\<gitsample>\<packagename>` (`<gitsample>` = repository folder name from integration settings).
- Working folder appears on the **GitHub working folder** list in user profile / resource properties.
- Child packages and non-versioned items are ignored. Document and activity variants go with the extraction group, form variants with the form, skins with the process (not marked as in GitHub in Advanced Studio). Shared classification group shows a read-only indicator.
- Max check-in file size 100 MB.
Check out (**Check out** on package or item list context menu):
- Package checkout covers the definition only, not items.
- Item version in TA higher than GitHub: not checked out; same: checked out and locked, not imported; lower: imported, checked out, locked.
- Item prompt: **Open** (opens, locks, no checkout) or **Check out** (default).
- Restrictions: cannot delete a connection while anything is checked out; cannot add a new item when the parent is on GitHub; cannot unlock or delete a checked-out item; cannot check out an item from a different working folder; skins/variants need the parent checked out; extraction groups need their classification groups checked out first.
- **Undo check out** keeps the local copy, unlocks and closes the item.
Get latest (**Get latest**): imports only if GitHub version is higher; not available for checked-out items; package get latest fetches the definition only. Extraction group/form updates variants; process updates skins. If versions are equal, associated variants/skins may stay out of sync.
Check in (**Check in**, dialog **Check in to GitHub**):
- Version rises only if there are unsaved changes.
- Package: optional **Comment**; new items not under source control are checked in; **Check in all items in package** also checks in already checked-out items, otherwise only the definition; **Keep checked out** keeps the lock. Can rename on check-in; working folder stays as in File > Info.
- Item: optional **Comment**, **Keep checked out**; item is exported and updated on GitHub.
- Extraction group check-in updates variants and checks in associated classification groups; process updates skins; form updates form variants. An item from another working folder goes back to its original folder.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packageaddtogit.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packcheckoutitemgit.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packgetlatestgit.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packcheckintogit.html

## GitHub integration (repository and OAuth)
Source control for TotalAgility design items and packages in a GitHub repository. Not supported within TotalAgility Studio.
**Where:** **System** > **Additional settings** > **GitHub** > **Repository** and **Check out status search**.
Prerequisites:
1. A GitHub account and a GitHub App (not a GitHub OAuth App and not a personal access token: neither provides refresh tokens, which TotalAgility requires). Minimum repository permissions, all Read and write: Contents, Pull requests, Commit statuses.
2. OAuth server: **Integration** > **OAuth servers** > **New**: **Name**, category, **Grant type** **Authorization code**, **Authentication method**, **Client ID**, **Client secret**, **Access token URL** https://github.com/login/oauth/access_token, **Authorization code URL** https://github.com/login/oauth/authorize, **Use custom redirect URI** http://TotalAgility Server/TotalAgility/Designer/OAuth2_Authorization.html (must match GitHub callback URL), **Supports refresh token** (selected, read-only) > **Authorize** > sign in to GitHub > paste redirected URL in **Authorization code** > **Authorize** > **Save**.
Repository settings: **GitHub repository URL**; optional **Branch** (default branch if empty); **OAuth server**; **Test connection**. Each user authorizes on Advanced Studio login (**Get authorization code** link, paste URL, **Authorize**, needs a valid refresh token) or selects **Cancel** to work without GitHub. **Delete** in the Authorize dialog removes the connection.
Check out status search: filter by **Item name**, **Type** (default All; includes Business process and **Package**), **Checked out to**; context menu **Undo check out** works whatever resource holds it and keeps the local copy.
**Gotchas:** The repository is cloned on the app server; Windows path limit of 260 characters applies. Changing OAuth server details clears access tokens: everyone must re-authorize. Authentication is per user, through the user's own OAuth token.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysgitrep.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysrepository.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysgitrep.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysgitcheckoutstatusearch.html

## GitHub file manager
Lists packages and artifacts under source control in the selected GitHub working folder and lets you get latest, check in and check out.
**Where:** **System** > **GitHub file manager** (after GitHub integration is configured).
Columns: item name, type, last modified date (GitHub), last modified by (GitHub), checked out to, last check-in comment. Actions per item, multiple items, or all (header checkbox): **Get latest**, **Check in**, **Check out**, also on the item context menu.
**Gotchas:**
- Document variants, activity variants, form variants and skins are not listed separately; they travel with their extraction group or process.
- Get latest imports an item only if the GitHub version is greater than the TotalAgility version. For a package you can import only the package definition, or the definition plus its items.
- You can check out only items not checked out by someone else, and check in only items checked out to you.
- Changing the working directory refreshes the list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_gitfilemanager.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_gitfilemanager.html

## Ch. 11 System: GitHub card (Repository, Check out status search) and GitHub file manager
- **Repository**: specify the GitHub repository and authorize access. You must configure GitHub integration before you can work with the repository.
- **Check out status search**: list items checked out to GitHub by all users (item name, item type, resource who checked it out) so you can undo the checkout; also find package definitions checked out to GitHub.
- **GitHub file manager**: manage the packages and all the artifacts that exist in GitHub.
- From Ch. 12: you can add package definitions and contents to GitHub, check out the latest versions and commit changes.
**Gotchas:** this part does not state how GitHub integration is configured (authentication, branch, file layout); Not stated in the docs here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
