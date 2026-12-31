"""Offline checks for the six public entry points. Never execute README commands."""
from collections import Counter
import json
import re
import shlex
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
LANGUAGES = ('en', 'cs', 'sk', 'pl', 'de', 'uk')
FRONT_PAGE = 'docs/README.md'
READMES = tuple(f"docs/{language}/README.md" for language in LANGUAGES)
CONNECTIONS = tuple(f"docs/{language}/connection.md" for language in LANGUAGES)
READS = {"get_hotel_info", "check_availability", "get_price_quote", "prepare_inquiry_form"}
REGISTRY = "https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest"
OBS = "https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP"


def blocks(text):
    return re.findall(r"^```([^\n]*)\n(.*?)^```[ \t]*$", text, re.M | re.S)


class PublicDocs(unittest.TestCase):
    def test_examples_are_json(self):
        for file, language in zip(CONNECTIONS, LANGUAGES):
            with self.subTest(file=file):
                configs, calls = [], []
                for lang, body in blocks((ROOT / file).read_text(encoding="utf-8")):
                    if lang == "json":
                        value = json.loads(body)
                        if "jsonrpc" in value:
                            calls.append(value)
                        else:
                            configs.append(value)
                    elif lang == "sh" and "curl" in body:
                        args = shlex.split(body.replace("\\\n", " "))
                        self.assertEqual(args.count("--data"), 1)
                        calls.append(json.loads(args[args.index("--data") + 1]))
                self.assertGreaterEqual(len(configs), 2)
                self.assertTrue(all(isinstance(config, dict) for config in configs))
                self.assertEqual({call["method"] for call in calls},
                                 {"initialize", "notifications/initialized", "tools/list", "tools/call"})
                for call in calls:
                    self.assertEqual(call["jsonrpc"], "2.0")
                    if call["method"] == "tools/call":
                        self.assertIn(call["params"]["name"], READS)
                form = [call["params"]["arguments"] for call in calls
                        if call["method"] == "tools/call" and call["params"]["name"] == "prepare_inquiry_form"]
                self.assertEqual(len(form), 1)
                self.assertEqual(form[0]["language"], language)
                self.assertEqual(set(form[0]), {"service", "from", "to", "variant", "dogCount", "dogs", "language"})
                self.assertTrue(all(set(dog) <= {"name", "breed", "size", "sex", "heat", "bite", "biteDog"}
                                    for dog in form[0]["dogs"]))

    def test_tool_permissions(self):
        for file, yes, no in zip((*READMES, FRONT_PAGE), ("Yes", "Ano", "Áno", "Tak", "Ja", "Так", "Yes"), ("No", "Ne", "Nie", "Nie", "Nein", "Ні", "No")):
            with self.subTest(file=file):
                rows = re.findall(r"^\| `(\w+)` \| [^|\n]+ \| (\w+) \|", (ROOT / file).read_text(encoding="utf-8"), re.M)
                self.assertCountEqual(rows, [(tool, yes) for tool in READS] + [("send_inquiry", no)])

    def test_no_live_inquiry_examples(self):
        for file in CONNECTIONS:
            text = (ROOT / file).read_text(encoding="utf-8")
            self.assertEqual(text.count("```"), 2 * len(blocks(text)))
            for lang, body in blocks(text):
                with self.subTest(file=file, language=lang):
                    self.assertNotIn("send_inquiry", body)
                    self.assertNotIn("/api/ai/inquiry", body)

    def test_monitoring_links(self):
        fixed = [
            (f"{OBS}/badge/{kind}-square.svg", f"{OBS}/security") for kind in ("risk", "vulns")
        ] + [
            ("https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg",
             "https://incidents.betterstack.com/?utm_source=status_badge"),
            ("https://img.shields.io/coderabbit/prs/github/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP",
             "https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/pulls"),
            ("https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/security.yml/badge.svg?branch=main",
             "https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/security.yml"),
            ("https://api.scorecard.dev/projects/github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge",
             "https://scorecard.dev/viewer/?uri=github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP"),
            ("https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg",
             "https://toolpulse.avanciq.com/s/cz-psihotelchyne-dog-hotel-7b9efa/"),
        ]
        for file in (*READMES, FRONT_PAGE):
            with self.subTest(file=file):
                links = re.findall(r"\[!\[[^\]]*\]\(([^)]+)\)\]\(([^)]+)\)", (ROOT / file).read_text(encoding="utf-8"))
                for pair in fixed:
                    self.assertIn(pair, links)
                images = [image for image, href in links if href == REGISTRY]
                self.assertEqual(len(images), 1)
                url = urlsplit(images[0])
                self.assertEqual((url.scheme, url.netloc, url.path), ("https", "img.shields.io", "/badge/dynamic/json"))
                query = parse_qs(url.query)
                self.assertEqual(query["url"], [REGISTRY])
                self.assertEqual(query["query"], ["$.server.version"])

    def test_translated_references(self):
        def signature(path):
            text = (ROOT / path).read_text(encoding="utf-8")
            # Schema fields, machine-readable values and release identifiers
            # must remain the same in every translated reference.
            identifiers = [Counter(re.findall(r"`([^`\n]+)`", section)) for section in re.split(r"(?m)^## ", text)]
            flag = dict(zip(("Yes", "No", "Ano", "Ne", "Áno", "Nie", "Tak", "Ja", "Nein", "Так", "Ні"),
                            (True, False, True, False, True, False, True, True, False, True, False)))
            rows = []
            for line in text.splitlines():
                if not line.startswith("| `"):
                    continue
                cells = [part.strip() for part in line.split("|")[1:-1]]
                required = flag[cells[2]] if len(cells) == 5 else None
                rows.append((len(cells), cells[0], cells[1], required, Counter(re.findall(r"\d+", line))))

            return identifiers, rows

        def versions(path):
            text = (ROOT / path).read_text(encoding="utf-8")
            sections = re.split(r"(?m)^## (\d+\.\d+\.\d+[^ \n]*) (\(\d{4}-\d{2}-\d{2}\))\s*$", text)
            return [(version, date, sum(line.startswith("- ") for line in body.splitlines()),
                     Counter(re.findall(r"`([^`\n]+)`", body)))
                    for version, date, body in zip(sections[1::3], sections[2::3], sections[3::3])]

        for language in ("cs", "sk", "pl", "de", "uk"):
            with self.subTest(language=language):
                self.assertEqual(signature(f"docs/{language}/tools.md"), signature("docs/en/tools.md"))
                self.assertEqual(versions(f"docs/{language}/server-changelog.md"), versions("docs/en/server-changelog.md"))
                self.assertEqual(versions(f"docs/{language}/release-changelog.md"), versions("docs/en/release-changelog.md"))

    def test_community_documentation_layout(self):
        for name in ("ACCESSIBILITY.md", "CODE_OF_CONDUCT.md", "CONTRIBUTING.md",
                     "NOTICE.md", "SECURITY.md"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / "docs" / name).is_file())
                self.assertFalse((ROOT / name).exists())

        retired = {"CHANGELOG.md"}
        for language in LANGUAGES:
            if language != "en":
                retired.update((f"README.{language}.md", f"CHANGELOG.{language}.md"))
        self.assertFalse(retired.intersection(path.name for path in ROOT.iterdir()))

    def test_language_navigation_and_scope(self):
        for path in ("README.md", ".github/README.md"):
            self.assertFalse((ROOT / path).exists(), f"{path} takes precedence over {FRONT_PAGE}")
        names = ("English", "Česky", "Slovenčina", "Polski", "Deutsch", "Українська")
        files = ("README.md", "connection.md", "agent-guide.md", "tools.md",
                 "server-changelog.md", "release-changelog.md", "security.md")
        config = json.loads((ROOT / "context7.json").read_text(encoding="utf-8"))
        self.assertEqual(config["folders"], ["docs/en"])
        self.assertEqual(set(config["excludeFolders"]), {f"docs/{lang}" for lang in LANGUAGES if lang != "en"})
        for language in LANGUAGES:
            directory = ROOT / "docs" / language
            self.assertEqual({p.name for p in directory.glob("*.md")}, set(files))
            for name in files:
                with self.subTest(language=language, file=name):
                    text = (directory / name).read_text(encoding="utf-8")
                    self.assertTrue(all(label in text for label in names))
                    for other in LANGUAGES:
                        if other != language:
                            self.assertIn(f"](../{other}/{name})", text)
                    for other in files:
                        if other != name:
                            self.assertIn(f"]({other})", text)
                    self.assertNotIn("rooms.en.webp", text)
                    self.assertNotIn("rooms.webp", text)
            for name in ("README.md", "agent-guide.md", "tools.md"):
                text = (directory / name).read_text(encoding="utf-8")
                self.assertTrue(all(tool in text for tool in
                                    ("prepare_inquiry_form", "send_inquiry", "confirmedByUser")))


if __name__ == "__main__":
    unittest.main()
