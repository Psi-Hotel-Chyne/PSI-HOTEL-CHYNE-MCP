"""Check repository Markdown links and issue metadata without network requests."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from wiki_generator import _fence_mask

LINK = re.compile(r"`[^`\n]*`|\[[^\]\n]*\]\(((?:[^()\n]|\([^()\n]*\))*)\)")
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)\s*$")


def prose(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line for line, fenced in zip(lines, _fence_mask(lines)) if not fenced]


def anchors(path):
    result = set()
    for line in prose(path):
        match = HEADING.match(line)
        if not match:
            continue
        slug = re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-")
        unique = slug
        used = 1
        while unique in result:
            unique = f"{slug}-{used}"
            used += 1
        result.add(unique)
    return result


def check_links(root, path):
    label = path.relative_to(root).as_posix()
    errors = []
    for line in prose(path):
        for match in LINK.finditer(line):
            href = match[1]
            if href is None:
                continue
            if not href or any(c.isspace() for c in href):
                errors.append(f"{label}: invalid link {href!r}")
                continue
            link = urlsplit(href)
            if link.scheme or link.netloc:
                continue
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{label}: missing {href}")
            elif link.fragment and target.suffix == ".md" and unquote(link.fragment) not in anchors(target):
                errors.append(f"{label}: missing heading {href}")
    return errors


def main():
    root = Path.cwd()
    errors = []
    for path in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob(".github/**/*.md")]:
        errors.extend(check_links(root, path))

    templates = root / ".github/ISSUE_TEMPLATE"
    if not (root / ".github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8").strip():
        errors.append("Empty pull request template")
    for path in templates.glob("*.md"):
        parts = path.read_text(encoding="utf-8").split("---\n", 2)
        if len(parts) != 3 or parts[0] or not parts[2].strip():
            errors.append(f"{path}: missing front matter or body")
            continue
        for key in ("name", "about"):
            if not re.search(rf"^{key}:[ \t]+\S", parts[1], re.M):
                errors.append(f"{path}: missing {key}")
    if errors:
        sys.exit("\n".join(errors))


if __name__ == "__main__":
    main()
