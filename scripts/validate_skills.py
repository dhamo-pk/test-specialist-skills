#!/usr/bin/env python3
"""Check every skill in skills/ against docs/skill-style-guide.md.

Usage: python3 scripts/validate_skills.py [skills_dir]
Exit code 0 when all skills pass, 1 otherwise.
"""
import hashlib
import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description"}
REQUIRED_SECTIONS = ["When to use", "Inputs to gather", "Workflow", "Output", "Quality checks"]
MAX_BODY_WORDS = 900
DESC_MIN, DESC_MAX = 80, 600

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CJK_RE = re.compile(r"[\u3000-\u303f\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uff00-\uffef]")
DASH_RE = re.compile(r"[\u2013\u2014]")
PLACEHOLDER_RE = re.compile(r"\bTODO\b|\bTBD\b|lorem ipsum|Need help with", re.IGNORECASE)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
TOKEN_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def _h(word: str) -> str:
    return hashlib.sha256(word.encode()).hexdigest()


# Hashes of words that must never appear (kept as hashes so the words are not in the repo).
BLOCKED_HASHES = {
    "2825edfa812adeeb13a1fb0050c7180578dc38a960634c0ee03c80734ed5024f",
    "bef92db7eb071224a866273642910e83f39765c04e30b30a16e833164618b78a",
    "06a36704444c35e73628bce495ab4696f285a22600438171db1c0b37ade6764a",
    "671a62b172d7ff5d37bfc80aea9c3c702c63f13c093a6207774cd5ce9de7cf6c",
}


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, val = line.partition(":")
            fm[key.strip()] = unquote(val.strip())
    return fm, text[end + 5:]


def unquote(val: str) -> str:
    if len(val) >= 2 and val[0] == val[-1] == '"':
        return val[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(val) >= 2 and val[0] == val[-1] == "'":
        return val[1:-1].replace("''", "'")
    return val


def yaml_problems(text: str) -> list:
    """Unquoted values that strict YAML parsers reject (": " or " #" inside a plain scalar)."""
    end = text.find("\n---\n", 4)
    bad = []
    for line in text[4:end].splitlines():
        key, _, val = line.partition(":")
        val = val.strip()
        if val and val[0] not in "\"'" and (": " in val or " #" in val):
            bad.append(key.strip())
    return bad


def check_text(label: str, text: str, base: Path) -> list:
    errs = []
    for n, line in enumerate(text.splitlines(), 1):
        if CJK_RE.search(line):
            errs.append(f"{label}:{n}: non-English characters")
        if DASH_RE.search(line):
            errs.append(f"{label}:{n}: em or en dash (use a hyphen)")
        if PLACEHOLDER_RE.search(line):
            errs.append(f"{label}:{n}: placeholder text")
        if any(_h(t) in BLOCKED_HASHES for t in TOKEN_RE.findall(line.lower())):
            errs.append(f"{label}:{n}: blocked term")
    lines = text.splitlines()
    for n, line in enumerate(lines):
        is_row = line.lstrip().startswith("|")
        starts_table = is_row and not (n > 0 and lines[n - 1].lstrip().startswith("|"))
        if starts_table and not (n + 1 < len(lines) and TABLE_SEP_RE.match(lines[n + 1])):
            errs.append(f"{label}:{n + 1}: table header without a |---| separator row")
    for target in LINK_RE.findall(text):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        if not (base / target.split("#")[0]).exists():
            errs.append(f"{label}: broken link {target}")
    return errs


def validate_skill(skill_dir: Path) -> list:
    skill_md = skill_dir / "SKILL.md"
    name = skill_dir.name
    if not skill_md.is_file():
        return [f"{name}: missing SKILL.md"]
    errs = []
    if not NAME_RE.match(name):
        errs.append(f"{name}: folder name is not kebab-case")

    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    if fm is None:
        return errs + [f"{name}: missing or malformed frontmatter"]
    for key in yaml_problems(text):
        errs.append(f"{name}: frontmatter '{key}' is not valid YAML: quote it (it contains ': ' or ' #')")
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        errs.append(f"{name}: unexpected frontmatter keys {sorted(extra)}")
    if fm.get("name") != name:
        errs.append(f"{name}: frontmatter name {fm.get('name')!r} does not match folder")
    desc = fm.get("description", "")
    if not DESC_MIN <= len(desc) <= DESC_MAX:
        errs.append(f"{name}: description length {len(desc)} not in {DESC_MIN}-{DESC_MAX}")
    if "Use when" not in desc:
        errs.append(f"{name}: description must contain 'Use when'")

    headings = set(re.findall(r"^## (.+?)\s*$", body, re.MULTILINE))
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            errs.append(f"{name}: missing section '## {section}'")
    words = len(body.split())
    if words > MAX_BODY_WORDS:
        errs.append(f"{name}: SKILL.md body has {words} words (max {MAX_BODY_WORDS})")

    errs += check_text(f"{name}/SKILL.md", text, skill_dir)
    for ref in sorted(skill_dir.rglob("*.md")):
        if ref != skill_md:
            errs += check_text(f"{name}/{ref.relative_to(skill_dir)}", ref.read_text(encoding="utf-8"), ref.parent)
    return errs


def main(argv) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent / "skills"
    skills = sorted(p for p in root.iterdir() if p.is_dir())
    all_errs = [e for s in skills for e in validate_skill(s)]
    for e in all_errs:
        print(e)
    print(f"{len(skills)} skills checked, {len(all_errs)} problems")
    return 1 if all_errs or not skills else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
