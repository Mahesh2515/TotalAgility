# Worked examples: Samples

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Split Process map (sample)
- Access data in a nested list (worked example)
- Simple process map example (email logged-on users)

## Split Process map (sample)
Sample map that splits a root folder into new folders of two documents each (10 documents gives 5 folders). Nodes: **Get Document List**, **Loop Documents**, **Row Found** (no documents = process stalls), **New Folder Needed?**, **Create Folder**, **Move Doc**, **Folder Full?**, **Reset Total**, **Increment Total**.
**Gotchas:** On-premise only, not Azure. Import it from the TotalAgility installation folder; it lands in your working category.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_splitprocessmap.html

## Access data in a nested list (worked example)
Pattern for iterating nested arrays in a data model: pull each list row into its own Data object variable with a Loop node, then loop the next level.
Model: OrderBook with customerList (List) > currentOrders (List) > items (List, with price Number).
Process "Order Book Processing": variables Data object customers / Current Order / item, Bool found flags (default False), Short indexes (default 1), Decimal Grand Total = 0.
Nodes: RESTful service Get Order Book (GET, JSON, response to Order Book) > Loop Each Customer (**Complex variable** Order Book.customerList, **Current index**, **Updated index**, **Row found**, **Return** Top level, map customerList column to customers) > Decision > Expression reset index to 1 > Loop Each Current Order (customer.currentOrders) > Decision > Expression reset index > Loop Each Item (Current Order.items) > Decision > Expression Calculate Total (Grand Total + item.price) > ordinary activity Publish Report > End.
**Gotchas:** reset the inner index to 1 before each inner loop.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_datamodelarraysupport.html

## Simple process map example (email logged-on users)
.NET nodes: GetSession (UserId, LogOnProtocol 7) into SessionId; `GetLoggedOnUsers` into a Dynamic complex variable Users (Column1 mapped to Resource Id); loop node (Complex Variable Users, Start Index / Upadated Index UserCount starting 1, Row found UserFound, Number of Columns 1, Column1 into ResourceId); decision node condition UserFound "=true", with an end node added to it and its True Path set to GetUserEmailAddress; .NET node `GetResourceEmailAddress`; email node to EmailAddress; loop back.
**Gotchas:** in the decision Condition Text the variable must be dragged in; typing it does not work.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/simpleprocessmap.html
