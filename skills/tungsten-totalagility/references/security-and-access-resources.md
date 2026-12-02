# Security and access: Resources

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Resources overview
- Individual resources
- Groups
- External resources (overview)
- External resources (create and maintain)
- Personas and landing pages
- Ch. 6 Resources in TotalAgility: individual, group and external resources
- Ch. 6 Resources in TotalAgility: resource properties

## Resources overview
Resources are people (individuals) and groups; plus external resources and personas. Supervisors (individual or group) define a hierarchy. Define resources and groups before building process maps, because processes assign work to them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/c_resource.html

## Individual resources
**Where:** **Resources > Individuals** › **New** (or **Resources > Groups** › **New individual**); edit from the list (opens **Edit individual**); delete via context menu **Delete**. List shows email; sort by name or email.
| Tab | Property | Notes / default |
|---|---|---|
| General | **Full name**, **User name** | Username max 56 characters |
| | **Password**, **Confirm password** | Must meet password format if set |
| | **Email address** | Use the GitHub configuration email if configured to GitHub. Error if missing while **Unique email enforcement** is on |
| | **Phone number** | Max 30 characters |
| | **Category**, **Working category** | Default: your working category |
| | **GitHub working folder** | Same behaviour as in Edit profile; synced both ways |
| Account | **Account locked** | |
| | **User must change password on next logon** | Not applied to Advanced Studio logon nor MFP/mobile logon |
| | **Valid from** / **Valid until** | Default **Now** / **Indefinitely** |
| Organization | **Supervisor** | Individual or group; an individual supervisor must have a higher managerial level (lower number) |
| | **Managerial level** | 1-10, 1 = most authority; default **Not a supervisor** |
| | **Direct reports** | |
| Membership | **Persona**, **Working group**, **Associated groups** | Working group = group currently worked for |
| Advanced | **Security level** | 1-10, 1 highest. Activity at level N can be done by resources with level N or lower number. Default group security level 1 |
| | **Skill level** | 1-10, 1 highest; minimum default 10, maximum default 1; max cannot exceed min value. Manual and automatic assignment only offer resources with the needed skill |
| | Work allocation **Rule** | Rule on the individual beats the rule on their working group; clearing it falls back to the group rule |
| | **Fixed cost**, **Variable cost** | Variable is per day/hour/minute/second; job cost = fixed + variable * duration |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/c_resworker.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resworkernew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resworkermodify.html

## Groups
A group holds individuals and subgroups; work assigned to a group is available to members of its subgroups too. Group creation and membership changes are written to the audit log (individual resource details are not).
**Where:** **Resources > Groups** › **New group** (also **New individual** from the same **Individuals and groups** page).
| Property | Notes |
|---|---|
| **Name**, **Category** (default working category), **Email address** | |
| **Supervisor** | Individual or group |
| **Group members** | **Add** › **Individual** / **Group** tabs › **Add all** or **Filter** › **Done** |
| Work allocation **Rule** | Applies to everyone whose working group is this group |
**Out-of-the-box groups:** Administrators, Designers, Device Users, Everyone, Insight Admin, Insight Users, Process Intelligence. Everyone cannot be deleted; others cannot be deleted while used for access permissions.
**Maintain:** expand a group, member context menu › **Remove from group** (membership only) or **Delete** (removes and deletes the resource from the system); group context menu › **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/c_resgrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resgrpnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resgrpmaintain.html

## External resources (overview)
External people (e.g. contract workers) added in Advanced Studio or Workspace, assignable as floating role members in Workspace. They only see their own work queue and can take/complete those activities; no category membership, so no other areas. They log on with their email address as username.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/c_resexternal.html

## External resources (create and maintain)
**Where:** **Resources > External resources** › **New** (opens **New external resource**, some fields prefilled); edit opens **Edit external resource**; delete via context menu **Delete**.
| Tab | Properties |
|---|---|
| General | **Full name**, **Password**, **Confirm password**, **Email address** (error if missing while Unique Email Enforcement is on), **Phone number** (max 30), **Category** (default working category) |
| Account | Same as individual resource Account tab |
| Membership | Persona only |
No **User name** field is listed: external resources log on with their email address.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resexternalnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_resextmaintain.html

## Personas and landing pages
A persona sends a user to a tailored landing page (a form or URL) when they log on.
Default landing pages (customizable): **Case Worker** (assigned cases, case work queues), **Task Worker** (activities assigned directly to the user), **Administrator** (system health, reactivate suspended jobs, log out users), **Supervisor** (team work and team cases).
**Where:** **Resources > Personas** › **New** (needs permissions per Access control list).
| Property | Notes |
|---|---|
| **Category** | Default: working category |
| **Name** | Unique across all categories |
| **Description** | Optional |
| **Type** | **Form**: pick a landing form and set its initialization parameters (shown only if the form has them). **URL**: landing URL plus initialization variables with static **Value**s (**Add** per variable) |
- Assign to individuals on their Membership tab, or to a whole group (subgroups included): **Resources > Groups** › group context menu › **Assign persona** › **Apply**; **Clear persona** removes it from all members.
**Gotchas:** Deleting a persona that is in use can cause unexpected behaviour. Read-only users can only view personas.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/c_persona.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_personanew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Resources/t_personassociate.html

## Ch. 6 Resources in TotalAgility: individual, group and external resources
A resource is a person or group of people. Groups can contain subgroups; a task assigned to a group can be done by any member of the group or its subgroups. You must define resources before creating process maps.
- Individual resource: a person who creates or completes work or does admin/supervisory tasks; needs a unique identity for authentication.
- Group: one or more individuals; can contain groups; an individual can be in many groups.
- Default groups: Administrators (full control), Designers (access to Advanced Studio and Transformation Designer), Device Users (MFP devices), Everyone (all individual resources created through resource configuration are added automatically), Insight Admin, Insight Users, Process Intelligence (no description given). The installation user is automatically added to Administrator, Designers, Device Users and Everyone.
- External resources: temporary people (for example an external solicitor). Limited access: only view their work queue and take/complete activities on it. Assigned work directly or via role membership. Not in the Everyone group.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 6 Resources in TotalAgility: resource properties
| Property | Facts |
|---|---|
| Email address | One per resource; a system setting can force uniqueness of email addresses. |
| Password | For a worker or external resource; stored encrypted. |
| Personas | Divide the audience into groups; a resource with a persona is directed to a persona-specific landing page. |
| Resource extensions | System-level metadata for all workers or groups (address, date of birth, job title...), values managed per worker/group. |
| Working group | Focus a resource on activities of one of its groups. |
| Supervisors | Resource with managerial rights supervises resources or groups; managerial level 1 to 10, 1 highest. |
| Security levels | 1 to 10, 1 highest; resource default 10. An activity's security level allows only resources with a security level "equal to or greater than" that level (the guide's wording). |
| Skill levels | 1 to 10, 1 highest; resource default 10; same rule as security levels for activities. |
| Variable and fixed costs | Fixed = one-off; variable = rate per period (days, hours, minutes and/or seconds). Example: $50 call-out + $10/hour, 3 hours = $80. Accumulated by time worked. |
| Active period | Start/end dates per worker or external resource. Active = no start date or start date on or before today, and no end date or end date after today. Inactive users cannot log on. |
| Working category | Focus on activities of one category; shown when the resource opens a map or creates a job in Workspace or Designer. |
| Active Directory Synchronization | See System processes (not described here; see AD server variables in Ch. 7). |
**Gotchas:** with 1 as highest level, "equal to or greater than" is ambiguous (numeric vs rank); the guide does not clarify.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
