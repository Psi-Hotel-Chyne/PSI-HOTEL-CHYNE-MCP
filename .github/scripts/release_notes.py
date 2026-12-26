"""Validate package metadata and print the matching changelog section."""
import json
import re
import sys
from pathlib import Path
from urllib.request import urlopen

from live_release_notes import SOURCE, sections, with_live_notes

package = Path("example-server")
version = json.loads((package / "package.json").read_text(encoding="utf-8"))["version"]
lock = json.loads((package / "package-lock.json").read_text(encoding="utf-8"))
if version != lock["version"] or version != lock["packages"][""]["version"]:
    sys.exit("Version mismatch between package.json and package-lock.json")

number = r"(?:0|[1-9][0-9]*)"
identifier = rf"(?:{number}|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
semver = (rf"{number}\.{number}\.{number}"
          rf"(?:-{identifier}(?:\.{identifier})*)?"
          r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?")
if not re.fullmatch(semver, version):
    sys.exit(f"Invalid semantic version: {version}")
if len(sys.argv) > 1 and sys.argv[1] != f"v{version}":
    sys.exit(f"Expected tag v{version}, got {sys.argv[1]}")

live_entries = sections(SOURCE.read_text(encoding="utf-8"))
if version in live_entries:
    notes = with_live_notes("", f"v{version}", live_entries).rstrip()
else:
    release_sections = re.split(r"^##[ \t]+", Path("docs/en/release-changelog.md").read_text(encoding="utf-8"), flags=re.M)
    matches = [s.partition("\n")[2].strip() for s in release_sections[1:]
               if s.split(maxsplit=1)[:1] == [version]]
    if len(matches) != 1 or not re.search(r'(?m)^- \S', matches[0]):
        sys.exit(f"Expected one docs/en/release-changelog.md section with release notes for {version}")
    notes = matches[0]
# Only a tagged release needs a live registry check. Ordinary CI stays offline.
if len(sys.argv) > 1:
    registry = ("https://registry.modelcontextprotocol.io/v0.1/servers/"
                "cz.psihotelchyne%2Fdog-hotel/versions/latest")
    try:
        with urlopen(registry, timeout=15) as response:
            server = json.loads(response.read(1_000_000))["server"]
        if server["name"] != "cz.psihotelchyne/dog-hotel" or server["version"] != version:
            sys.exit(f"MCP Registry entry does not match cz.psihotelchyne/dog-hotel {version}")
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Cannot verify MCP Registry entry: {error}")
print(notes)
