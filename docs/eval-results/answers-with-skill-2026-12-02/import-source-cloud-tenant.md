# AWS S3 import on an Azure-hosted tenant (TotalAgility 2026.4)

## Answer

Create a **Cloud file** import source with **Storage type** = **AWS S3 Bucket**. On your Azure tenant it can only run in **Direct** mode, through a **shared** Message Connector. The documentation says local connectors in Storage mode and in Direct mode are "Not supported" for a tenant, and that shared connectors are always Direct.

Because of that, **you cannot normalize to PDF/A in the import source**. The **Document normalization** tab does not exist in Direct mode or for shared connectors. Do the PDF/A step in the process with a **Document conversion** activity instead.

Two things I could not confirm from the documentation, so check them with Tungsten before you build:

- Whether your hosted tenant has a shared Message Connector pool. The docs disagree on Azure for shared connectors (see Limits).
- Who creates the DynamoDB table and which AWS credentials the connector uses. Both are on your side.

## Assumptions

- You did not give a version, deployment type or licence tier, and there is no tenant profile.
- I assumed 2026.4, a Tungsten-hosted Azure tenant, no on-premise Integration Server, and a licence tier that includes Advanced Studio.
- With an Integration Server the answer would change (see the last row of Limits).

## Steps

### 1. On the AWS side (before anything in Studio)

1. Create the S3 bucket and the folder the partner will deliver into.
   - Do not end the watched folder URL with a trailing slash. A trailing slash makes the S3 folder get deleted automatically.
2. Create a **DynamoDB table**:
   - Table name: `TungstenImportConnector`
   - Partition key: `FolderLock`, type String
   - Sort key: leave empty
   - Both names are case-sensitive.
   - The docs give no reason for this table.
3. Give the identity the connector uses these minimum permissions:

   | Resource | Actions |
   |---|---|
   | Buckets in the **Watched folder URL** | `ListBucket`, `GetBucketLocation` |
   | Objects in those buckets | `GetObject`, `DeleteObject`, `PutObject` |
   | The `TungstenImportConnector` table | `GetItem`, `DeleteItem`, `PutItem` |

   - The official sample IAM policy is invalid as printed. The DynamoDB ARN is unquoted, and the object resource is hard-coded as `testbucket` with spaces instead of `<BUCKET>`.
   - Fix it yourself: use `arn:aws:s3:::<BUCKET>/*` and quote the DynamoDB ARN.
   - The troubleshooting table mentions `AmazonS3FullAccess` and `AmazonDynamoDBFullAccess`. The docs do not reconcile these with the minimum permissions.
4. Create an **access key ID and secret access key** for that identity.
   - The **IAM Assume Role** authentication type needs TotalAgility to run on an Amazon EC2 instance. That is not your case, so use **Access Key**.
   - You also give the partner write access (a separate identity limited to their folder is sensible). The docs do not cover the partner side.
5. Message Connector base directory:
   - Add `https://*.s3.*.amazonaws.com/*` as the last entry under **Security options** > **Folder input base directory**.
   - Then **Save** and **Restart service**.
   - The docs say this is needed only once, and only if the Message Connector was installed before TotalAgility 2025.1.
   - On a hosted tenant the shared connector is Tungsten's to maintain. Ask Tungsten to confirm this entry is present. If you see "Access to the watched folder is denied by the configured folder input base directories", this is the cause.

### 2. Confirm the connector exists on the Tungsten side

- Ask Tungsten support or your hosting contact for a shared Message Connector pool for the tenant.
- Not stated in the TotalAgility 2026.4 documentation: how a hosted Azure tenant gets a shared pool. The docs describe the pool and its Tenant Management System only for on-premise multi-tenant.

### 3. In Studio

