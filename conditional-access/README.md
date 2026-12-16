# Conditional Access evidence lab

**Question** — Would a report-only policy have interrupted a successful interactive sign-in?

This exercise uses an existing policy and the Microsoft Entra What If tool. The KQL is provided for tenant validation. The example in this repository runs locally.

1. In a tenant you administer, use Entra ID → Conditional Access → Policies → What If. Select a test user, application, platform and device conditions. Record which policy applies. Repeat with a single condition changed. Availability depends on licensing and permissions.
2. If SigninLogs is already available in your authorized workspace, inspect [the aggregation query](review.kql). Compare the policy's report-only evaluations with your scenario. An empty result can reflect missing logs, a short observation window or no matching policy.
3. Compare outcomes by policy. A report-only failure describes the policy evaluation. The actual sign-in can still succeed. An interrupted evaluation may require user interaction. A policy outside scope is a separate outcome.
4. Document the scenario, expected outcome, observed outcome, possible cause of mismatch and next review step. Keep identifiers and tenant exports private. Use fictional examples for public demonstrations.

## Offline comparison

From the repository root run `python policy_summary.py conditional-access/sample.json`. The fixture contains one successful sign-in that would fail a policy and another where the policy was outside scope. One duplicate row must count once. The script uses synthetic aliases and only emits totals.

[What If policy tool](https://learn.microsoft.com/en-us/entra/identity/conditional-access/what-if-tool) · [Report-only outcomes](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only) · [Sign-in schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)
