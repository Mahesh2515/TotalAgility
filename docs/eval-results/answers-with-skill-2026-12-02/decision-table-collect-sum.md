# DiscountRules decision table: Collect with Sum, expression outputs, version compare

## Answer

- **Adding up all matching rows:** set the rule's **Hit policy** to **Collect** and choose **Sum**. The default, **First found**, stops at the first true row, so it won't add anything up.
- **Expression as a row output:** no. The 2026.4 documentation says "Expressions cannot be used as rule outputs". A row can't hold `OrderAmount * 0.01`. Give each row a fixed numeric DiscountPct, or calculate afterwards in the process (see step 6).
- **Comparing version 2 with version 3:** the **Compare** command isn't available for decision tables. Use **Version history** instead. It opens each version read-only, and you compare them by eye.
- **When no row matches:** the documentation says **Include else condition** adds an else row whose outputs you edit. Set the else row's DiscountPct to 0. It does not say how the else row behaves under Collect, so test it (step 5).

## Steps (Advanced Studio)

1. Go to Workflow > Business rules > **New** > **Decision table**. Name it DiscountRules.
2. On the Design tab, use **Add input** to create `OrderAmount`. **Input** and **Show in table** are selected by default. Use a numeric type, for example Decimal or Currency.
3. Use **Add output** to create `DiscountPct` with a numeric type (not the default String). The documentation says that with Collect "all outputs must be numeric", and it warns when you switch to Collect.
4. Add a row for each band. Each row opens **New condition**, where you set the OrderAmount condition and a fixed DiscountPct value, for example 5. Add **Comments** if you want, then **Add**. Several rows can be true for the same order.
5. Open the General tab and set up the rule:
   - Set **Hit policy** to **Collect** and pick **Sum**. The options are Sum, Min, Max, Count and Average. The documentation's example is that rows with 10 and 20 give 30 under Sum.
   - Select **Include else condition**, which is clear by default. Edit the else row so DiscountPct is 0.
   - Test the no-match case with **Test** (File tab), using an OrderAmount below your lowest band. Check that you get 0.
   - If an unmatched order doesn't return 0, add a catch-all row with a condition that is always true and DiscountPct = 0. That is my workaround, not something the documentation describes.
6. If you need 1% of the order amount, use one of these:
   - Make DiscountPct the rate only, for example 1 for 1%. Then, after the rule, calculate the amount in the process with an Expression activity, for example `OrderAmount * DiscountPct / 100`.
   - Or put a fixed rate in each row's DiscountPct and use that in the later calculation.
   - In an Expression activity, a literal such as 0.01 is a double. Assigning it to a Decimal variable fails compilation, so store decimals in a Decimal variable first.
7. Save, test, then **Release**.
   - Save makes a minor version (0.1). Release makes a major version (1.0).
   - Only released rules are meant for production. Starting a job on a saved rule needs a development licence.
8. In the process, use a **Business rule activity**. It maps variables to the rule's inputs and outputs. Map `OrderAmount` to the input and `DiscountPct` to the output.

## Comparing version 2 with version 3

1. In Workflow > Business rules, open the context menu for DiscountRules and choose **Versions**. You can also use **File** > **Version history**.
2. Open version 2, then version 3. Each opens read-only. Only the latest version can be modified.
3. Compare the rows and the General tab settings by eye. Record the hit policy, the else row and each row's values.
4. Other aids that might help (the documentation does not say they compare versions):
   - Version history lists the modifier, date and comments for each version, so use **Save with comments** and **Release with comments**.
   - **File** > **Documentation** produces Word documentation.
   - **File** > **Developer tools** shows the JSON payload, and works read-only.
5. **Revert** discards your latest changes and saves the chosen version as the latest, so release it to create a new version. It changes the rule, so don't use it just to look at an old version.
6. Warning: deleting a version of a business rule deletes all earlier versions as well. Don't prune old versions if you want to compare later.

## Limits and assumptions

- You didn't state a deployment type or give me a tenant profile. I assumed TotalAgility 2026.4 on-premise, Advanced Studio. I found no on-premise restriction on decision tables or on the Collect hit policy in the notes I checked.
- **Not stated in the TotalAgility 2026.4 documentation:**
  - How the else row behaves with Collect.
  - Exactly where on the General tab the Sum aggregate is picked, beyond "Hit policy".
  - Any way to diff decision table versions. The nearest pages are the business rule version pages listed below.
- The documentation itself notes that step 3 of the create-a-decision-table page ("Add activities, decisions, and end nodes") appears copied from other rule types, so ignore it.
- The TotalAgility Studio **Rules** app edits existing decision tables but cannot create them, so build DiscountRules in Advanced Studio.

## Sources

- Create a decision table: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdecisiontable.html
- Business rule properties (hit policy, include else condition): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brproperties.html
- Modeling bar (File tab commands, Compare, Version history): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brmodelbar.html
- Work with business rules (versions, revert, compare): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brworkwith.html
- Business rule activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitybr.html
