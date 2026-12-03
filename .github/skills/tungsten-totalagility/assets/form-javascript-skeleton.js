// Template: script for a form JavaScript action (form action Type = JavaScript, code in the
// Script box).
//
// Product facts in this file are quoted from these checked notes (audit findings):
//   findings/as-ui-3.md            "JavaScript action", "Global variables" (Secure property),
//                                  "Where code can be supplied in this lane's pages"
//   findings/as-ui-2.md            "Session validation"
//   findings/pdf-best-practices.md "Ch. 7 Building forms: Form loading events and Javascript/.NET actions",
//                                  "Ch. 4 Security: data at rest ..."
//
// DOCUMENTED FUNCTIONS (the only ones this template uses). "Predefined functions (always
// prefixed Forms.SDK.), usable on Desktop, Mobile, Tablet and all capture forms" (as-ui-3.md):
//   Forms.SDK.GetGlobalVariableValue(variableName)
//   Forms.SDK.UpdateGlobalVariableValue(variableName, value)
//   Forms.SDK.GetFormVariableValue(variableName)
//   Forms.SDK.UpdateFormVariableValue(variableName, value)
//   Forms.SDK.GetControlValue(controlName)        e.g. Forms.SDK.GetControlValue('textbox1.Label');  (control.property)
//   Forms.SDK.UpdateControlValue(controlName, value)
// Any other Forms.SDK name is not in the notes: do not invent one.
//
// RESTRICTIONS AND TIMING:
//   - "Array form variables cannot be read/updated." (as-ui-3.md)
//   - "Invalid variable/control names raise an error message." (as-ui-3.md)
//   - "Form elements cannot be accessed from the form Onload event." (as-ui-3.md)
//   - Event order: 1 Loaded, 2 BeforeRender, 3 AfterRender. "Use AfterRender (or control events
//     like TextChanged/Clicked) for Javascript that reads DOM" and never put Javascript actions
//     that touch the DOM in Loaded (pdf-best-practices.md, Ch. 7).
//   - "Server-side actions in one event run synchronously in order, but sets for different events
//     run asynchronously from the client; do not rely on Loaded actions finishing before
//     BeforeRender/AfterRender actions" (pdf-best-practices.md, Ch. 7).
//   - Secure global variables: "update only through server-side actions (client-side such as
//     Same page corrupts it)" (as-ui-3.md). This script runs client side: do not call
//     UpdateGlobalVariableValue on a Secure global variable.
//   - "Use secure global variables in forms": "Global variables in forms are visible and
//     editable in the browser" (pdf-best-practices.md, Ch. 4). Never trust a value read here for
//     a security decision.
//   - Session validation is a form setting, "default clear: no valid session required"
//     (as-ui-2.md). Select it on forms that must not be used anonymously.
//
// Fill in the <...> names. Control names use control.property, as in the documented example.

// Read
var <sourceValue> = Forms.SDK.GetControlValue('<controlName>.<Property>');
var <formValue> = Forms.SDK.GetFormVariableValue('<FormVariableName>');

// Work (plain JavaScript; DOM access only when the action runs in AfterRender or a
// control event such as Clicked or TextChanged)
var <result> = <sourceValue>;

// Write
Forms.SDK.UpdateFormVariableValue('<FormVariableName>', <result>);
Forms.SDK.UpdateControlValue('<targetControlName>.<Property>', <result>);
