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
READMES = ('README.md', 'README.cs.md', 'README.sk.md', 'README.pl.md', 'README.de.md', 'README.uk.md')
READS = {"get_hotel_info", "check_availability", "get_price_quote", "prepare_inquiry_form"}
SERVER = "cz-psihotelchyne-dog-hotel-7b9efa"
REGISTRY = "https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest"
OBS = "https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP"
PULSE = "https://toolpulse.avanciq.com"


def blocks(text):
    return re.findall(r"^```([^\n]*)\n(.*?)^```[ \t]*$", text, re.M | re.S)


class PublicDocs(unittest.TestCase):
    def test_examples_are_json(self):
        for file, language in zip(READMES, LANGUAGES):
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
        for file, language, yes, no in zip(READMES, LANGUAGES, ("Yes", "Ano", "Áno", "Tak", "Ja", "Так"), ("No", "Ne", "Nie", "Nie", "Nein", "Ні")):
            suffix = "" if language == "en" else "." + language
            index = "docs/cs.md" if language == "cs" else "docs/index" + suffix + ".md"
            for rel in (file, index):
                with self.subTest(file=rel):
                    rows = re.findall(r"^\| `(\w+)` \| [^|\n]+ \| (\w+) \|", (ROOT / rel).read_text(encoding="utf-8"), re.M)
                    self.assertCountEqual(rows, [(tool, yes) for tool in READS] + [("send_inquiry", no)])

    def test_no_live_inquiry_examples(self):
        for file in READMES:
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
            (f"{PULSE}/badge/{SERVER}.svg", f"{PULSE}/s/{SERVER}/"),
            (f"{PULSE}/seal/{SERVER}.svg", f"{PULSE}/api/seal/{SERVER}"),
        ]
        for file in READMES:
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
                self.assertEqual(signature(f"docs/tools.{language}.md"), signature("docs/tools.md"))
                self.assertEqual(versions(f"docs/server-changelog.{language}.md"), versions("docs/server-changelog.md"))
                self.assertEqual(versions(f"CHANGELOG.{language}.md"), versions("CHANGELOG.md"))

    def test_language_navigation_and_scope(self):
        names = ("English", "Česky", "Slovenčina", "Polski", "Deutsch", "Українська")
        excluded = set(json.loads((ROOT / "context7.json").read_text(encoding="utf-8"))["excludeFiles"])
        security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        for file, language, name in zip(READMES, LANGUAGES, names):
            suffix = "" if language == "en" else "." + language
            index = "cs.md" if language == "cs" else "index" + suffix + ".md"
            guide = "agent-guide" + suffix + ".md"
            for rel in (file, "docs/" + index, "docs/" + guide):
                text = (ROOT / rel).read_text(encoding="utf-8")
                self.assertTrue(all(label in text for label in names), rel)
                self.assertTrue(all(tool in text for tool in ("prepare_inquiry_form", "send_inquiry", "confirmedByUser")), rel)
            self.assertIn("## " + name + "\n", security)
            if language != "en":
                self.assertTrue({file, index, guide, "tools" + suffix + ".md",
                                 "server-changelog" + suffix + ".md", "CHANGELOG" + suffix + ".md"} <= excluded)


if __name__ == "__main__":
    unittest.main()
