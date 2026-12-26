"""Share the canonical live-server changelog with GitHub Releases.

The same Markdown source generates the Wiki; never scrape the rendered Wiki.
Only a version-matched, marked block is managed. Other release text is kept.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SOURCE = Path("docs/en/server-changelog.md")
WIKI = "https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/Live-server-changelog"
START = "<!-- live-server-changelog:start -->"
END = "<!-- live-server-changelog:end -->"


def sections(text):
    """Index exact version headings, rejecting ambiguity or empty entries."""
    result = {}
    chunks = re.split(r"^##[ \t]+", text, flags=re.M)
    for chunk in chunks[1:]:
        heading, _, body = chunk.partition("\n")
        match = re.fullmatch(r"(\S+) \(\d{4}-\d{2}-\d{2}\)", heading.strip())
        if not match:
            continue
        version = match[1]
        body = body.strip()
        if version in result or not re.search(r"(?m)^- \S", body):
            raise ValueError(f"Invalid or duplicate live changelog section: {version}")
        if START in body or END in body:
            raise ValueError(f"Reserved marker in live changelog section: {version}")
        result[version] = body
    if not result:
        raise ValueError(f"No version sections in {SOURCE}")
    return result


def with_live_notes(body, tag, entries):
    """Return original notes plus the matching live changes, without duplicates."""
    if not tag.startswith("v") or tag[1:] not in entries:
        return body
    block = (f"{START}\n\n## Live server changes\n\n{entries[tag[1:]]}\n\n"
             f"[Live server changelog (Wiki)]({WIKI})\n\n{END}")
    starts, ends = body.count(START), body.count(END)
    if starts == ends == 0:
        return (body.rstrip() + "\n\n" if body.strip() else "") + block + "\n"
    if starts != 1 or ends != 1 or body.index(START) >= body.index(END):
        raise ValueError(f"Invalid managed release notes block: {tag}")
    before, _, tail = body.partition(START)
    _, _, after = tail.partition(END)
    return before + block + after


def gh_api(*args, payload=None):
    return subprocess.run(
        ["gh", "api", *args], input=payload, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True,
    ).stdout


def sync_existing(entries):
    """Edit notes only, never create releases or modify tags, assets or flags."""
    repo = os.environ["GITHUB_REPOSITORY"]
    endpoint = f"repos/{repo}/releases"
    pages = json.loads(gh_api(f"{endpoint}?per_page=100", "--paginate", "--slurp"))
    updates = []
    for page in pages:
        for release in page:
            if release["draft"]:
                continue
            body = release.get("body") or ""
            tag = release["tag_name"]
            updated = with_live_notes(body, tag, entries)
            if updated != body:
                updates.append((release["id"], tag, updated))
    for release_id, tag, updated in updates:
        gh_api(f"{endpoint}/{release_id}", "--method", "PATCH", "--input", "-",
               payload=json.dumps({"body": updated}))
        print(f"Updated {tag}")
    print(f"Updated {len(updates)} release(s)")


def main(argv):
    entries = sections(SOURCE.read_text(encoding="utf-8"))
    if argv == ["--sync"]:
        sync_existing(entries)
    elif len(argv) == 2:
        tag, filename = argv
        path = Path(filename)
        body = path.read_text(encoding="utf-8")
        path.write_text(with_live_notes(body, tag, entries), encoding="utf-8")
    else:
        raise SystemExit("usage: live_release_notes.py --sync | TAG NOTES_FILE")


if __name__ == "__main__":
    main(sys.argv[1:])
