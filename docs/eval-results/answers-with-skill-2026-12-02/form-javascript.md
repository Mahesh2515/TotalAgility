# JavaScript action: txtAmount x 1.21 into form variable TOTAL

## Answer

Use a form action of **Type** = **JavaScript** and read and write with the documented `Forms.SDK` functions. Do not use the DOM. One point is not documented: the exact property name that returns the textbox's entered value. The only documented example reads `textbox1.Label`, which is the control's label caption, not the typed value. The Textbox property table lists a **Text** property, so the code below uses `txtAmount.Text`. Treat that as the first thing to test.

## Code (Script box of the JavaScript action)

```javascript
// Reads textbox txtAmount, multiplies by 1.21, writes to form variable TOTAL.
var raw = Forms.SDK.GetControlValue('txtAmount.Text');   // 'Text' property: verify, see Limits
var amount = parseFloat(String(raw).replace(',', '.'));   // value may arrive as a string
if (isNaN(amount)) {
    amount = 0;
}
var total = Math.round(amount * 1.21 * 100) / 100;        // 2 decimals, avoids 10.999999
Forms.SDK.UpdateFormVariableValue('TOTAL', total);
```

The `replace(',', '.')` is only there in case a user types a decimal comma. Remove it if the textbox is a Numeric or Decimal field type.

## Steps in Studio

1. Create form variable **TOTAL** as a simple type. Use **Decimal** if you want decimals. The documented form variable types are Array, Boolean, Byte, Date, Decimal, Numeric, Data object and String. Array variables cannot be used with these functions.
2. Make sure no form control is also called **TOTAL**. If a control and a form variable share a name, the control wins in actions and at runtime.
3. Set **txtAmount** to **Field type** Decimal (or Numeric or Currency) if it should hold a number. Field type is String by default.
4. Add an action: **Type** = **JavaScript** (default name `JavaScriptAction1`) and paste the code in the **Script** box.
5. Attach the action to an event that runs after the user has typed. Use a control event such as **TextChanged** or **Clicked** on a button, or the form's **After render** event.
6. Validate the form, then run it and check that TOTAL holds amount x 1.21.

## Restrictions that apply (all from the 2026.4 documentation)

- **Not in Loaded.** Form elements cannot be accessed from the form Onload (Loaded) event. Do not put this action there. The best-practice rule is to use After render or control events such as TextChanged or Clicked for JavaScript that reads controls.
- **Allowed functions only.** The documented functions are:
  - `Forms.SDK.GetGlobalVariableValue`
  - `Forms.SDK.UpdateGlobalVariableValue`
  - `Forms.SDK.GetFormVariableValue`
  - `Forms.SDK.UpdateFormVariableValue`
  - `Forms.SDK.GetControlValue`
  - `Forms.SDK.UpdateControlValue`

  Do not use any other `Forms.SDK` name. They work on Desktop, Mobile, Tablet and all capture forms.
- **Names are checked.** An invalid variable or control name raises an error message. Names must match exactly.
- **No arrays.** Array form variables cannot be read or updated.
- **Control property name.** `GetControlValue` takes `control.property`. The documented example is `textbox1.Label`. The documentation does not state which property returns a textbox's entered value. `Text` is in the Textbox property table, so try `txtAmount.Text` first. Not stated in the TotalAgility 2026.4 documentation: whether `.Text` is the right name for reading the value in this function. If it fails, a Same page action can map the textbox to a form variable, and your script can then read that variable with `GetFormVariableValue`.
- **Secure global variables.** Do not write to one from this script. They must only be updated by server-side actions. This does not affect TOTAL, which is a form variable.
- **Client side only.** The script runs in the browser. Users can see and change values there, so do not trust TOTAL for pricing, approval or security decisions. Recompute 1.21 server side (process rule or .NET) if the number matters.
- **Alternative with no code.** A **Same page** action with an expression (the **fx** rule editor) can assign `txtAmount * 1.21` to TOTAL, and it is validated with **Validate**. Use it if you do not need JavaScript. The documentation does not state the exact expression syntax for a control reference in these notes, so pick the control in the editor rather than typing it.
- **Form-level functions.** If you move the code into a form-level JavaScript function (form properties > **Settings** tab > **Configure** next to **JavaScript** > **JavaScript functions** > **Save**), an invalid script makes the form fail to load at runtime. Which objects are available inside those functions is not stated.
- **Control access.** For some controls the input element's name is not populated, so DOM methods can fail. The documentation points to `Ext.getCmp()`. You do not need it here because `Forms.SDK` is used.

## Assumptions

- Version and deployment not given, so this assumes TotalAgility 2026.4. No tenant profile was available and the version and deployment type were not stated. The form JavaScript action is described the same way for cloud and on-premise in the references. I found no cloud restriction for it.
- Nothing was run on a tenant. The code is untested.

## Sources

- JavaScript action: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionjavascript.html
- Textbox control: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptextbox.html
- Toolbox and control access (Ext.getCmp, control and variable name clash): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelements.html
- Same page action: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsamepage.html
- Form-level JavaScript functions: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropsettings.html
