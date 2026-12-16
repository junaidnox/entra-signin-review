# Microsoft Entra sign-in review

[![Lab checks](https://github.com/junaidnox/entra-signin-review/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/junaidnox/entra-signin-review/actions/workflows/checks.yml)

```mermaid
flowchart LR
    SigninLogs --> Interactive --> Correlation --> Triage
```

[Conditional Access lab](conditional-access/README.md) · [Watch the offline replay](demo.mp4)

A user reaches two applications after three unsuccessful interactive sign-ins. Which success deserves a closer look?

## Run the case

From the repository root, use Python 3.10 or newer. All sample records are synthetic. The Python replay runs locally without credentials or extra packages.

```sh
python review.py sample.json
python -m unittest -v
```

[Input records](sample.json) · [Expected output](expected.json) · [Tests](test_review.py)

## Decision

The sample flags sign-4 for the orders app. The payroll sign-in is excluded because the earlier failures belong to a different application. This prevents an unrelated success from being grouped into the same case.

The rule looks for at least three distinct nonzero results during the ten minutes preceding a success for the same user and application. The start of the window is inclusive. Each qualifying success gets its own evidence list. Three is a lab threshold. Tune it against normal retry behavior before using it operationally.

## Triage

Inspect result descriptions, authentication details and Conditional Access outcomes. Compare device and location context with the user's normal pattern and check for expected MFA or password recovery events. The sequence can occur during ordinary retries.

[Sentinel query](review.kql) uses a one-day input window and excludes the first ten minutes of successes to allow full context. The Python replay accepts a JSON array of selected SigninLogs fields for any supplied interval. It rejects conflicting duplicate IDs. The KQL assumes consistent event IDs and limits the displayed evidence to 20 IDs. Only the offline Python replay has been tested. Keep private samples under local/.

[Microsoft SigninLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)
