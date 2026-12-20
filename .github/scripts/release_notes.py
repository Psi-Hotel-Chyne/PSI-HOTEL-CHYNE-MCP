"""Validate package metadata and print the matching changelog section."""
import json
import re
import sys
from pathlib import Path
from urllib.request import urlopen

package = Path("example-server")
version = json.loads((package / "package.json").read_text())["version"]
lock = json.loads((package / "package-lock.json").read_text())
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

sections = re.split(r"^##[ \t]+", Path("CHANGELOG.md").read_text(), flags=re.M)
matches = [s.partition("\n")[2].strip() for s in sections[1:]
           if s.split(maxsplit=1)[:1] == [version]]
if len(matches) != 1 or not matches[0]:
    sys.exit(f"Expected one non-empty CHANGELOG.md section for {version}")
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
print(matches[0])
