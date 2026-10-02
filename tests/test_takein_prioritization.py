"""Offline tests of the proposed rule only, not HTTP/model/database integration."""
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "api"))
from takein_prioritization import score_candidate, priority_status, rank_candidates


def candidate(name="Example", exposure=2, workload=5, value=4, readiness=4, risk=2):
    return dict(name=name, task_text="Fictional task for human review.", exposure_level=exposure,
                workload=workload, value=value, readiness=readiness, risk=risk, model_status="trained_model")


class PriorityTests(unittest.TestCase):
    def test_minimum(self):
        self.assertEqual(score_candidate(0, 1, 1, 1, 5), 0.0)

    def test_maximum(self):
        self.assertEqual(score_candidate(3, 5, 5, 5, 1), 100.0)

    def test_known_score(self):
        self.assertEqual(score_candidate(2, 5, 4, 4, 2), 80.0)

    def test_high_risk_not_shortlisted(self):
        result = rank_candidates([candidate("High risk", exposure=3, value=5, readiness=5, risk=5), candidate("Reviewable")])
        self.assertEqual([r["name"] for r in result["top_opportunities"]], ["Reviewable"])
        self.assertEqual(result["ranked_assessments"][1]["priority_status"], "defer_high_risk")

    def test_low_readiness(self):
        self.assertEqual(priority_status(2, 2, 1), "prepare_first")

    def test_zero_exposure(self):
        result = rank_candidates([candidate(exposure=0)])
        self.assertEqual(result["top_opportunities"], [])

    def test_top_three(self):
        result = rank_candidates([candidate(str(i)) for i in range(5)])
        self.assertEqual(len(result["top_opportunities"]), 3)
        self.assertEqual([r["priority_rank"] for r in result["ranked_assessments"]], [1,2,3,4,5])

    def test_ties_keep_input_order(self):
        result = rank_candidates([candidate("First"), candidate("Second")])
        self.assertEqual([r["name"] for r in result["ranked_assessments"]], ["First", "Second"])

    def test_all_require_human_review(self):
        result = rank_candidates([candidate(), candidate("Deferred", risk=5)])
        self.assertTrue(all(r["human_review_required"] for r in result["ranked_assessments"]))

    def test_invalid_ratings(self):
        for value in (0, 6, True, 2.5, "3"):
            with self.assertRaises(ValueError):
                score_candidate(2, value, 4, 4, 2)

    def test_empty_and_invalid_top_n(self):
        with self.assertRaises(ValueError):
            rank_candidates([])
        for top_n in (0, 4, True):
            with self.assertRaises(ValueError):
                rank_candidates([candidate()], top_n)

if __name__ == "__main__":
    unittest.main(verbosity=2)