1. Go to **Import settings** > **New** (**New import connection**). Give it a **Name** and keep **Active** on.
2. If **Connection Type** is shown, choose **Shared connectors** and pick the **Shared Message Connector pool**.
   - The field is documented as shown only for on-premise multi-tenant with pools. If it is hidden on your tenant, you only get local connectors (see Limits).
3. Add an import source: **Import sources** add > **New import source**, **Type** = **Cloud file**, **Storage type** = **AWS S3 Bucket**.
4. Settings that matter:
   - **Watched folder URL**: in the S3 console, tick the folder, click **Copy URL** and paste it. No trailing slash.
   - **Authentication Type**: **Access Key**, then **Credential storage** (**Local** or **External**), **Access key** and **Secret access key**.
   - **Delete folder tree after importing files**: not supported for S3 (flat structure).
   - **Poll cycle in seconds**: minimum and default 5, maximum 86400.
   - **File detection mode**: **File not modified since** (default 60 s) or **Use trigger**.
   - **Message Connector service timeout**: default 1200 s.
   - **Test cloud file import**: run it.
5. On the Associated actions tab, choose the process and map the initialization variables (**Job type** = **Create new job**, or case options).
6. Run **Test connection**, then **Save**.

### 4. PDF/A in the process (instead of at import)

1. Create a **document conversion profile** in Advanced Studio and tick **Normalize PDF documents to PDF/A**.
   - **Output PDF format** defaults to PDF/A-2b.
   - Other options: PDF/A-1a/1b, 2a/2b/2u, 3a/3b/3u.
2. Add a **Document conversion** activity that uses the profile as the first step after the import.
   - It applies to any document regardless of import source.
   - It cannot be added to a Composite activity.
   - It runs on the Transformation Server.
3. Output may be downgraded for incompatible input. A PDF 1.5 input with PDF/A-1a, 2a or 3a gives PDF/A-1b, 2u or 3u. **Embed original source file** is only for PDF/A-3 outputs.

## Limits and documentation conflicts

- **Direct mode on Azure.**
  - The import connection page says a tenant (on-premise multi-tenant or Azure) supports only the shared connector (Direct).
  - The Administrator's Guide names Direct mode only for on-premise and on-premise multi-tenant.
  - The Features Guide says Ingest Shared Connectors is "only on-premise multi-tenant".
  - The topics disagree on Azure. Treat the shared-connector route as the documented one, but confirm it with Tungsten.
- **Local connectors are the other possibility, and they depend on an Integration Server.**
  - The "local connector shown in a tenant" is the Integration Server configuration.
  - On an Integration Server the docs allow Storage and Direct (One-One).
  - With an Integration Server and Storage mode, the **Document normalization** tab would exist. That would need an on-premise install, which you said you do not have. For an S3 source it adds nothing except that tab.
- **Direct mode trade-offs.**
  - No notification settings, no document archiving, no normalization tab.
  - Messages are not stored in the connector, and there is no history and no download or rerun of messages.
  - A message TotalAgility rejects is renamed or moved at the source. For files it is locked with a `.?????+99999.locked` suffix.
  - If the import to TotalAgility fails, it is retried hourly until removed manually.
  - These are documented differences. Check them against your partner process.
- **Max concurrent polls** (default 1, max 5): on Azure it is available only if **Override Maximum Ingest Threads** is configured in the Tenant Management System.
- **Multiple-instance mode** is mandatory for multi-core applications such as cloud-based import sources.
- **Not stated in the TotalAgility 2026.4 documentation:**
  - The menu path to the **Import settings** page. The docs give only "Integration > Import settings".
  - The purpose of the DynamoDB table.
  - How a hosted tenant is given a shared pool.

## Sources

- AWS S3 prerequisites: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_awss3.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_awss3prerequisites.html
- Configure AWS S3 import source: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_aws3config.html
- Cloud file import source: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetcloudfile.html
- Import connection (Storage vs Direct, environment table): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html
- Document conversion profile: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docconvprofilenew.html
- Administrator's Guide (Message Connector modes): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
