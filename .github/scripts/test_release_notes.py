"""Exercise the tagged release check without contacting the public registry."""
import io
import json
import re
import runpy
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from live_release_notes import SOURCE, sections, with_live_notes

SCRIPT = Path(__file__).with_name("release_notes.py")
VERSION = json.loads(Path("example-server/package.json").read_text(encoding="utf-8"))["version"]
NAME = "cz.psihotelchyne/dog-hotel"


class RegistryCheck(unittest.TestCase):
    def test_matching_entry(self):
        body = json.dumps({"server": {"name": NAME, "version": VERSION}}).encode()
        with patch("urllib.request.urlopen", return_value=io.BytesIO(body)) as fetch, \
                patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                redirect_stdout(io.StringIO()) as notes:
            runpy.run_path(str(SCRIPT))
        fetch.assert_called_once()
        entries = sections(SOURCE.read_text(encoding="utf-8"))
        if VERSION in entries:
            self.assertEqual(notes.getvalue().strip(), with_live_notes("", "v" + VERSION, entries).strip())
        else:
            changelog = Path("docs/en/release-changelog.md").read_text(encoding="utf-8")
            expected = re.search(r"(?ms)^## " + re.escape(VERSION) + r" \([^\n]+\)\n(.*?)(?=^## |\Z)", changelog)
            self.assertIsNotNone(expected)
            self.assertEqual(notes.getvalue().strip(), expected[1].strip())

    def test_source_priority_and_fallback(self):
        original = Path.read_text
        for live_match in (True, False):
            def read(path, *args, **kwargs):
                if path == SOURCE:
                    key = VERSION if live_match else "unrelated"
                    return f"## {key} (2026-01-01)\n- Live note\n"
                if path == Path("docs/en/release-changelog.md"):
                    if live_match:
                        raise AssertionError("Fallback must not be read when live notes exist")
                    return f"## {VERSION} (2026-01-01)\n- Fallback note\n"
                return original(path, *args, **kwargs)

            with self.subTest(live_match=live_match), patch.object(Path, "read_text", read), \
                    patch.object(sys, "argv", [str(SCRIPT)]), redirect_stdout(io.StringIO()) as notes:
                runpy.run_path(str(SCRIPT))
            if live_match:
                self.assertIn("- Live note", notes.getvalue())
                self.assertIn("Live server changelog (Wiki)", notes.getvalue())
                self.assertNotIn("Fallback note", notes.getvalue())
            else:
                self.assertEqual(notes.getvalue().strip(), "- Fallback note")

    def test_refuses_unverified_entry(self):
        for body in ({"name": NAME, "version": VERSION + ".1"},
                     {"name": "other/server", "version": VERSION}, {}):
            data = json.dumps({"server": body}).encode()
            with self.subTest(body=body), \
                    patch("urllib.request.urlopen", return_value=io.BytesIO(data)), \
                    patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                    self.assertRaisesRegex(SystemExit, "MCP Registry"):
                runpy.run_path(str(SCRIPT))

    def test_missing_empty_or_duplicate_notes_block_release(self):
        heading = f"## {VERSION} (2026-01-01)\n"
        original = Path.read_text
        for notes in (None, "# No release", heading, heading + "[See notes](release-changelog.md)\n", (heading + "- body\n") * 2):
            def read(path, *args, **kwargs):
                if path == SOURCE:
                    return "## unrelated (2026-01-01)\n- Other change\n"
                if path == Path("docs/en/release-changelog.md"):
                    if notes is None:
                        raise FileNotFoundError("docs/en/release-changelog.md")
                    return notes
                return original(path, *args, **kwargs)

            with self.subTest(notes=notes), patch.object(Path, "read_text", read), \
                    patch("urllib.request.urlopen") as fetch, \
                    patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                    self.assertRaisesRegex((FileNotFoundError, SystemExit), "docs/en/release-changelog.md"):
                runpy.run_path(str(SCRIPT))
            fetch.assert_not_called()

    def test_registry_outage_or_invalid_json_blocks_release(self):
        for reply in (TimeoutError("timeout"), io.BytesIO(b"{")):
            with self.subTest(reply=reply), patch("urllib.request.urlopen", side_effect=[reply]), \
                    patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                    self.assertRaisesRegex(SystemExit, "Cannot verify MCP Registry"):
                runpy.run_path(str(SCRIPT))


if __name__ == "__main__":
    unittest.main()
