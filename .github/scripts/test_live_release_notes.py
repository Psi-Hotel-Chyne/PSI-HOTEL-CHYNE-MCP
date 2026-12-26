"""Offline tests for the shared Wiki / release notes integration."""
import json
import os
import unittest
from unittest.mock import patch

from live_release_notes import END, START, SOURCE, sections, with_live_notes, sync_existing


class LiveReleaseNotes(unittest.TestCase):
    def setUp(self):
        self.entries = sections("# Changelog\n\n## 2.27.0 (2026-12-26)\n\n- Live change\n"
                                "\n## 2.2.0 (2026-12-25)\n\n- Other change\n")

    def test_exact_version_and_idempotence(self):
        old = "- Repository note\n"
        new = with_live_notes(old, "v2.27.0", self.entries)
        self.assertIn(old, new)
        self.assertIn("- Live change", new)
        self.assertNotIn("- Other change", new)
        self.assertEqual(new, with_live_notes(new, "v2.27.0", self.entries))
        self.assertEqual(old, with_live_notes(old, "v2.27.1", self.entries))
        self.assertEqual(old, with_live_notes(old, "v2.2", self.entries))

    def test_update_only_managed_block(self):
        old = with_live_notes("Manual intro", "v2.27.0", self.entries) + "Manual footer\n"
        updated = with_live_notes(old, "v2.27.0", {"2.27.0": "- Corrected"})
        self.assertTrue(updated.startswith("Manual intro\n\n"))
        self.assertTrue(updated.endswith("Manual footer\n"))
        self.assertIn("- Corrected", updated)
        self.assertNotIn("- Live change", updated)
        self.assertEqual(updated.count(START), 1)
        self.assertEqual(updated.count(END), 1)

    def test_invalid_sources_and_markers(self):
        heading = "## 2.27.0 (2026-12-26)\n"
        for text in ("# empty", heading, (heading + "- note\n") * 2):
            with self.subTest(text=text), self.assertRaises(ValueError):
                sections(text)
        for body in (START, END, END + START, START + START + END):
            with self.subTest(body=body), self.assertRaises(ValueError):
                with_live_notes(body, "v2.27.0", self.entries)

    def test_real_canonical_source(self):
        actual = sections(SOURCE.read_text(encoding="utf-8"))
        self.assertTrue(actual)

    def test_sync_paginates_and_edits_body_only(self):
        unchanged = with_live_notes("Already synced", "v2.2.0", self.entries)
        pages = [[{"id": 1, "tag_name": "v2.27.0", "body": "Original", "draft": False},
                  {"id": 2, "tag_name": "v2.27.0", "body": "", "draft": True}],
                 [{"id": 3, "tag_name": "v1.0.0", "body": "", "draft": False},
                  {"id": 4, "tag_name": "v2.2.0", "body": unchanged, "draft": False}]]
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo"}), \
                patch("live_release_notes.gh_api", side_effect=[json.dumps(pages), "{}"]) as api:
            sync_existing(self.entries)
        self.assertEqual(api.call_count, 2)
        self.assertEqual(api.call_args_list[0].args, (
            "repos/owner/repo/releases?per_page=100", "--paginate", "--slurp"))
        call = api.call_args_list[1]
        self.assertEqual(call.args, ("repos/owner/repo/releases/1", "--method", "PATCH", "--input", "-"))
        payload = json.loads(call.kwargs["payload"])
        self.assertEqual(set(payload), {"body"})
        self.assertIn("Original", payload["body"])
        self.assertIn("- Live change", payload["body"])


if __name__ == "__main__":
    unittest.main()
