# Local verification

Python 3.12.16 on Windows ran 8 tests. Bandit 1.8.6 reported zero medium or high severity findings across 4 Python files. The scan covers the Python sources listed below. Cloud configuration and live permissions require separate validation.

```text
test_empty_policy_data (test_policy_summary.PolicySummary.test_empty_policy_data) ... ok
test_excludes_enforced_results (test_policy_summary.PolicySummary.test_excludes_enforced_results) ... ok
test_success_and_report_failure_can_coexist (test_policy_summary.PolicySummary.test_success_and_report_failure_can_coexist) ... ok
test_background_event (test_review.SignIns.test_background_event) ... ok
test_duplicate_cannot_raise_count (test_review.SignIns.test_duplicate_cannot_raise_count) ... ok
test_missing_user (test_review.SignIns.test_missing_user) ... ok
test_one_application (test_review.SignIns.test_one_application) ... ok
test_window_boundary (test_review.SignIns.test_window_boundary) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.003s

OK
```

## Reproduce the scan

```sh
python -m pip install bandit==1.8.6
python -m bandit -ll policy_summary.py review.py test_policy_summary.py test_review.py
```
