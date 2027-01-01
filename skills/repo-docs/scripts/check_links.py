#!/usr/bin/env python3
"""List broken relative links in a git repo's Markdown files.

Usage: check_links.py [repo]

Prints `file:line: target (reason)` for each broken link, and exits 1 if there
are any. Web links are not checked. Needs only the standard library and git.
"""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

FENCE = re.compile(r"^\s*(?:>\s*)*(`{3,}|~{3,})")
# A code span may wrap onto the next line, but not across a blank one.
CODE_SPAN = re.compile(r"(?<![`\\])(`+)(?!`)(?:(?!\n\s*\n).)+?(?<!`)\1(?!`)", re.DOTALL)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
# Inline links, allowing <angle brackets>, one level of (parentheses) and a title.
INLINE_LINK = re.compile(
    r"\]\(\s*(?:<([^>\n]*)>|((?:[^\s()]|\([^\s()]*\))+))(?:\s+[\"'(][^)]*)?\s*\)"
)
REFERENCE = re.compile(r"^ {0,3}\[(?!\^)[^\]\n]+\]:\s*(?:<([^>\n]*)>|(\S+))", re.MULTILINE)
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.*?)[ \t]*#*[ \t]*$", re.MULTILINE)
UNDERLINED_HEADING = re.compile(r"^ {0,3}(\S.*?)[ \t]*\n {0,3}(?:=+|-+)[ \t]*$", re.MULTILINE)
HTML_ANCHOR = re.compile(r"<[^>]+\b(?:id|name)=[\"']([^\"']+)[\"']")
SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")


def blank(match):
    """Replace matched text with its line breaks, so line numbers stay right."""
    return "\n" * match[0].count("\n")


def without_fences(text):
    """Empty every line that is inside a fenced code block."""
    fence, lines = None, []
    for line in text.splitlines():
        match = FENCE.match(line)
        rest = line[match.end():] if match else ""
        if fence:
            # Only a bare fence of the same kind, at least as long, closes a block.
            if match and match[1].startswith(fence) and not rest.strip():
                fence = None
            line = ""
        elif match and not (match[1][0] == "`" and "`" in rest):
            fence, line = match[1], ""
        lines.append(line)
    return "\n".join(lines)


def heading_slug(heading):
    """Turn a heading into its GitHub anchor."""
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"<[^>]+>", "", heading).lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(path, cache):
    if path not in cache:
        text = without_fences(path.read_text(encoding="utf-8", errors="replace"))
        found, seen = set(HTML_ANCHOR.findall(text)), {}
        headings = [*HEADING.finditer(text), *UNDERLINED_HEADING.finditer(text)]
        for match in sorted(headings, key=lambda match: match.start()):
            slug = heading_slug(match[1])
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            found.add(f"{slug}-{count}" if count else slug)
        cache[path] = found
    return cache[path]


def problem(source, target, root, cache):
    """Return why a link is broken, or None if it is fine."""
    if target.lower().startswith("file:"):
        return "only works on one machine"
    if not target or SCHEME.match(target):
        return None
    name, _, anchor = target.partition("#")
    name = unquote(name.partition("?")[0])
    if name.startswith("/"):
        path = root / name.lstrip("/")
    else:
        path = source.parent / name if name else source
    if not path.exists():
        return "missing file"
    if anchor and path.suffix.lower() in (".md", ".mdx") and path.is_file():
        # GitHub line links such as #L10 point at source lines, not headings.
        if not re.fullmatch(r"L\d+(-L\d+)?", anchor):
            if unquote(anchor).lower() not in {a.lower() for a in anchors(path, cache)}:
                return "missing heading"
    return None


def main():
    start = sys.argv[1] if len(sys.argv) > 1 else "."
    git = ["git", "-C", start]
    root = Path(
        subprocess.check_output([*git, "rev-parse", "--show-toplevel"], text=True).strip()
    )
    listed = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-coz", "--exclude-standard", "--", "*.md", "*.mdx"],
        text=True,
    )
    cache, broken = {}, 0
    for name in sorted(set(filter(None, listed.split("\0")))):
        source = root / name
        if not source.is_file():  # deleted in the working tree, still in the index
            continue
        text = without_fences(source.read_text(encoding="utf-8", errors="replace"))
        text = COMMENT.sub(blank, CODE_SPAN.sub(blank, text))
        matches = [*INLINE_LINK.finditer(text), *REFERENCE.finditer(text)]
        for match in sorted(matches, key=lambda match: match.start()):
            group = 1 if match[1] is not None else 2
            if reason := problem(source, match[group], root, cache):
                number = text.count("\n", 0, match.start(group)) + 1
                print(f"{name}:{number}: {match[group]} ({reason})")
                broken += 1
    print(f"{broken} broken link(s)", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
