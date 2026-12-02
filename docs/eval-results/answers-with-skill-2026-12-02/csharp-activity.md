# C# activity: FIRSTNAME + LASTNAME -> FULLNAME

## Answer

In a TotalAgility C# activity you read process variables through `sp.InputVariables["..."]` and write them through `sp.OutputVariables["..."]`. `sp` is the `ScriptParameters` argument of the method marked `[StartMethodAttribute()]`. A variable only works in the script if you first add it to the activity as an input (to read it) or an output (to write it). Skipping that step is the usual reason this fails.

## Script

```csharp
using System;
using Agility.Server.Scripting.ScriptAssembly;

public class FullNameScript
{
    [StartMethodAttribute()]
    public void BuildFullName(ScriptParameters sp)
    {
        // Read: FIRSTNAME and LASTNAME must be configured as INPUTS of this activity.
        string first = Convert.ToString(sp.InputVariables["FIRSTNAME"]);
        string last  = Convert.ToString(sp.InputVariables["LASTNAME"]);

        string full = (first + " " + last).Trim();

        // Write: FULLNAME must be configured as an OUTPUT of this activity.
        sp.OutputVariables["FULLNAME"] = full;
    }
}
```

The class name `FullNameScript` and method name `BuildFullName` are my choices. The documentation does not state required names. The documented parts are the `using Agility.Server.Scripting.ScriptAssembly;` line, a method marked `[StartMethodAttribute()]` that takes `ScriptParameters sp`, and the `sp.InputVariables[...]` / `sp.OutputVariables[...]` access.

## Steps in Advanced Studio

1. Open the process and select the activity. Under the **Type** list choose **Script > C#**. A default template script appears in the rule editor.
2. Configure **FIRSTNAME** and **LASTNAME** as inputs of the activity, and **FULLNAME** as an output. Per the documentation: to read a process variable in a script, add it as an input; to set one, add it as an output.
3. Replace the template with the script above.
4. Select **Validate** until it passes, then save. Validate before saving.

## How variables are written in the script

- The variable name goes in double quotes inside the brackets, for example `["Firstname"]` or `["S1 (Process variable)"]`. The documentation says the variable must be in quotes to be valid.
- You can insert a variable by right-clicking in the rule editor. The documentation says this inserts the variable ID. Use that to get the key exactly right. If you paste code from Visual Studio, variable IDs in double quotes are recognised as variables.
- A server variable is shown as `Variable name [Server variable]`. The VB.NET page says this form must be quoted. The C# page states no equivalent, so check it in Validate.

## Things the documentation does not settle

- **Key text.** The documentation does not say precisely whether the key is the variable's display name or its ID. Its examples are `["Firstname"]`, and `FirstName` / `Fullname` in the VB.NET sample. I wrote `"FIRSTNAME"`, `"LASTNAME"` and `"FULLNAME"` from your names. If Validate rejects a key, or the output stays empty, delete the key and re-insert the variable with right-click in the rule editor.
- **Value type.** The documentation does not state what type `sp.InputVariables[...]` returns. `Convert.ToString(...)` is plain .NET and handles any type. Remove it if Validate objects. A null input becomes an empty string, so the `Trim()` keeps a missing name from leaving a stray space.
- **Return type.** The documentation does not state a return type. The VB.NET sample is a `Public Sub`, so `void` is used here.
- **Do not copy the vendor's printed C# sample.** It contains typos: `{string}` casts, `sp.OutputVariables"[fullname]"`, unbalanced brackets, and `firstname` vs `firstName` mixed. The documentation lists this as a known conflict.

## Limits that apply

- **Assumptions.** You did not give a version or deployment type, so I assume TotalAgility 2026.4 documentation and an unknown deployment (cloud, on-premise multi-tenant or on-premise). This script touches only process variables, so it should not run into the restrictions below.
- **Restrictions on Azure and multi-tenant.** The C# activity is sandboxed on Azure and on-premise multi-tenant. A script that touches the file system makes the activity fail and the job suspend, and the TotalAgility SDK cannot be called from it.
- **Decimal inputs.** Decimal variables are converted to float in script activities. That is stated for the legacy Script activity and may not apply to C#. It does not affect string concatenation.
- **Errors.** If the script fails at run time, the job is suspended (exception EXP0022, "C# Script Activity Failed"). Nobody is notified unless you design exception handling.

## Sources

- C# activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityscriptcsharp.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscriptcsharp.html
- Script activity group, variable access: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpscript.html
- VB.NET variant: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscriptvbdotnet.html
- Features Guide (sample and safe scripting): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
