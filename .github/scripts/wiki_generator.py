"""Build the GitHub wiki pages from the public MCP Markdown documentation.

The repository files are the only place where texts are edited.  The wiki is a
derived copy: build() turns the sources into page texts and main() writes them.
"""

from __future__ import annotations

import re
import sys
import urllib.parse
from dataclasses import dataclass
from pathlib import Path


REPO = "Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP"
BLOB = f"https://github.com/{REPO}/blob/main/"
TREE = f"https://github.com/{REPO}/tree/main/"

FOOTER = (
    "These pages are generated from the [repository](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP). "
    "Report a mistake through [issues](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues)."
)


class WikiError(ValueError):
    """A source file cannot be turned into a wiki page."""


@dataclass(frozen=True)
class Page:
    name: str
    source: str
    label: str
    language: str
    role: str


LANGUAGES = {'en': 'English', 'cs': 'Česky', 'sk': 'Slovenčina', 'pl': 'Polski', 'de': 'Deutsch', 'uk': 'Українська'}
PAGES: tuple[Page, ...] = (
    Page('Home.md', 'docs/en/README.md', 'Home', 'en', 'home'),
    Page('Connection-and-examples.md', 'docs/en/connection.md', 'Connection and examples', 'en', 'conn'),
    Page('Guide-for-AI-agents.md', 'docs/en/agent-guide.md', 'Guide for AI agents', 'en', 'guide'),
    Page('Tools.md', 'docs/en/tools.md', 'Tools', 'en', 'tools'),
    Page('Live-server-changelog.md', 'docs/en/server-changelog.md', 'Live server changelog', 'en', 'live'),
    Page('Release-changelog.md', 'docs/en/release-changelog.md', 'Release changelog', 'en', 'changes'),
    Page('Security.md', 'docs/en/security.md', 'Security', 'en', 'sec'),
    Page('Úvod.md', 'docs/cs/README.md', 'Úvod', 'cs', 'home'),
    Page('Připojení-a-příklady.md', 'docs/cs/connection.md', 'Připojení a příklady', 'cs', 'conn'),
    Page('Průvodce-pro-agenty-AI.md', 'docs/cs/agent-guide.md', 'Průvodce pro agenty AI', 'cs', 'guide'),
    Page('Nástroje.md', 'docs/cs/tools.md', 'Nástroje', 'cs', 'tools'),
    Page('Změny-živého-serveru.md', 'docs/cs/server-changelog.md', 'Změny živého serveru', 'cs', 'live'),
    Page('Historie-vydání.md', 'docs/cs/release-changelog.md', 'Historie vydání', 'cs', 'changes'),
    Page('Bezpečnost.md', 'docs/cs/security.md', 'Bezpečnost', 'cs', 'sec'),
    Page('SK-Úvod.md', 'docs/sk/README.md', 'Úvod', 'sk', 'home'),
    Page('SK-Pripojenie-a-príklady.md', 'docs/sk/connection.md', 'Pripojenie a príklady', 'sk', 'conn'),
    Page('SK-Príručka-pre-agentov-AI.md', 'docs/sk/agent-guide.md', 'Príručka pre agentov AI', 'sk', 'guide'),
    Page('SK-Nástroje.md', 'docs/sk/tools.md', 'Nástroje', 'sk', 'tools'),
    Page('SK-Zmeny-servera.md', 'docs/sk/server-changelog.md', 'Zmeny živého servera', 'sk', 'live'),
    Page('SK-História-vydaní.md', 'docs/sk/release-changelog.md', 'História vydaní', 'sk', 'changes'),
    Page('SK-Bezpečnosť.md', 'docs/sk/security.md', 'Bezpečnosť', 'sk', 'sec'),
    Page('PL-Strona-główna.md', 'docs/pl/README.md', 'Strona główna', 'pl', 'home'),
    Page('PL-Połączenie-i-przykłady.md', 'docs/pl/connection.md', 'Połączenie i przykłady', 'pl', 'conn'),
    Page('PL-Poradnik-dla-agentów-AI.md', 'docs/pl/agent-guide.md', 'Poradnik dla agentów AI', 'pl', 'guide'),
    Page('PL-Narzędzia.md', 'docs/pl/tools.md', 'Narzędzia', 'pl', 'tools'),
    Page('PL-Zmiany-serwera.md', 'docs/pl/server-changelog.md', 'Zmiany serwera produkcyjnego', 'pl', 'live'),
    Page('PL-Historia-wydań.md', 'docs/pl/release-changelog.md', 'Historia wydań', 'pl', 'changes'),
    Page('PL-Bezpieczeństwo.md', 'docs/pl/security.md', 'Bezpieczeństwo', 'pl', 'sec'),
    Page('DE-Startseite.md', 'docs/de/README.md', 'Startseite', 'de', 'home'),
    Page('DE-Verbindung-und-Beispiele.md', 'docs/de/connection.md', 'Verbindung und Beispiele', 'de', 'conn'),
    Page('DE-Leitfaden-für-KI-Agenten.md', 'docs/de/agent-guide.md', 'Leitfaden für KI-Agenten', 'de', 'guide'),
    Page('DE-Werkzeuge.md', 'docs/de/tools.md', 'Werkzeuge', 'de', 'tools'),
    Page('DE-Serveränderungen.md', 'docs/de/server-changelog.md', 'Änderungen am Live-Server', 'de', 'live'),
    Page('DE-Versionshistorie.md', 'docs/de/release-changelog.md', 'Versionshistorie', 'de', 'changes'),
    Page('DE-Sicherheit.md', 'docs/de/security.md', 'Sicherheit', 'de', 'sec'),
    Page('UK-Головна.md', 'docs/uk/README.md', 'Головна', 'uk', 'home'),
    Page('UK-Підключення-та-приклади.md', 'docs/uk/connection.md', 'Підключення та приклади', 'uk', 'conn'),
    Page('UK-Посібник-для-AI-агентів.md', 'docs/uk/agent-guide.md', 'Посібник для AI-агентів', 'uk', 'guide'),
    Page('UK-Інструменти.md', 'docs/uk/tools.md', 'Інструменти', 'uk', 'tools'),
    Page('UK-Зміни-сервера.md', 'docs/uk/server-changelog.md', 'Зміни робочого сервера', 'uk', 'live'),
    Page('UK-Історія-випусків.md', 'docs/uk/release-changelog.md', 'Історія випусків', 'uk', 'changes'),
    Page('UK-Безпека.md', 'docs/uk/security.md', 'Безпека', 'uk', 'sec'),
)

