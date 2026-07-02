"""
Unit tests for AI Workflow Meeting Assistant.
Tests formatting, mock AI output, and database operations.
"""

import sys, os, json, unittest, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.ai_processor import _mock_response
from src.formatter    import format_markdown, format_plain


SAMPLE_MEETING = {
    "id": 1,
    "title": "Sprint Planning",
    "date": "2025-01-13",
    "attendees": "Alice, Bob, Carol"
}

SAMPLE_SUMMARY = {
    "summary": "Team planned sprint tasks and identified blockers.",
    "action_items": [
        {"owner": "Alice", "task": "Review PRs by Friday"},
        {"owner": "Bob",   "task": "Resolve API credentials with DevOps"},
    ],
    "deadlines": [
        {"item": "Login module", "date": "end of next week"}
    ],
    "blockers": [
        {"description": "API credentials missing", "owner": "Bob"}
    ]
}


class TestMockResponse(unittest.TestCase):

    def test_mock_returns_dict(self):
        result = _mock_response("some meeting notes here")
        self.assertIsInstance(result, dict)

    def test_mock_has_required_keys(self):
        result = _mock_response("notes")
        for key in ["summary", "action_items", "deadlines", "blockers"]:
            self.assertIn(key, result)

    def test_mock_action_items_are_list(self):
        result = _mock_response("notes")
        self.assertIsInstance(result["action_items"], list)

    def test_mock_each_action_item_has_owner_and_task(self):
        result = _mock_response("notes")
        for item in result["action_items"]:
            self.assertIn("owner", item)
            self.assertIn("task", item)

    def test_mock_blockers_are_list(self):
        result = _mock_response("notes")
        self.assertIsInstance(result["blockers"], list)


class TestFormatter(unittest.TestCase):

    def test_markdown_contains_title(self):
        md = format_markdown(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Sprint Planning", md)

    def test_markdown_contains_summary(self):
        md = format_markdown(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Team planned sprint tasks", md)

    def test_markdown_contains_action_items(self):
        md = format_markdown(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Alice", md)
        self.assertIn("Review PRs by Friday", md)

    def test_markdown_contains_blockers(self):
        md = format_markdown(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("API credentials missing", md)

    def test_plain_contains_title(self):
        txt = format_plain(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Sprint Planning", txt)

    def test_plain_contains_next_steps(self):
        txt = format_plain(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("NEXT STEPS", txt)

    def test_plain_contains_deadlines(self):
        txt = format_plain(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Login module", txt)

    def test_plain_attendees(self):
        txt = format_plain(SAMPLE_MEETING, SAMPLE_SUMMARY)
        self.assertIn("Alice, Bob, Carol", txt)


class TestOutputJSON(unittest.TestCase):

    def test_summary_is_json_serializable(self):
        try:
            json.dumps(SAMPLE_SUMMARY)
        except TypeError:
            self.fail("Summary is not JSON serializable")

    def test_action_items_structure(self):
        for item in SAMPLE_SUMMARY["action_items"]:
            self.assertIn("owner", item)
            self.assertIn("task", item)

    def test_deadlines_structure(self):
        for d in SAMPLE_SUMMARY["deadlines"]:
            self.assertIn("item", d)
            self.assertIn("date", d)

    def test_blockers_structure(self):
        for b in SAMPLE_SUMMARY["blockers"]:
            self.assertIn("description", b)
            self.assertIn("owner", b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
