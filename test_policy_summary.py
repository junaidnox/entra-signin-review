import json
import unittest
from pathlib import Path
from policy_summary import summarize


class PolicySummary(unittest.TestCase):
    def test_success_and_report_failure_can_coexist(self):
        sample = Path(__file__).parent / "conditional-access" / "sample.json"
        self.assertEqual(summarize(json.loads(sample.read_text())), {
            "reportOnlyFailure": 1, "reportOnlyNotApplied": 1,
            "successfulSignInWithPolicyFailureEvaluations": 1})

    def test_excludes_enforced_results(self):
        self.assertEqual(summarize([{"Id": "a", "IsInteractive": True,
            "ConditionalAccessPolicies": [{"id": "p", "result": "failure"}]}]), {})

    def test_empty_policy_data(self):
        self.assertEqual(summarize([{"Id": "b", "IsInteractive": True,
                                     "ConditionalAccessPolicies": None}]), {})
