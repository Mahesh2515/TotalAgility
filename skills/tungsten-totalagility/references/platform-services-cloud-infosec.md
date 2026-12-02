# Platform services: Cloud InfoSec

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- TotalAgility Cloud: hosting model, tenants and environments (InfoSec Primer)
- TotalAgility Cloud: Azure services, data flow and regions
- TotalAgility Cloud: cryptographic controls
- AI services in TotalAgility Cloud: inventory, GDPR and regulation
- AI model testing, file formats and customer monitoring duties
- Azure AI services: Document Intelligence and OpenAI LLMs (data flow)
- TotalAgility Enterprise: Knowledge discovery and Azure AI Search
- Azure AI Search security, Tungsten Clarity and DocAI Accelerators
- TotalAgility Cloud: business continuity, high availability and DR
- Integration Server for TotalAgility Cloud (InfoSec Primer)
- TotalAgility Cloud: authentication, authorization and access control
- TotalAgility Cloud: maintenance, upgrades and release cadence
- TotalAgility Cloud FAQ: limits, data retention, databases, compliance

## TotalAgility Cloud: hosting model, tenants and environments (InfoSec Primer)
TotalAgility Cloud is a fully managed SaaS version of TotalAgility on the Tungsten Cloud, which runs on Microsoft Azure. Primer revision history runs to June 19, 2026 (cryptographic controls section added).

