# Workspace and jobs: Monitoring

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Business monitoring overview and business events
- Business alerts and business targets
- Insight (analytics)
- Chapter 3: Monitoring - Business events, alerts, targets

## Business monitoring overview and business events
Business events record key business occurrences (cases opened, sales made, claims settled) with fields; business targets measure events against goals per period and filter; business alerts fire when an event's sum or count reaches a value and can start a job (e.g. send an email). Events can be raised by a process, form or business rule, associated with an activity, and exported/imported with targets and alerts.
**Where:** **Monitoring > Business events** › **New**.
| Setting | Limit |
|---|---|
| **Category** | Default working category |
| **Name** | Max 40 characters |
| **Description** | Optional, max 255 |
| **Fields** | **Name** + **Type**: **Single line of text** or **Number**; **Add** |
Modify opens **Edit business event**; delete via context menu.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/c_businessmonitor.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/c_bmevent.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/t_bmeventmanage.html

## Business alerts and business targets
An alert is an automatic action (usually a job on a process) when an event's sum or count reaches a value in an interval. A target is a goal to monitor an event against (e.g. one target per salesperson, filtered by name). Both are configured almost identically.
**Where:** **Monitoring > Business alerts** › **New** (**New business alert**); **Monitoring > Business targets** › **New** (**New business target**). Modify opens **Edit business alert** / **Edit business target**; delete via context menu.
| Setting | Alert | Target |
|---|---|---|
| **Category** | Default working category | Same |
| **Name** / **Description** | Max 40 / 255 characters | Same |
| **Create Job** | **None**, **Existing** (pick process) or **New** process; job created when conditions are met | Not present |
| **Event** | Business event to monitor | Same |
| **Interval** | **Hourly**, **Daily**, **Weekly**, **Monthly**, **Quarterly**, **Yearly** | Same without Hourly |
| **Criteria** | **Sum** or **Occurrences** | Same |
| **Field name** | With **Sum**: field to monitor; an operator defines the alert value | Same, against the target value |
| **Filter fields** | Field + operator + value; lets several alerts share one event | Same for targets |
**Gotchas:** The docs describe **Sum** as "Count of the event", which reads like a doc error (Sum is of a field; Occurrences counts). How targets are viewed or reported at runtime: Not stated in the docs (in these pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/c_bmalert.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/t_bmalertmanage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/c_bmtarget.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Monitoring/t_bmtargetmanage.html

## Insight (analytics)
Insight Studio builds reports, dashboards and analysis; Insight Views can be embedded in pages and navigation. Must be installed and integrated separately; available on-premise and on Azure. Installing creates the **Insight Users** and **Insight Admin** groups in the Default category. Launch from **Insight** in the navigation.
Workflow: connect data sources (relational databases, flat files, web services, Excel) › add records (business facts drawn from one or more tables) › define metrics › load data as a baseline › build and view dashboards › schedule automated data loads.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Insight/c_insightstudio.html

## Chapter 3: Monitoring - Business events, alerts, targets
- Business events: key events (cases open, sales made); raised by a process, form or business rule, or
  independently of processes; can be associated with an activity.
- Business targets: goal per event, with target value and filter criteria (e.g. one per salesperson).
- Business alerts: automatic action (a business process) when sum or occurrence of an event hits a value.
- Events, targets and alerts can be exported and imported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
