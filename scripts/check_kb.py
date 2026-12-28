#!/usr/bin/env python3
"""Check that the knowledge base is still navigable. Run from anywhere:

    python3 scripts/check_kb.py [root]

Reports broken relative links and anchors, topic pages missing from the lookup
skill, paths in the skill that don't exist, topic pages without "Key takeaways",
unverified claims (marked with a dagger or "search snippet only") that have no
row in the claim audit, uneven CSV rows, instruction files that have grown too
long, and skill descriptions over the length limit. It doesn't open web links or
judge content. Exit code 0 means clean, 1 means problems were printed.
Python 3.9+, no packages.
"""
import csv
import pathlib
import re
import sys

SKILL = ".claude/skills/roblox-kb/SKILL.md"
SKILLS_FOLDER = ".claude/skills/"
SKIP_FOLDERS = {".git", "node_modules", "__pycache__", "_cache", "master-plans"}
GENERATED_SOURCES = "scripts/templates/"  # links there only work after rendering
NOT_ROUTED = ("README.md", "CLAUDE.md", "CONTRIBUTING.md")
NOT_ROUTED_FOLDERS = ("07-agent-workflows/templates/", "09-reference-library/", ".claude/", "starter/")
NO_TAKEAWAYS_NEEDED = ("README.md", "CLAUDE.md", "CONTRIBUTING.md", "BUILD-A-GAME.md")
NO_TAKEAWAYS_FOLDERS = ("07-agent-workflows/templates/", ".claude/", "starter/")
MAX_LINES = {  # limits from the Claude Code docs, and this KB's own for the runbook skill
    "CLAUDE.md": 200,
    SKILL: 500,
    ".claude/skills/make-roblox-game/SKILL.md": 150,
}
MAX_DESCRIPTION = 1024  # Agent Skills limit on a skill's description
AUDIT = "scripts/claim-audit-2026-12.csv"
UNVERIFIED_MARK = re.compile(r"†|search snippet only", re.I)
# Pages that explain the marks rather than use them.
AUDIT_EXEMPT_NAMES = ("README.md", "CLAUDE.md", "CONTRIBUTING.md", "BUILD-A-GAME.md")
AUDIT_EXEMPT_PATHS = ("11-testing-and-polish/testing-and-qa.md",)
AUDIT_EXEMPT_FOLDERS = ("starter/", ".claude/")


