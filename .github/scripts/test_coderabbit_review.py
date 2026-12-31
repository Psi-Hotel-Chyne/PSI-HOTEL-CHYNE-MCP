"""When a review is asked for and with whose token. Offline."""
from datetime import datetime, timedelta, timezone
import json
import os
import subprocess
import unittest
from unittest import mock

from coderabbit_review import APP, COMMAND, DAYS, SECRET, main, state

NOW = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)


def check(conclusion, app=APP, status="completed"):
    return {"app": {"slug": app}, "status": status, "conclusion": conclusion}


class Review(unittest.TestCase):
    def test_state(self):
        for expected, checks, days in (
                ("ask", [{**check("success"), "app": None}], 0),            # a check of no app
                ("ask", [check("success", app="github-actions")], 0),       # our own tests are no review
                ("ask", [check("skipped")], 0),                             # CodeRabbit skipped it or met its limit
                ("reviewed", [check("skipped"), check("success")], 0),
                ("running", [check("skipped"), check(None, status="in_progress")], 0),
                ("old", [check("skipped")], DAYS + 1),
                ("reviewed", [check("success")], DAYS + 1)):
            with self.subTest(expected=expected, checks=checks):
                self.assertEqual(state(checks, NOW - timedelta(days=days), NOW), expected)

    def ask(self, event, secret="owner"):
        """Run main() against a made-up GitHub with an old commit; returns its exit code and the writes."""
        writes = []

        def gh(command, env=None, **_):
            path, env = command[2], env or dict(os.environ)
            if "--method" in command:
                writes.append((command[4], path, command[6], env["GH_TOKEN"]))
                return mock.Mock(stdout="")
            self.assertEqual((env["GH_TOKEN"], env.get(SECRET)), ("reads", None))      # a read never sees the secret
            answer = ({"check_runs": []} if "check-runs" in path else
                      {"commit": {"committer": {"date": "2026-01-01T00:00:00Z"}}} if "/commits/" in path else
                      [{"number": 2, "head": {"sha": "abc"}}])
            return mock.Mock(stdout=json.dumps(answer))

        known = {"GITHUB_REPOSITORY": "o/r", "GITHUB_EVENT_NAME": event, "GH_TOKEN": "reads", SECRET: secret}
        with mock.patch.dict(os.environ, known), mock.patch.object(subprocess, "run", gh), mock.patch("builtins.print"):
            return main(), writes

    def test_the_owner_asks(self):
        asked = [("POST", "repos/o/r/issues/2/comments", f"body={COMMAND}", "owner")]
        self.assertEqual(self.ask("push"), (0, asked))
        self.assertEqual(self.ask("schedule"), (0, []))     # an old commit is not asked about for ever
        self.assertEqual(self.ask("push", ""), (1, []))     # no secret: a red run, not a silent one


if __name__ == "__main__":
    unittest.main()
