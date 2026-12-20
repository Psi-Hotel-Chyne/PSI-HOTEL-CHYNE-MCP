"""Offline checks for the two public entry points. Never execute README commands."""
import json
import re
import shlex
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

READMES = ("README.md", "README.cs.md")
READS = {"get_hotel_info", "check_availability", "get_price_quote", "prepare_inquiry_form"}
SERVER = "cz-psihotelchyne-dog-hotel-7b9efa"
REGISTRY = "https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest"
OBS = "https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP"
PULSE = "https://toolpulse.avanciq.com"


def blocks(text):
    return re.findall(r"^```([^\n]*)\n(.*?)^```[ \t]*$", text, re.M | re.S)


class PublicDocs(unittest.TestCase):
    def test_examples_are_json(self):
        for file in READMES:
            with self.subTest(file=file):
                configs, calls = [], []
                for lang, body in blocks(Path(file).read_text(encoding="utf-8")):
                    if lang == "json":
                        configs.append(json.loads(body))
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

    def test_tool_permissions(self):
        for file, yes, no in zip(READMES, ("Yes", "Ano"), ("No", "Ne")):
            with self.subTest(file=file):
                rows = re.findall(r"^\| `(\w+)` \| [^|\n]+ \| (\w+) \|", Path(file).read_text(encoding="utf-8"), re.M)
                self.assertCountEqual(rows, [(tool, yes) for tool in READS] + [("send_inquiry", no)])

    def test_no_live_inquiry_examples(self):
        for file in READMES:
            text = Path(file).read_text(encoding="utf-8")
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
                links = re.findall(r"\[!\[[^\]]*\]\(([^)]+)\)\]\(([^)]+)\)", Path(file).read_text(encoding="utf-8"))
                for pair in fixed:
                    self.assertIn(pair, links)
                images = [image for image, href in links if href == REGISTRY]
                self.assertEqual(len(images), 1)
                url = urlsplit(images[0])
                self.assertEqual((url.scheme, url.netloc, url.path), ("https", "img.shields.io", "/badge/dynamic/json"))
                query = parse_qs(url.query)
                self.assertEqual(query["url"], [REGISTRY])
                self.assertEqual(query["query"], ["$.server.version"])


if __name__ == "__main__":
    unittest.main()
