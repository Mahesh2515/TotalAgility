# Security and access: Administration

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 7: Assign TotalAgility access permissions
- Chapter 8: Log on to TotalAgility in recovery mode
- Appendix A: Security and compliance
- Appendix B: Active Directory synchronization
- Appendix C: Whitelist region based URLs for Tungsten provider
- Appendix F: Cross Origin Resource Sharing setting

## Chapter 7: Assign TotalAgility access permissions
Default full-control permissions by area:
| Area | Full control |
|---|---|
| TotalAgility Advanced Studio, Process, Process skills, Business Rule, Work Type, Resource, Persona, Capture design, Lock Status Search, TotalAgility Studio | Designers |
| Settings, Job Clear Down | Administrators |
| Devices | Device Users |
**Gotchas:** Job Clear Down (removing jobs) is Administrators-only by default; what Job Clear Down does is not described in this guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 8: Log on to TotalAgility in recovery mode
Recovery mode lets an administrator into Advanced Studio when Federated Security login fails. Each installation gets a unique recovery mode session ID that can be regenerated. Requires full control or read/write permission.
**Where:** **System** > **System settings** > **Logon and authentication** > **User sessions** (**Generate** next to **Recovery mode session ID**).
Steps: get or generate the ID, open the recovery mode URL (see "Configure federated security" in the Help), enter the ID and **Validate**, then **Username** and **Password** and **Login**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix A: Security and compliance
| Area | Facts |
|---|---|
| User login and authentication | Active Directory sync (Windows Authentication), built-in application users (passwords stored with Scrypt), Federated Security with SAML 2.0 or Ws-Federation identity providers |
| Client to server | Port 80 or 443, HTTP/HTTPS for all clients (designers, Forms Workspace, Transformation Designer, MFPs); configure HTTPS |
| Server to server | HTTP, HTTPS or WCF NET.TCP; co-locate or physically protect, or use IPsec/HTTPS |
| Server to SQL | TCP/IP or Named Pipes; SSL encryption of the DB connection is optional |
| Data at rest | Images and metadata are stored in the Tungsten database via a system account; database-level encryption available; stored credentials use AES GCM and end-user passwords Scrypt (FIPS 140-2 approved) |
**Gotchas:** documents and images live in the database, so capture volume drives database growth.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix B: Active Directory synchronization
AD sync is passive (never writes to AD). AD object IDs are obfuscated (HEX) into TotalAgility Resource IDs and cannot be traced back. Uses LDAP queries with a search base (server name, optionally OU path or group), scope (Base, One level, Subtree) and attribute selection. Attributes used include `sAMAccountName`, `cn`, `distinguishedName`, `objectCategory`, `objectClass`, `objectGUID`, `objectSid`.
- Active items: list OUs, users and groups in OUs, then changed users/groups. Referral chasing is controlled by the server variable `AD_CHASE_REFERRAL` (one step writes `sAD_CHASE_REFERRAL`): true enumerates parent and external domains/forests, false parent and child domains.
- Deleted items: set `isDeleted=TRUE`; AD must move deleted objects to the Delete container; a resource is only removed from TotalAgility if it is not in use.
- Root level: imports all OUs; first sync slow, later only deltas; the default User container is never imported (avoids computers, printers, DCs).
- Middle level: imports the given OU and children (give full path, for example `SERVER_NAME/OU=Test Parent, OU=Test OU`); parent OU resources not imported.
- Group search: imports a group and its members (groups only); only in group search are User-container members imported, into the default category.
- Cross domain: needs trust; child domain members always imported, sub domain and external forest need chase referral true.
- Category within category: OU structure kept; parent OUs (not their contents) imported; name too long, duplicate or other DB constraint means the category is skipped, an error logged, and its resources go to the default category.
- Groups within groups: nested and cross-domain groups supported, circular groups tolerated (avoid them); retrieved by recursive LDAP queries per level; over-length names are skipped with a logged error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix C: Whitelist region based URLs for Tungsten provider
When the Tungsten provider is used for Generative AI, Knowledge Base or Extraction, outbound traffic from the application servers must be allowed to the regional endpoint:
| Region | URL |
|---|---|
| US | https://na.prd.ai.[cloud-domain].com |
| EU | https://eu.prd.ai.[cloud-domain].com |
| APAC | https://as.prd.ai.[cloud-domain].com |
How to whitelist a URL is in the Advanced Studio Help. If AI/extraction calls through the Tungsten provider fail on-premise, check this first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix F: Cross Origin Resource Sharing setting
`CorsAllowedOrigins` lists origins allowed to call the TotalAgility SDK APIs from a browser. Set it post-install in the Configuration Utility, **Web settings** tab: comma-separated origins (for example `http://CompName2.domain2,http://CompName1.subdomain1.domain1.com`), `*` for all, empty to disable (default).
**Gotchas:** a web app on another domain calling the SDK fails until its origin is listed. The Configuration Utility is on the installation media and must be copied to the TotalAgility server by hand, so this is a server-side setting; how it is set for a hosted cloud tenant is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
