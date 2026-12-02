// Template: C# activity script (process activity Type > Script > C#).
//
// Product facts in this file are quoted from these checked notes (audit findings):
//   findings/as-workflow-2.md        "C# activity", "VB.NET activity", Gaps list
//   findings/pdf-features-1.md       "Chapter 3: Script activities - Script, C#, VB .NET",
//                                    "Chapter 3: Activity types - manual vs automatic, safe scripting"
//   findings/pdf-best-practices.md   "Ch. 7 Developing a cloud-based solution",
//                                    "Ch. 11 ... C# activity, Visual Studio editor"
//   findings/pdf-architecture.md     "Safe scripting (code access security) in multi-tenancy and Azure"
//   findings/sdk-concepts.md         "API scope, support rule, SOAP vs JSON, cloud URL and sandbox restrictions"
//
// WHAT IS DOCUMENTED (the shape):
//   "using Agility.Server.Scripting.ScriptAssembly;", a class with a method marked
//   [StartMethodAttribute()] taking "ScriptParameters sp"; read via sp.InputVariables[...],
//   write via sp.OutputVariables[...]. (as-workflow-2.md)
//   "Inputs and outputs must be configured as activity inputs/outputs for the script to work."
//   (as-workflow-2.md)
//
// WHAT IS NOT STATED IN THE DOCS (decide, then check with Validate):
//   - the class name and method name (the VB.NET sample uses "Method1"; pdf-features-1.md);
//   - the return type (the VB.NET sample is a "Public Sub", so void is used here);
//   - the exact key format for sp.InputVariables (display name vs ID). The as-workflow-2.md
//     Gaps list says it "is not stated precisely". Variables can be "inserted by right-clicking
//     in the rule editor (inserts the variable ID); the variable must be in quotes, e.g.
//     ["Firstname"]" (pdf-features-1.md). The Best Practices examples write outputs "with
//     bracketed names (e.g. [FormattedText], [IsValid], [ErrorMessage])" (pdf-best-practices.md).
//   - the value type returned by sp.InputVariables[...]; convert explicitly.
//   "The doc's C# sample contains syntax errors (braces used as casts, mismatched
//   quotes/brackets); do not copy it literally." (as-workflow-2.md)
//
// HOW TO WORK (pdf-best-practices.md, Ch. 11):
//   "Write, edit and test C# in Visual Studio, then paste into the C# activity Configuration
//   tab, validate, test, then save and release the rule". In Visual Studio "reference
//   Agility.Server.Scripting.dll (default C:\Program Files\Tungsten\TotalAgility\CoreWorkerService)".
//   That path is an on-premise install folder. Not stated in the docs how a cloud-only user
//   gets this DLL.
//   "Quote variables: ["Firstname"], ["S1 (Process variable)"]. Use Validate before saving."
//   (as-workflow-2.md)
//
// REFERENCED DLLs (as-workflow-2.md):
//   "Compiled at design time; needs the full path to any referenced DLL for the compiler."
//   "At runtime .NET loading rules apply (not the file path): GAC first, then current directory
//   such as the .NET framework 64 folder."
//   Cloud: "Merge dependent DLLs into the custom DLL with ILMerge. Script activities cannot
//   reference third-party DLLs." (pdf-architecture.md)
//
// CLOUD RESTRICTIONS (Azure and on-premise multi-tenant):
//   - ".NET assemblies, user scripts and form actions are sandboxed; .NET assemblies must be
//     added to the TotalAgility Store and fully merged with no external dependencies"
//     (pdf-best-practices.md, Ch. 7).
//   - "The TotalAgility SDK cannot be invoked from custom code in activities or form actions"
//     (pdf-best-practices.md, Ch. 7). "script activities cannot call the SDK"
//     (pdf-architecture.md). Call the SDK "directly from the .NET activities or .NET actions
//     themselves" instead (sdk-concepts.md).
//   - Multi-tenant: C# scripts are "restricted (e.g. reading memory, file system or database of
//     other tenants). A script that tries to access the file system makes the activity fail and
//     the job suspend" (pdf-features-1.md).
//   - Allowed under safe scripting (pdf-architecture.md, written for multi-tenant): execute .NET
//     managed code; "Read/write the current tenant folder and subfolders"; "Call web services
//     over HTTP (internet access)"; "Access a public database if you have credentials".
//     Not allowed: another tenant's memory, file system or database, "the system folder or any
//     other folder"; registry; reboot; terminating processes; security critical methods.
//   - "Safe Scripting cannot be turned off in TotalAgility Azure" (pdf-architecture.md). For
//     Azure the guide states only that; the allowed/not-allowed list is written for multi-tenant.
//   - Errors you may see: file access outside the tenant folder "fails with a
//     System.Security.Permissions.FileIOPermission exception"; SDK and security-critical calls
//     fail with "Attempt to access security critical method" (pdf-architecture.md).
//   - "Decimal variables are converted to float in script activities, losing some precision."
//     (as-workflow-2.md, legacy Script activity topic)
//
// "using System;" and Convert.ToString are plain .NET, not from the notes; drop them if
// Validate objects. Fill in the <...> parts. Keep the script short; the Best Practices Guide sends very complex
// logic to "a custom DLL ... via the TotalAgility store in a .NET activity" (Ch. 11).

using System;
using Agility.Server.Scripting.ScriptAssembly;

public class <ClassName>                // class name not stated in the docs
{
    [StartMethodAttribute()]
    public void <MethodName>(ScriptParameters sp)   // return type not stated; VB sample is a Sub
    {
        // Inputs: each must be configured as an input of this activity.
        // Insert the variable with right-click in the rule editor so the key is exact.
        string <inputLocal> = Convert.ToString(sp.InputVariables["<InputVariable>"]);

        // Work. No file system, registry or SDK calls on a cloud tenant (see above).
        string <resultLocal> = <inputLocal>;

        // Outputs: each must be configured as an output of this activity.
        sp.OutputVariables["<OutputVariable>"] = <resultLocal>;
    }
}
