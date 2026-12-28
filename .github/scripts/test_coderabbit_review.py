"""When a review is asked for. Offline."""
from datetime import datetime, timedelta, timezone
import unittest

from coderabbit_review import APP, DAYS, state

NOW = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)


def check(conclusion, app=APP, status="completed"):
    return {"app": {"slug": app}, "status": status, "conclusion": conclusion}


class Review(unittest.TestCase):
    def test_state(self):
        for expected, checks, days in (
                ("ask", [], 0),
                ("ask", [check("success", app="github-actions")], 0),       # our own tests are no review
                ("ask", [check("skipped")], 0),                             # CodeRabbit skipped it or met its limit
                ("reviewed", [check("skipped"), check("success")], 0),
                ("running", [check("skipped"), check(None, status="in_progress")], 0),
                ("old", [check("skipped")], DAYS + 1),
                ("reviewed", [check("success")], DAYS + 1)):
            with self.subTest(expected=expected, checks=checks):
                self.assertEqual(state(checks, NOW - timedelta(days=days), NOW), expected)


if __name__ == "__main__":
    unittest.main()
