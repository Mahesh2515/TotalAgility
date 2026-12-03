<!--
Template: test plan checklist for a process, case definition, case fragment, business rule or
custom service.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-workflow-3.md       "Test plans (concept and test scripts)", "Test plans: execution steps and assertions",
                                  "Test plans: test data, execution and script maintenance", "Test a business rule (quick execute)"
  findings/as-basics.md           "Test suites (automated testing)"
  findings/as-deploy-system-1.md  "Deploy a package to a deployment server", "Package export options"
  findings/pdf-best-practices.md  "Ch. 7 Building processes: Process testing ...", "Ch. 7 Building forms: Test forms ...",
                                  "Ch. 7 Business rules (maintainability and testing)"
-->

# Test plan checklist: <item name>

Item type: <business process | case definition | case fragment | business rule | custom service>
Version under test: <version>   Tester: <name>   Date: <date>

## 1. Plan the cases

"A test plan is a set of test cases (test scripts) per business process, case definition, fragment, business rule or custom service. Aim: one test per independent path, with data and assertions." (as-workflow-3.md)

- [ ] Every independent path of the map has one test case ("Test all process paths before production", pdf-best-practices.md Ch. 7).
- [ ] Every XOR and branching rule has a case for each outcome, including the default path.
- [ ] Each exception path has a case.
- [ ] Cases are listed in the process design sheet, section 10.

| Case name (unique) | Path | Initialization data | Steps to execute | Assertions |
|---|---|---|---|---|
| <name> | <activities> | <values> | <activities in order> | <type: expected> |

## 2. Before you build the scripts

- [ ] The item is "the latest saved or released, valid version (e.g. not with missing end node, missing link, invalid rule configuration)". Locked items show the list view only. (as-workflow-3.md)
- [ ] Where: "open item > **File** tab > **Test plan** > **New test script**" (as-workflow-3.md).
- [ ] Initialization data, Case data (fragments only) and Server data are set before **Start**; "they cannot be changed during execution; after editing use **Restart test**" (as-workflow-3.md).

## 3. Steps and assertions

- [ ] Execute steps run through to the end node. "Activity not in the execution path = test fails." "restart after every edit." (as-workflow-3.md)
- [ ] For nodes that become pending more than once, there are enough test data configurations: "not enough configurations = fail" (as-workflow-3.md).
- [ ] Each case has at least one assertion: "No activity to execute or assertion to check = fail" (as-workflow-3.md).
- [ ] Assertion types used fit the check: **Activity**, **Event**, **State**, **Variable value**. Variable value assertions do not cover "Complex, Dynamic complex, Checklist, Data backbone" (as-workflow-3.md).
- [ ] Test data options chosen per activity: **Apply for all iterations**, **Skip execution** (automatic only), resource data, **Complete as system** (manual only), variable data (as-workflow-3.md).

## 4. Run

- [ ] Run all: "**File** > **Test plan** > **Execute**"; results on the **Results** tab (as-workflow-3.md).
- [ ] Business rules also tested with the quick test: "Modeling bar **File** tab > **Execute test**" with varied inputs (as-workflow-3.md; pdf-best-practices.md Ch. 7 "Use the built-in business rule testing feature with varied inputs").
- [ ] For several items, a test suite: "**Testing > Test suites** › **New**". "A failing test case stops its own test plan; other plans continue." (as-basics.md)
- [ ] Faster reruns: "Use restart in the job viewer at the changed node ... instead of a new job; some changes still need a new job or job upgrade" (pdf-best-practices.md Ch. 7).
- [ ] Sub-processes tested on their own: "Subprocesses/embedded processes always use the latest version: make them runnable and testable in isolation" (pdf-best-practices.md Ch. 7).
- [ ] Forms: "Test business rules and integration items in isolation before wiring into forms" (pdf-best-practices.md Ch. 7).

## 5. Carry the tests to the next environment

- [ ] Test plans travel with the item: package export option **Test plan** "Exports test plans ... On import, plans come in but the setting reverts to off on the target" (as-deploy-system-1.md).
- [ ] Deployment to a deployment server: "**Execute test plans** (default selected): deployment only succeeds if all test cases pass" (as-deploy-system-1.md).

## 6. Result

| Case | Result (passed / failed) | Reason if failed | Fixed in version |
|---|---|---|---|
| <name> | | | |
