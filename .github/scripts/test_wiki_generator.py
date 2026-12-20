"""Tests for build_wiki: page generation and failure handling."""

from __future__ import annotations

import contextlib
import io
import re
import shutil
import tempfile
import unittest
import urllib.parse
from pathlib import Path

import wiki_generator as build_wiki


HERE = Path(__file__).resolve().parents[2]
SOURCES = tuple(sorted({page.source for page in build_wiki.PAGES}))
LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]*)\)")


def make_tree(root: Path) -> None:
    """Copy the documentation and stand-ins for linked non-document files."""
    for source in [*HERE.glob("*.md"), *(HERE / "docs").rglob("*.md"), HERE / "LICENSE"]:
        target = root / source.relative_to(HERE)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    (root / "example-server").mkdir()
    (root / "example-server" / "server.mjs").touch()


def relative_targets(text: str):
    for match in LINK_RE.finditer(text):
        target = match.group(1)
        if not target.startswith(("http://", "https://", "mailto:", "#")):
            yield target


def fenced_blocks(text: str) -> list[str]:
    blocks: list[str] = []
    current: list[str] | None = None
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith(("```", "~~~")):
            if current is None:
                current = [line]
            else:
                current.append(line)
                blocks.append("".join(current))
                current = None
        elif current is not None:
            current.append(line)
    return blocks


class BuildWikiTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        make_tree(self.root)

    def run_main(self, out_dir: Path) -> tuple[int, str, str]:
        original = build_wiki.__file__
        build_wiki.__file__ = str(self.root / ".github" / "scripts" / "wiki_generator.py")
        stdout, stderr = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = build_wiki.main(["build_wiki.py", str(out_dir)])
        finally:
            build_wiki.__file__ = original
        return result, stdout.getvalue(), stderr.getvalue()

    def test_build_and_write(self) -> None:
        pages = build_wiki.build(self.root)
        self.assertEqual(
            set(pages),
            {page.name for page in build_wiki.PAGES} | {"_Sidebar.md", "_Footer.md"},
        )
        for name, text in pages.items():
            self.assertFalse(text.startswith("---"), name)

        page_names = {name[: -len(".md")] for name in pages}
        for name, text in pages.items():
            for target in relative_targets(text):
                self.assertIn(urllib.parse.unquote(target.split("#")[0]), page_names, (name, target))

        originals = {"Home.md", "Connection-and-examples.md", "Guide-for-AI-agents.md",
                     "Tools.md", "Live-server-changelog.md", "Úvod.md",
                     "Připojení-a-příklady.md", "Průvodce-pro-agenty-AI.md"}
        self.assertTrue(originals <= set(pages))
        self.assertEqual(len(build_wiki.PAGES), 42)
        for page in build_wiki.PAGES:
            with self.subTest(page=page.name):
                related = [other for other in build_wiki.PAGES if other.role == page.role]
                same_language = [other for other in build_wiki.PAGES if other.language == page.language]
                self.assertEqual(len(related), 6)
                self.assertEqual(len(same_language), 7)
                for other in set(related + same_language) - {page}:
                    href = urllib.parse.quote(other.name[:-3], safe="")
                    self.assertIn(f"]({href})", pages[page.name])
                readme = (self.root / page.source).read_text(encoding="utf-8")
                self.assertEqual(fenced_blocks(readme), fenced_blocks(pages[page.name]))
                href = urllib.parse.quote(page.name[:-3], safe="")
                if page.role == "home":
                    self.assertIn(f"]({href})", pages["_Sidebar.md"])
                else:
                    self.assertNotIn(f"]({href})", pages["_Sidebar.md"])

        out_dir = self.root / "out"
        out_dir.mkdir()
        (out_dir / "notes.md").write_text("keep me\n", encoding="utf-8")
        result, stdout, _ = self.run_main(out_dir)
        self.assertEqual(result, 0)
        for name, text in pages.items():
            self.assertEqual((out_dir / name).read_text(encoding="utf-8"), text)
        self.assertEqual((out_dir / "notes.md").read_text(encoding="utf-8"), "keep me\n")
        self.assertIn("not generated: notes.md", stdout)

    def test_missing_link_raises_and_writes_nothing(self) -> None:
        index = self.root / "docs" / "en" / "README.md"
        index.write_text(
            index.read_text(encoding="utf-8") + "\n[bad](does-not-exist.md)\n",
            encoding="utf-8",
        )
        with self.assertRaises(build_wiki.WikiError) as caught:
            build_wiki.build(self.root)
        self.assertIn("docs/en/README.md", str(caught.exception))
        self.assertIn("does not exist", str(caught.exception))

        out_dir = self.root / "out"
        out_dir.mkdir()
        result, _, stderr = self.run_main(out_dir)
        self.assertEqual(result, 1)
        self.assertIn("docs/en/README.md", stderr)
        self.assertEqual(list(out_dir.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
