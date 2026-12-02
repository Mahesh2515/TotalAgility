# Adding a group to a Fixed role, and whether roles are shared between processes

## Answer

1. **Adding the 'Claims Team' group as a role member: the official 2026.4 pages disagree, so do not rely on it.**
   - The Roles concept pages ("Roles" and "Types of roles", also the Features Guide) say role members must be individuals. Groups and other roles cannot be role members.
   - The "Create a role" page says individuals or groups can be members.
   - The documentation does not resolve this. I cannot tell you from it that adding a group works.
   - Test it on a non-production system first. In the **New role** dialog, try **Members > Add** and see whether the picker offers groups.
   - Even if the picker accepts the group, the concept pages say it is unsupported. Do not rely on it for approval routing until you have checked it, or until Tungsten Support confirms it.
   - If it is accepted, check that a brand-new member of 'Claims Team' really sees the Approver activities in a live job. The documentation does not say whether a group member is expanded to its current members.

2. **Changing the Approver role in Claims does not change the Approver role in Complaints.**
   - The documentation states that roles are defined per business process and are process-specific.
   - Changing a role's members in one process does not affect same-named roles in other processes.
   - Both the 2026.4 help pages and the Features Guide say this, and no page disagrees.
   - If Complaints should have the same approvers, you must maintain that process's Approver role separately.

## What to do for "new team members automatically get the approval work"

The documented, non-contradictory options are below. This is not a verified recipe for your system.

- **Option A: assign the activity to the group.**
  - An activity's resources can be a group, an individual or a process role. This is stated in the activity resource and process properties topics.
  - Put 'Claims Team' directly on the approval activity as a resource. Anyone added to the group is then covered, with no role involved.
  - The **Expand group resources** setting decides whether each group member becomes a required individual. If it is off, any member can take and complete the activity.
  - The best-practices chapter also says to assign to groups or roles rather than individuals.
  - Trade-off: a group is system-wide, so it has no per-process "Approver" label. Use a role when the people who approve differ from the whole team.

- **Option B: keep the Fixed role and maintain its members.**
  - Add individuals to the role. The Fixed type applies changes to all existing and new jobs on any version of the process, so a new member immediately sees role activities in live jobs.
  - This is not automatic, because someone must add each new person.
  - The roles page also says the process must be released for new roles or role changes to take effect at runtime.

- **Option C: automate membership.**
  - The SDK has `ResourceService.GetRoleMembers`.
  - It also has `JobService.AddRoleMember`, `DeleteRoleMember` and `ReplaceJobRoleMembers`, and `CaseService` equivalents.
  - The documentation lists these as job- and case-level role members. It does not state that they can edit a process-level Fixed role.
  - Do not assume they can sync a Fixed role from a group. That is not stated in the TotalAgility 2026.4 documentation.

## Steps to test it safely

1. In Advanced Studio, open the Claims process map.
2. Open **Roles** in the Process Modeler, then **New** (dialog **New role**).
3. Set the type to **Fixed**. Check **Members > Add** and see whether groups are offered.
4. Try Option A on a copy of the process. Set 'Claims Team' as the resource on the approval activity, then run a test job as a newly added group member.
5. If you change a role, release the process.

## Limits and assumptions

- Assumed version: TotalAgility 2026.4, on-premise. You gave no tenant profile and no licence tier.
- The role topics do not mark roles as restricted on any deployment type. I did not find a cloud limit that affects this.
- Documentation conflict, quoted from the checked notes: the concept pages (c_roles, c_roletypes) say groups and other roles cannot be role members, while t_rolenew says individuals or groups can. It is not resolved in the docs.
- The Complaints answer is not in conflict. Roles are per-process.

## Sources

- Roles: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_roles.html
- Types of roles: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_roletypes.html
- Create a role: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_rolenew.html
- Manage roles: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_rolemaintain.html
- Features Guide: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