LINK_RE = re.compile(r"(`[^`\n]*`)|(!?\[([^\]\n]*)\]\(([^)\n]*)\))")


def _fence_mask(lines: list[str]) -> list[bool]:
    """Mark fence delimiter lines and lines inside fenced code blocks."""
    mask: list[bool] = []
    inside = False
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            mask.append(True)
            inside = not inside
        else:
            mask.append(inside)
    return mask


def _convert_target(
    target: str,
    source_path: Path,
    root: Path,
    page_by_source: dict[str, str],
    source: str,
) -> str:
    path_part, sep, anchor = target.partition("#")
    if path_part.startswith(("http://", "https://", "mailto:")) or (not path_part and anchor):
        return target

    decoded = urllib.parse.unquote(path_part)
    resolved = (source_path.parent / decoded).resolve()
    try:
        rel = resolved.relative_to(root).as_posix()
    except ValueError:
        raise WikiError(f"{source}: link target '{target}' leaves root") from None
    if not resolved.exists():
        raise WikiError(f"{source}: link target '{target}' does not exist")

    suffix = f"#{anchor}" if sep else ""
    if rel in page_by_source:
        page_name = page_by_source[rel][: -len(".md")]
        return urllib.parse.quote(page_name, safe="") + suffix

    # README files are only partly on the wiki, so their links must stay in
    # the repository, like links to licence files and example folders.
    kind = "tree" if resolved.is_dir() else "blob"
    return f"{TREE if kind == 'tree' else BLOB}{rel}{suffix}"


def _convert_links(
    lines: list[str],
    source_path: Path,
    root: Path,
    page_by_source: dict[str, str],
    source: str,
) -> str:
    mask = _fence_mask(lines)
    out: list[str] = []
    for line, inside in zip(lines, mask):
        if inside:
            out.append(line)
            continue

        def replace(match: re.Match[str]) -> str:
            if match.group(1) is not None:
                return match.group(1)
            whole, text, target = match.group(2), match.group(3), match.group(4)
            new_target = _convert_target(target, source_path, root, page_by_source, source)
            bang = "!" if whole.startswith("!") else ""
            return f"{bang}[{text}]({new_target})"

        out.append(LINK_RE.sub(replace, line))
    return "".join(out)


def _sidebar() -> str:
    lines = ["**Documentation / Jazyky**", ""]
    for page in PAGES:
        if page.role == "home":
            lines.append(f"- [{LANGUAGES[page.language]}]({urllib.parse.quote(page.name[:-3], safe='')})")
    lines += ["", "**Project / Projekt**", "",
              f"- [Repository](https://github.com/{REPO})",
              f"- [Releases](https://github.com/{REPO}/releases/latest)",
              f"- [Private vulnerability reporting](https://github.com/{REPO}/security/advisories/new)", ""]
    return "\n".join(lines)


def build(root: Path) -> dict[str, str]:
    """Generate the Wiki from the 42 canonical documents."""
    root = Path(root).resolve()
    page_by_source = {page.source: page.name for page in PAGES}
    pages: dict[str, str] = {}
    for page in PAGES:
        source_path = root / page.source
        try:
            body = source_path.read_text(encoding="utf-8").splitlines(keepends=True)
        except OSError as exc:
            raise WikiError(f"{page.source}: cannot read file ({exc})") from None
        pages[page.name] = _convert_links(body, source_path, root, page_by_source, page.source).strip() + "\n"
    pages["_Sidebar.md"] = _sidebar()
    pages["_Footer.md"] = FOOTER + "\n"
    return pages


def main(argv: list[str]) -> int:
    """Build all pages first, then write them to OUT_DIR."""
    if len(argv) != 2:
        print("usage: python .github/scripts/wiki_generator.py OUT_DIR", file=sys.stderr)
        return 1

    out_dir = Path(argv[1])
    root = Path(__file__).resolve().parents[2]
    try:
        pages = build(root)
    except WikiError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    for name, text in pages.items():
        with (out_dir / name).open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print(f"generated: {name}")
    for path in sorted(out_dir.glob("*.md")):
        if path.name not in pages:
            print(f"not generated: {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