def without_code(text):
    """Blank out code so examples aren't read as links, keeping line numbers."""
    def blank(match):
        return re.sub(r"[^\n]", " ", match.group())
    text = re.sub(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1", blank, text, flags=re.M | re.S)
    return re.sub(r"`[^`\n]+`", blank, text)


def anchors(text):
    found, seen = set(), {}
    fenced = re.sub(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1", "", text, flags=re.M | re.S)
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", fenced, re.M):
        heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        found.add(f"{slug}-{count}" if count else slug)
    return found


def check(root):
    problems = []
    files = [
        p for p in sorted(root.rglob("*"))
        if p.is_file() and not SKIP_FOLDERS & set(p.relative_to(root).parts)
    ]
    name = {p: p.relative_to(root).as_posix() for p in files}
    pages = [p for p in files if p.suffix == ".md" and GENERATED_SOURCES not in name[p]]
    text = {p: p.read_text(encoding="utf-8") for p in pages}

    for page in pages:
        for number, line in enumerate(without_code(text[page]).split("\n"), 1):
            for link in re.findall(r"\]\(([^()\s]+(?:\([^()\s]*\)[^()\s]*)*)\)", line):
                if re.match(r"[a-z][a-z0-9+.-]*:", link, re.I):
                    continue
                path, _, anchor = link.partition("#")
                target = (page.parent / path).resolve() if path else page.resolve()
                if not target.exists():
                    problems.append(f"{name[page]}:{number}: broken link {link}")
                elif anchor and target.suffix == ".md":
                    if anchor not in anchors(target.read_text(encoding="utf-8")):
                        problems.append(f"{name[page]}:{number}: no such heading {link}")

    skill = root / SKILL
    if skill.exists():
        body = skill.read_text(encoding="utf-8")
        listed = set(re.findall(r"`([\w./-]+\.(?:md|py|csv))`", body))
        for path in sorted(listed - {"index.csv"}):
            if not (root / path).exists():
                problems.append(f"{SKILL}: lists {path}, which doesn't exist")
        for page in pages:
            if page.name in NOT_ROUTED or name[page].startswith(NOT_ROUTED_FOLDERS):
                continue
            if name[page] not in listed:
                problems.append(f"{SKILL}: {name[page]} is not listed, so Claude may never find it")
    else:
        problems.append(f"{SKILL}: missing")

    for page in pages:
        if page.name in NO_TAKEAWAYS_NEEDED or name[page].startswith(NO_TAKEAWAYS_FOLDERS):
            continue
        head = "\n".join(text[page].splitlines()[:12]).lower()
        if "key takeaways" not in head:
            problems.append(f"{name[page]}: no \"Key takeaways\" in the first 12 lines")

    audit = root / AUDIT
    if audit.exists():
        kept = {}
        with audit.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                if (row.get("outcome") or "").strip() == "kept":
                    kept.setdefault(row["file"].strip(), []).append(row)
        for page in pages:
            if (page.name in AUDIT_EXEMPT_NAMES or name[page] in AUDIT_EXEMPT_PATHS
                    or name[page].startswith(AUDIT_EXEMPT_FOLDERS)):
                continue
            for number, line in enumerate(text[page].split("\n"), 1):
                if not UNVERIFIED_MARK.search(line):
                    continue
                rows = kept.get(name[page], [])
                covered = any(
                    (row["url"].strip() and row["url"].strip() in line)
                    or (not row["url"].strip() and row["excerpt"].strip() and row["excerpt"].strip() in line)
                    for row in rows
                )
                if not covered:
                    problems.append(f"{name[page]}:{number}: unverified claim with no 'kept' row in {AUDIT}")

    for skill_file in sorted((root / SKILLS_FOLDER).glob("*/SKILL.md")):
        match = re.match(r"---\n(.*?)\n---", skill_file.read_text(encoding="utf-8").replace("\r\n", "\n"), re.S)
        description = ""
        if match:
            found = re.search(r"^description:\s*(.+)$", match.group(1), re.M)
            description = found.group(1).strip() if found else ""
        if not description:
            problems.append(f"{skill_file.relative_to(root).as_posix()}: no description in front matter")
        elif len(description) > MAX_DESCRIPTION:
            problems.append(f"{skill_file.relative_to(root).as_posix()}: description is {len(description)} characters, over {MAX_DESCRIPTION}")

    for path, limit in MAX_LINES.items():
        if (root / path).exists():
            lines = len((root / path).read_text(encoding="utf-8").splitlines())
            if lines > limit:
                problems.append(f"{path}: {lines} lines, over the {limit} advised")

    for table in (p for p in files if p.suffix == ".csv"):
        try:
            with table.open(encoding="utf-8-sig", newline="") as fh:
                reader = csv.reader(fh, strict=True)
                width = len(next(reader, []))
                for row in reader:
                    if row and len(row) != width:
                        problems.append(f"{name[table]}:{reader.line_num}: {len(row)} fields, header has {width}")
        except (csv.Error, UnicodeDecodeError) as err:
            problems.append(f"{name[table]}: can't be read as CSV: {err}")
    return problems, len(pages)


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent).resolve()
    if not root.is_dir():
        print(f"Not a folder: {root}", file=sys.stderr)
        return 2
    problems, count = check(root)
    for line in problems:
        print(line)
    print(f"{count} pages checked, {len(problems)} problem{'' if len(problems) == 1 else 's'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
