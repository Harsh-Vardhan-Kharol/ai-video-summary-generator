"""
Week 19 (14-12-2026 - 18-12-2026)
Task: Finalize scoring integration

Why this matters:
The final output must carry support information through both graph and display
paths without overwriting the extractor's own confidence value.

What this script does:
Verifies that accepted records reach the graph batch, borderline records are
placed in the review batch, and rejected records are withheld from both.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from ml.nlp.tests.test_combined_pipeline import CombinedPipelineTests


if __name__ == "__main__":
    names = [
        "test_creates_revision_specific_graph_and_display_payloads",
        "test_pipeline_policy_routes_borderline_records_to_review_batch",
        "test_unsupported_words_are_not_sent_to_graph",
    ]
    suite = unittest.TestSuite(CombinedPipelineTests(name) for name in names)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(not result.wasSuccessful())


# WEEK OUTPUT CONTRACT:
# Input: evidence-linked NLP records plus a ConfidencePolicy.
# Output: accepted records in graph_batch, review-required records in
# review_batch, and rejected records withheld from both batches while retained
# in the returned output for display and audit.