- Shared infrastructure (compute, networking) but each customer has its own dedicated tenant with segregated storage and database. A "Dedicated Instance" (isolated infrastructure, single-tenant Azure VNet, no shared networking) is an extra-cost upgrade.
- Cloud includes all on-premise features plus cloud-specific components (elastic scaling). Can connect to customer on-premise or cloud systems of record.
- The customer sits only in the TotalAgility Cloud Production Network, which has no connection to the Tungsten corporate network (where Tungsten's own Development and QA environments are). Tungsten deploys a "Live" and a "Dev" instance to host each tenant.
- A deployment = three Azure Cloud Services: live, dev, and the Tenant Management System, each split into a web role and worker roles. Multiple worker roles make up the core components; each role has at least two instances in live and scales dynamically.
- Three environments by default; more can be purchased:

| Environment | Purpose | URL pattern |
|---|---|---|
| Non-production | Development | https://`<customer>-` + `<env>.<totalagilityregion>.dev.[cloud-domain].com/` (wrapped in source) |
| Non-production | User Acceptance Testing (UAT) | same `.dev.[cloud-domain].com` pattern |
| Live | Production processing | https:// + `<customer>.<totalagilityregion>.[cloud-domain].com/` (wrapped in source) |

- One virtual network for all Cloud Service components, with subnets for production and development; all development environments share one subnet (they share one Cloud Service). Multi-region deployments use a separate VNet per region.
**Gotchas:** Environments are reachable only through their URLs; no access is granted to the underlying file system. The primer says all development environments share one Cloud Service and one subnet (it does not discuss isolation between them; reading that as shared infrastructure is inference).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud: Azure services, data flow and regions
- Traffic: TLS 1.2 over HTTPS port 443 only; no other ports needed. Web Roles receive traffic and pass it to Worker Roles, which may temporarily store data in the dedicated Azure SQL Database, Azure Table Storage and Azure Blob Storage. Data is deleted from Table and Blob storage per the retention timelines the customer sets in TotalAgility.
- Azure SQL: all TotalAgility databases, in an elastic pool. Azure table storage: transactional data; one storage account shared among tenants of an instance by default, dedicated accounts possible. Azure blob storage: documents and images.
- AI services used: Azure Document Intelligence, Azure OpenAI (TotalAgility also supports OpenAI and custom LLMs), Azure AI Search (Knowledge Discovery Service).
- Availability Zones with zone redundant storage; paired regions for geo redundant storage.

| Geography | Primary | Backup |
|---|---|---|
| United States | US West | US East |
| Canada | Azure Canada Central (Toronto) | Azure Canada East (Quebec) |
| Europe (EU) | Azure Europe North (Ireland) | Azure Europe West (Netherlands) |
| Asia Pacific | Azure Australia East (New South Wales) | Azure Australia Southeast (Victoria) |

Other regions: ask the Tungsten account team.
- Sub-processors: Salesforce (support cases, may hold personal data), New Relic (page load metrics, no client/personal data). Optional by configuration: Google Cloud Platform Cloud Vision API (Tungsten Clarity; US or EU processing), AuthenticID on AWS (Tungsten ID Verification; US or EU), Base64 (some Document Libraries; location depends on library/model).
- Tungsten cloud operations: cloud portal restricted by IP; Azure Active Directory roles; virtual firewalls with VNet inbound/outbound rules; WAF; antivirus; monthly third-party vulnerability scans; Trusec 24/7 log monitoring. Development uses Veracode, Burp Suite and Qualys scanning. Customers are notified before releases, which are pushed to production cloud.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud: cryptographic controls
| Area | Control |
|---|---|
| Database | Azure SQL Transparent Data Encryption, AES-256, service-managed keys; Azure point-in-time restore |
| Storage | Azure Storage encryption AES-256, Microsoft-managed keys |
| Web API / Web UI | TLS 1.2 or higher; web traffic through Azure Application Gateway with WAF |
| TLS cipher policy | ECDHE, AES-GCM, forward secrecy preferred, RC4 disabled |
| Certificates | RSA-4096, issued by Sectigo, renewed before expiry |
| User passwords | PBKDF2-HMAC-SHA512, 100,000 iterations, 128-bit salt, 256-bit hash (SSO is the advised method) |
| API authentication | OAuth 2.0 short-lived bearer tokens signed RS256 |
| Federated SSO | SAML 2.0 with the customer identity provider; token signatures RS256, RS384, RS512 validated from IdP metadata; unsigned tokens blocked |
| Keys | Service-managed and Microsoft-managed keys; token signing keys rotated manually when required |
**Gotchas:** No customer-managed key option is stated; keys are platform managed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## AI services in TotalAgility Cloud: inventory, GDPR and regulation
Categories: pre-trained Tungsten models (OCR, computer vision); tools to train your own models (classification, separation, data location, extraction); pre-trained third-party models (OCR, NLP, sentiment); third-party cloud-hosted models (OCR, generative AI LLMs) included in subscription; optional cloud add-ons (Document Libraries, OCR); connectors for third-party or customer-hosted LLMs. The client controls whether, what and when data goes to a model and is the data controller.

| Feature | Model / provider (* = cloud service dependency) |
|---|---|
| OCR | Tungsten proprietary (OmniPage); optional Azure Document Intelligence*, Google Vision* |
| ICR (handwriting) | ParaScript FormXtra, Google Vision* |
| Suggested Fields | Tungsten Yolo-based neural network |
| Keyword-Value-Pair, Check Mark, Table Locators | Tungsten Yolo-based neural network |
| All Copilots and GenAI Activities | LLM, Azure OpenAI* |
| Auto Extract Locator | LLM, Azure OpenAI* |
| NLP (entities, sentiment, summaries) | InMoment |
| Document Libraries (optional add-on) | Tungsten* or third-party (Microsoft*, Base64*) |
| Document Fraud Detection (optional add-on) | Resistant.ai* |

- GDPR: pre-trained Tungsten and third-party models are static and not retrained with customer data. Customer-trained models: Tungsten has no visibility of them or their training data; the platform can encrypt models and training sets. Advice: retrain often, drop old data, track end-customer IDs per training sample for right-to-be-forgotten requests.
- EU AI Act: TotalAgility classed as Limited Risk; Tungsten does not provide or fine-tune GPAI models. AI tools in TotalAgility produce only text, so California AB 2013 and SB 942 are said not to apply.
- Generative AI use cases: (a) automation activities, agents and chat controls in forms: client controls prompts and content and is responsible for monitoring results; (b) Copilot for extraction and Copilot for development: user files combined with Tungsten prompts and context; Copilot for development generates workflow/form/data model layouts in Advanced Studio from a description or images; (c) TotalAgility Enterprise Knowledge discovery agent activity: RAG pipeline (embed prompt, vector search, NLU result ranking, LLM answer).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## AI model testing, file formats and customer monitoring duties
Formats Tungsten uses when testing each AI area (the primer lists these per feature):

| AI area | Formats |
|---|---|
| DocAI Studio (OCR accuracy, Copilot for Extraction) | BMP, GIF, JPEG, PDF, PNG, TIFF |
| Generative AI | BMP, GIF, JPEG, PDF, PNG, TIFF |
| AI Knowledge Base | BMP, DOCX, HTML, JPEG, PDF, PNG, PPTX, TIFF, XLSX |
| Copilot for Development | CSV, GIF, JPEG, PNG, TXT, WEBP, XML |
| Azure Document Intelligence OCR Provider | PNG (format TotalAgility sends to Document Intelligence) |

- GenAI test methods: human evaluation, negative testing, prompt injection testing, automated build verification, question-answer RAG benchmarks. Load tests include 100-500 page documents, 1000 and 100,000 batch runs, 800+ page knowledge base ingestion. Results are not published.
- Model version pinning: the Tungsten-hosted GenAI model version is tied to the TotalAgility release the client runs; urgent break/fix or security model updates can be applied without notice; behaviour changes appear in release notes.
- Tungsten highly recommends (a recommendation, not a stated requirement) that customers unit-test, benchmark and monitor their own models, agents, knowledge base configurations and GenAI steps (chunking, seeds, temperature, prompts change results). Tools: Extraction benchmarks, test scripts/plans/suites, sampling and checking ratios (Set sampling and checking ratios), including for online learning.
**Gotchas:** These format lists are test-set formats, not a formal support statement.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## Azure AI services: Document Intelligence and OpenAI LLMs (data flow)
- Tungsten-managed Azure Document Intelligence and OpenAI LLM/embedding models are hosted in the same region as the cloud tenant (US, Canada, EU or Australia); self-hosted clients using Tungsten-hosted capacity can pick a region.
- Access is through a Tungsten proxy service over TLS 1.2+ with short-lived API keys based on the customer licence; separate key per TLS session.
- Clients can instead point at their own Azure subscription (including containerized on-premise Azure Document Intelligence) or, for OpenAI models, an OpenAI-hosted subscription; data is then processed in the client's subscription and the client pays.
- Azure Document Intelligence: inputs and results deleted within 24 hours, not used for training; latest version used by default; user selects prebuilt read or layout model and hosting region US, EU or APAC.
- OpenAI: prompts and responses processed in the tenant geography (US, EU or Australia) but may move between regions within it. Tungsten has modified abuse monitoring approval, so Microsoft does not store prompts/completions and no human review happens. Azure Guardrails content filters: Block and Annotate for Violence, Hate, Sexual, Self-Harm at low blocking level; Prompt shields against jailbreak and indirect attacks.

LLM configuration options (several can be kept at once):

| Option | Details |
|---|---|
| Tungsten Hosted LLM | In subscription volume; regions US, EU, Australia; no retention or training reuse; `GPT4.1-mini`, `GPT-3-large` (embeddings for Knowledge Discovery) on Azure |
| OpenAI Connectors | OpenAI GPT 4 and 5 models, via OpenAI or Azure; for Copilot for Development and Extraction, Generative AI chat and activities |
| Custom LLM | Any LLM, SLM, LCM, fine-tuned LM or custom RAG/chat; for self-hosted LLMs, Generative AI chat and activities; connects the Generative AI chat control to third-party agents |

- AI model upgrades: each region has a Production endpoint and an NVT (Next Version Test) endpoint with the newer model; customers can test on NVT and may choose to use it in production. Upgrade timelines are announced by Cloud Services.
- Tungsten RPA Cloud AI (optional add-on): customer supplies AWS/Azure/Google endpoints and keys; data processed in the customer's subscription.
**Gotchas:** The primer lists Copilot for Development and Extraction under OpenAI Connectors but not under Custom LLM (inference: Copilots may not work with a custom LLM; not stated).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Enterprise: Knowledge discovery and Azure AI Search
Enterprise-only. Adds storage and analysis of large unstructured documents for RAG (agents and GenAI chatbots). Documents chunked by semantic layout, page or fixed size. Pre-configured AI and storage, or replace with the client's Azure/OpenAI endpoints and keys. Third-party services: Azure Document Intelligence, OpenAI chat completions and embeddings on Azure, Azure AI Search.
- Each tenant has its own Azure AI Search deployment; no data co-mingling or shared API keys. What is stored and for how long is controlled by the client's implementation; Tungsten has no visibility.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## Azure AI Search security, Tungsten Clarity and DocAI Accelerators
- Azure AI Search per tenant: TLS 1.3 for all network traffic; AES 256 at rest with Tungsten Cloud Services managed keys; API keys managed and rotated by Cloud Services, never shown in configuration screens; the only access is through the provided TotalAgility activities; monitored by Tungsten Cloud Security Center; hosting and backup in the selected region (US, Canada, EU, Australia).
- Google Vision (brand Tungsten Clarity): separately licensed optional add-on for OCR and ICR; region chosen at order (EU, US or Australia); TLS 1.2+; data kept only as long as processing needs, not used for training.
- Tungsten DocAI Accelerators: optional, separately licensed pre-built document models provided by Tungsten, Azure Document Intelligence and Base64; document type decides vendor model and processing location. Service sits in Tungsten EU and US data centers and can use US third-party services for some document types.
**Gotchas:** Tungsten retains a redacted/anonymized copy of documents processed by DocAI Accelerators to improve and train models, unless the customer selects **Enable automatic document type improvement** in Advanced Studio (System > System settings > System > General). The primer's wording makes the opt-out direction unclear; check the setting's own help before relying on it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud: business continuity, high availability and DR
- Regions with at least three Azure Availability Zones. Web and worker roles spread across zones; a zone loss can cause a slowdown of no more than 30 minutes while autoscaling scales up. ZRS, GZRS and Azure SQL Zone Redundant Database are synchronous.
- Region failover: geo redundant storage (LRS x3 in primary, async copy to the secondary region, LRS x3 there). Failover to the paired region (the primer names US Central) runs a manually launched Terraform script: provision SQL Server and accounts, restore databases, deploy VNet, subnets, WAF, DNS, load balancer, public IPs, then the Tenant Management System, Dev and Live Cloud Services. Only triggered if all data centers in the primary region are unreachable.
- No customer VMs; Azure auto-scales web and worker roles, minimum two roles, no maximum. Two deployment options: standard and enhanced high availability (details not stated).
- Backups: Azure point-in-time restore, near real-time, kept up to 35 days (FAQ); shared-vs-dedicated FAQ says database backups every minute with 14 days of storage, stored in a separate Azure location. Geo-redundant backup schedule is customer-specific if a secondary site is chosen.
- DR testing: full DR test about one month after the customer licence starts, then every calendar year.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## Integration Server for TotalAgility Cloud (InfoSec Primer)
Separate on-premise component for secure communication between the customer's data center and TotalAgility Cloud: import content on-premise and send it to the cloud, and/or let the cloud send data to the on-premise Integration Server for export to systems of record.
- Services are configured at install to point to the cloud tenant.
- Stores no data; users and data live in the cloud; users logging in to an Integration Server are authenticated against TotalAgility Cloud.
- Pulls work by polling the TotalAgility Cloud database; outbound connector only, pushing/pulling to/from the tenant and using the certificate on the tenant site.
- Runs automatic activities only. Mainly for import/export and integration with on-premise systems of record.
- Several Integration Servers can point at one tenant; can be scaled out for HA and load balancing.
- No additional licensing; included with TotalAgility Cloud.
- Not mandatory: without it the customer must open a firewall port publicly (optionally restricted to the tenant's source IP). Customer applications can call TotalAgility Cloud through published REST and SOAP web services (TLS 1.2, SSO, secure sessions).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud: authentication, authorization and access control
- Every action requires a logged-on registered user; the Logon action creates a Session ID used in later calls. Typical login is SSO via Federated Security (for example Active Directory FS) using claims-based WS Federation or SAML.
- Federated security: user claim mappings decide how an existing user is matched (username or email address); the match-to selection must be mapped to a claim, not typed. Rules set the Category and Groups a new user joins after authentication; ACLs add further privileges.
- ACLs control who can work with transformation projects, cases, processes, business rules, dashboards and resources.
- Case/process access types: Functional access (Creation, Suspend, Terminate, On Hold, Restart, Customize, Job Details); Maintenance access (Full Control, Read / Write, Read Only, None); Administrative Security via the predefined Administrators group (Operations, Archiving, Recovery); Hierarchy Security (supervisors see and reassign/delegate reports' work queues).
- Work allocation: groups (often mirroring LDAP) and roles (fixed or floating); business rules can pick the best user at runtime; exceptions alert and reallocate when a user is unavailable.
- Key vault: Azure Key Vault; each dedicated instance has its own; keys rotated only annually and at TotalAgility version upgrades; logs go to Log Rhythm. Bring your own key is not supported.
- Tungsten staff access: ticketed, justified, approved by the Director of Cloud Services; vetted Cloud Services staff only; MFA (Microsoft Authenticator); separate domain with no trust to the corporate network; logged to Azure AD and Azure Sentinel SIEM / SOC. Customer Support has no Azure access and can only log in to TotalAgility when the customer grants access; a tool gives Support system logs without customer-sensitive data.
- Logs: sent to Azure Sentinel, kept at least 12 months; 24/7 SOC. Network security: firewalls, Azure WAF, security center, modification alerts, IDS, anomaly detection.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud: maintenance, upgrades and release cadence
- Planned maintenance: one Saturday per month from 22:00 (Central Time in AMS, GMT in EMEA, AEST in APAC); can start at midnight on request. Emergency security patch window nightly midnight to 4:00 local zone; outages possible. At least 36 hours notice of maintenance.
- Microsoft server patching is automatic; patching after each Patch Tuesday monthly, no outages.
- Upgrade timing (the primer gives several figures): TotalAgility releases reach the cloud typically six weeks after core release; 36-hour notice for hot patches, 30-day notice for major versions; development environments upgraded 30 days before test/production. Another FAQ: release deployed to customer Dev tenants 30 days after launch, then 60 days later to Test and Production tenants; notice at least two weeks before an environment upgrade; upgrade of test/production can be paused if bugs are found. Shared-instance FAQ: Dev/UAT/Production upgrades 20-30 business days apart, 30 days notice.
- Dedicated instance: upgrade timing agreed mutually; the primer words the ceiling as a wish (Tungsten "wishes to stay no more than two minor releases behind the current version"), and states that the upgrade cannot be delayed indefinitely.
- Urgent patches can be applied outside notice periods.
**Gotchas:** Plan regression testing of solutions in the dev environment during the window between dev and production upgrades.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## TotalAgility Cloud FAQ: limits, data retention, databases, compliance
| Topic | Answer |
|---|---|
| Extra database | On request, one additional database per environment for use by processes; backed up with the environment; counts toward storage. |
| Storage limits | Per tenant, covers databases and storage combined; depends on contracted document and user volumes; can be increased commercially. Architecture Guide: the Monitoring system task checks Database and Capture Documents storage limits in Azure. |
| Data retention | Managed by Cloud Services after TotalAgility 8.0: default 6 months (up to contracted storage limit); operational log data one year and 45 days; change by support ticket. |
| RTTS in cloud | Yes, selectable configuration option (near real-time OCR, extraction, mobile ID verification); extra cost, buy RTTS document volume. Supported on shared and dedicated. |
| Performance | Cloud optimized for throughput by default; no per-component performance stated; scheduling depends on process priorities, thread pools, synchronous flag. New Relic tracks Workspace page loads. |
| Packages / DevOps | Packages module builds solutions and migrates between environments; deployment servers and schedules give continuous deployment; test plans can run before deployment and abort on failure; automatic rollback if configured on the target. |
| Pen testing | Annual Tungsten pen test; customer may commission a third-party pen test. |
| Certifications | SOC 2 Type 1 and 2; ISO 27001 (since January 2023); PCI certified; EU North/West regions usable for French health data (HDS, with ISO 27001). |
| VNet IP range | Must not overlap Tungsten ranges; alternate range on conflict. |
| Database schema | Database and schema access only by the application and Cloud Services; encryption at database level, not schema level. |
| Escrow | Source and AI code in escrow with Innosafe, Inc. |

Shared vs dedicated instance: each shared tenant has its own databases, storage and encryption keys; dedicated runs in its own Azure subscription. No bandwidth throttling, no differences in latency, support level, performance guarantees, or allowed process types. VPNs are not allowed. Compute resources (CPU models, RAM) cannot be customized. No theoretical maximum capacity. Responsibility matrix lists items (deployment, monitoring, backups, security and logging, patching, upgrades, solution configuration, user setup); the converted text loses which column each item belongs to.
**Gotchas:** VPNs are not allowed in either model, so on-premise connectivity goes through the Integration Server or a published, IP-restricted endpoint.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf
