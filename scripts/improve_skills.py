#!/usr/bin/env python3
"""Ask a (free) OpenRouter model to improve skills, keeping only edits that pass the validator.

Usage: OPENROUTER_API_KEY=... python3 scripts/improve_skills.py --skills api-testing,bug-reporting
Writes improve-summary.md in the repo root. The model gets no tools: it only returns text,
and only .md files inside each picked skill folder are ever written.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skills import validate_skill  # noqa: E402

DEFAULT_MODELS = "nvidia/nemotron-3-ultra-550b-a55b:free,z-ai/glm-5.3:free,openrouter/free"
API_URL = "https://openrouter.ai/api/v1/chat/completions"
REF_RE = re.compile(r"^references/[a-z0-9][a-z0-9-]*\.md$")

SYSTEM = """You improve Agent Skills (SKILL.md folders) for a QA and test engineering toolkit.
Follow the style guide and the review procedure you are given. Rules:
- Change a file only for a clear improvement: wrong or outdated facts, vague steps, missing decision
  rules, broken examples, filler or bloat. If the skill is already good, return no files.
- Keep the frontmatter name and the folder name. English only. Never use em or en dashes.
- Write originally; do not copy text from elsewhere.
- Return ONLY a JSON object, no prose:
  {"files": [{"path": "SKILL.md or references/<name>.md", "content": "<full new file text>"}],
   "summary": ["one line per change and why"]}
  List only files you changed, each with its complete new content. Return {"files": [], "summary": ["No changes"]} if none."""


def parse_reply(text) -> dict:
    if not text:
        raise ValueError("empty reply")
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no JSON object in reply")
    data = json.loads(text[start:end + 1])
    if not isinstance(data.get("files", []), list):
        raise ValueError("'files' is not a list")
    return {"files": data.get("files", []), "summary": [str(s) for s in data.get("summary", [])]}


def normalize_path(name: str, rel):
    """Accept paths given from the repo root or with ./ by making them relative to the skill."""
    if not isinstance(rel, str):
        return rel
    rel = rel.strip()
    while rel.startswith("./"):
        rel = rel[2:]
    prefix = f"skills/{name}/"
    return rel[len(prefix):] if rel.startswith(prefix) else rel


def safe_path(skill_dir: Path, rel: str) -> bool:
    if not isinstance(rel, str) or not rel or rel.startswith("/") or ".." in PurePosixPath(rel).parts:
        return False
    return rel == "SKILL.md" or bool(REF_RE.match(rel))


def read_files(folder: Path) -> dict:
    return {str(p.relative_to(folder)): p.read_text(encoding="utf-8") for p in sorted(folder.rglob("*.md"))}


def build_messages(repo: Path, name: str) -> list:
    guide = (repo / "docs" / "skill-style-guide.md").read_text(encoding="utf-8")
    review = read_files(repo / "skills" / "skill-authoring-review")
    skill = read_files(repo / "skills" / name)
    parts = ["# Style guide\n\n" + guide, "# Review procedure (skill-authoring-review)"]
    parts += [f"## {p}\n\n{t}" for p, t in review.items()]
    parts.append(f"# Skill to improve: {name}")
    parts += [f"## File: {p}\n\n{t}" for p, t in skill.items()]
    parts.append("Review this skill now and return the JSON object.")
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": "\n\n".join(parts)}]


def apply_files(skill_dir: Path, files: list, notes: list) -> int:
    written = 0
    for f in files:
        rel, content = normalize_path(skill_dir.name, (f or {}).get("path")), (f or {}).get("content")
        if not safe_path(skill_dir, rel) or not isinstance(content, str) or not content.strip():
            notes.append(f"ignored unsafe or empty file entry: {rel!r}")
            continue
        target = skill_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content if content.endswith("\n") else content + "\n", encoding="utf-8")
        written += 1
    return written


def restore(skill_dir: Path, snapshot: dict) -> None:
    for p in skill_dir.rglob("*.md"):
        if str(p.relative_to(skill_dir)) not in snapshot:
            p.unlink()
    for rel, text in snapshot.items():
        (skill_dir / rel).write_text(text, encoding="utf-8")


def improve_skill(repo: Path, name: str, model) -> list:
    """Return summary lines for one skill. Leaves the skill unchanged unless the result validates."""
    skill_dir = repo / "skills" / name
    snapshot = read_files(skill_dir)
    messages = build_messages(repo, name)
    notes = []
    try:
        raw = model(messages)
        result = parse_reply(raw)
        if not apply_files(skill_dir, result["files"], notes):
            # Never repeat the model's claims when none of its edits were written.
            return notes + ["No changes applied"] if notes else ["No changes"]
        errors = validate_skill(skill_dir)
        if errors:
            messages += [
                {"role": "assistant", "content": raw},
                {"role": "user", "content": "The validator rejected your edit:\n" + "\n".join(errors)
                 + "\nReturn the full corrected JSON object."},
            ]
            raw = model(messages)
            result = parse_reply(raw)
            apply_files(skill_dir, result["files"], notes)
            errors = validate_skill(skill_dir)
        if errors:
            restore(skill_dir, snapshot)
            return notes + [f"reverted: edits still failed the validator ({len(errors)} problems)"]
        return notes + result["summary"]
    except Exception as exc:  # model or network failure: leave the skill as it was
        restore(skill_dir, snapshot)
        return notes + [f"skipped: {type(exc).__name__}: {exc}"[:300]]


def openrouter_model(api_key: str, models: list, sleep=time.sleep, attempts: int = 3,
                     request_timeout: int = 180, clock=time.monotonic, stop_at=None):
    def request(order, messages):
        body = json.dumps({
            "models": order,
            "messages": messages,
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
        }).encode()
        for attempt in range(attempts):
            if stop_at is not None and clock() >= stop_at:
                raise TimeoutError("hard time limit reached")
            req = urllib.request.Request(API_URL, data=body, headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "X-Title": "test-specialist-skills",
            })
            try:
                with urllib.request.urlopen(req, timeout=request_timeout) as resp:
                    data = json.load(resp)
                return data.get("model", "?"), data["choices"][0]["message"].get("content")
            except urllib.error.HTTPError as err:
                if err.code not in (429, 500, 502, 503, 504) or attempt == attempts - 1:
                    raise
                sleep(30 * (attempt + 1))

    def call(messages):
        # An empty or prose-only reply does not trigger OpenRouter's own fallback,
        # so rotate the list and ask again.
        for i in range(len(models)):
            used, content = request(models[i:] + models[:i], messages)
            if content and "{" in content and "}" in content:
                print(f"  model used: {used}", file=sys.stderr)
                return content
            print(f"  no JSON in reply from {used}, trying next model", file=sys.stderr)
        raise RuntimeError("no model returned a JSON reply")
    return call


def run_skills(repo: Path, names: list, model, deadline_s: float, clock=time.monotonic, improve=None) -> list:
    """Improve skills in order; start no new skill once deadline_s seconds have passed."""
    improve = improve or improve_skill
    start, out = clock(), []
    for name in names:
        out.append(f"**{name}**")
        if clock() - start >= deadline_s:
            out.append("- not started: time budget used up")
        else:
            out += [f"- {line}" for line in improve(repo, name, model)]
        out.append("")
    return out


def model_list(value) -> list:
    """Models from a comma-separated value; empty or unset means the free defaults."""
    return [m.strip() for m in (value or DEFAULT_MODELS).split(",") if m.strip()] or DEFAULT_MODELS.split(",")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills", required=True, help="comma-separated skill names")
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args()
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        print("OPENROUTER_API_KEY is not set", file=sys.stderr)
        return 2
    models = model_list(os.environ.get("OPENROUTER_MODELS"))
    budget_s = float(os.environ.get("IMPROVE_BUDGET_MIN") or 40) * 60
    # Hard stop 10 minutes after the budget so the workflow still has time to open the PR.
    repo = Path(args.repo)
    model = openrouter_model(key, models, stop_at=time.monotonic() + budget_s + 600)
    names = [s.strip() for s in args.skills.split(",") if s.strip()]
    out = [f"Models (first available wins): {', '.join(models)}", ""]
    out += run_skills(repo, names, model, budget_s)
    (repo / "improve-summary.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
