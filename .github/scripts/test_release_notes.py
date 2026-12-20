"""Exercise the tagged release check without contacting the public registry."""
import io
import json
import runpy
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).with_name("release_notes.py")
VERSION = json.loads(Path("example-server/package.json").read_text())["version"]
NAME = "cz.psihotelchyne/dog-hotel"


class RegistryCheck(unittest.TestCase):
    def test_matching_entry(self):
        body = json.dumps({"server": {"name": NAME, "version": VERSION}}).encode()
        with patch("urllib.request.urlopen", return_value=io.BytesIO(body)) as fetch, \
                patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                redirect_stdout(io.StringIO()) as notes:
            runpy.run_path(str(SCRIPT))
        fetch.assert_called_once()
        self.assertTrue(notes.getvalue().strip())

    def test_refuses_unverified_entry(self):
        for body in ({"name": NAME, "version": VERSION + ".1"},
                     {"name": "other/server", "version": VERSION}, {}):
            data = json.dumps({"server": body}).encode()
            with self.subTest(body=body), \
                    patch("urllib.request.urlopen", return_value=io.BytesIO(data)), \
                    patch.object(sys, "argv", [str(SCRIPT), "v" + VERSION]), \
                    self.assertRaisesRegex(SystemExit, "MCP Registry"):
                runpy.run_path(str(SCRIPT))


if __name__ == "__main__":
    unittest.main()
