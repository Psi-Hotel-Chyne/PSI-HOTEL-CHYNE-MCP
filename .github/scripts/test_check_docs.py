"""Check the legacy Markdown link rules with offline fixtures."""
import tempfile
import unittest
from pathlib import Path

from check_docs import check_links


class DocumentationLinks(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.source = self.root / "source.md"
        (self.root / "p(1).md").write_text("## Výstup\n```sh\n## Výstup\n```\n## Výstup\n", encoding="utf-8")

    def test_links_and_fenced_headings(self):
        self.source.write_text(
            "```md\n[a](nonexistent.md)\n```\n`[inline](nonexistent.md)`\n"
            "[valid](p(1).md#v%C3%BDstup-1)\n[invalid](p(1).md#v%C3%BDstup-2)\n",
            encoding="utf-8",
        )
        self.assertEqual(check_links(self.root, self.source), ["source.md: missing heading p(1).md#v%C3%BDstup-2"])

    def test_rejects_bad_destinations(self):
        self.source.write_text("[empty]()\n[space](a b.md)\n[missing](other.md)\n[escape](../outside.md)\n",
                               encoding="utf-8")
        self.assertEqual(len(check_links(self.root, self.source)), 4)


if __name__ == "__main__":
    unittest.main()
