import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate_skills as v  # noqa: E402

GOOD_DESC = (
    "Prioritise testing by likelihood and impact of failure. "
    "Use when scope is larger than the time available or when planning a release."
)

GOOD_BODY = """# Risk-based testing

Rank what to test by risk.

## When to use

- Release planning.

## Inputs to gather

- Change list.

## Workflow

1. List areas.

## Output

A table.

## Quality checks

- Every row has a score.
"""


def make_skill(root: Path, name="risk-based-testing", desc=GOOD_DESC, body=GOOD_BODY, fm_name=None):
    d = root / name
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(
        f"---\nname: {fm_name or name}\ndescription: {desc}\n---\n\n{body}", encoding="utf-8"
    )
    return d


class ValidateSkillTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def errors(self, d):
        return v.validate_skill(d)

    def test_good_skill_passes(self):
        self.assertEqual(self.errors(make_skill(self.root)), [])

    def test_missing_skill_md(self):
        d = self.root / "empty-skill"
        d.mkdir()
        self.assertIn("missing SKILL.md", self.errors(d)[0])

    def test_name_must_match_folder(self):
        errs = self.errors(make_skill(self.root, fm_name="other-name"))
        self.assertTrue(any("does not match folder" in e for e in errs))

    def test_extra_frontmatter_keys_rejected(self):
        d = make_skill(self.root)
        p = d / "SKILL.md"
        p.write_text(p.read_text().replace("---\n\n", "version: 1\n---\n\n", 1))
        self.assertTrue(any("unexpected frontmatter" in e for e in self.errors(d)))

    def test_description_needs_use_when(self):
        errs = self.errors(make_skill(self.root, desc="x" * 120))
        self.assertTrue(any("Use when" in e for e in errs))

    def test_description_length(self):
        errs = self.errors(make_skill(self.root, desc="Use when short."))
        self.assertTrue(any("description length" in e for e in errs))

    def test_unquoted_colon_space_in_description_rejected(self):
        errs = self.errors(make_skill(self.root, desc="Test APIs: status codes. " + GOOD_DESC))
        self.assertTrue(any("not valid YAML" in e for e in errs))

    def test_double_quoted_description_with_colon_passes(self):
        desc = '"Test APIs: status codes. ' + GOOD_DESC + '"'
        self.assertEqual(self.errors(make_skill(self.root, desc=desc)), [])

    def test_quoted_description_is_unquoted_before_checks(self):
        fm, _ = v.parse_frontmatter('---\nname: a\ndescription: "say \\"hi\\": Use when x"\n---\n')
        self.assertEqual(fm["description"], 'say "hi": Use when x')

    def test_cjk_rejected(self):
        errs = self.errors(make_skill(self.root, body=GOOD_BODY + "\n\u6d4b\u8bd5\n"))
        self.assertTrue(any("non-English" in e for e in errs))

    def test_em_and_en_dash_rejected(self):
        for ch in ("\u2014", "\u2013"):
            d = self.root / f"case{ord(ch)}"
            errs = self.errors(make_skill(d, body=GOOD_BODY + f"\na {ch} b\n"))
            self.assertTrue(any("dash" in e for e in errs), ch)

    def test_missing_section(self):
        body = GOOD_BODY.replace("## Quality checks", "## Notes")
        self.assertTrue(any("Quality checks" in e for e in self.errors(make_skill(self.root, body=body))))

    def test_broken_relative_link(self):
        body = GOOD_BODY + "\nSee [x](references/missing.md).\n"
        self.assertTrue(any("broken link" in e for e in self.errors(make_skill(self.root, body=body))))

    def test_good_relative_link(self):
        body = GOOD_BODY + "\nSee [x](references/ok.md#part).\n"
        d = make_skill(self.root, body=body)
        (d / "references").mkdir()
        (d / "references" / "ok.md").write_text("# ok\n")
        self.assertEqual(self.errors(d), [])

    def test_table_header_without_separator_rejected(self):
        body = GOOD_BODY + "\n| Time | Event |\n\n## Notes\n"
        self.assertTrue(any("table" in e for e in self.errors(make_skill(self.root, body=body))))

    def test_table_with_separator_passes(self):
        body = GOOD_BODY + "\n| Time | Event |\n|------|-------|\n| 1 | a |\n"
        self.assertEqual(self.errors(make_skill(self.root, body=body)), [])

    def test_placeholder_rejected(self):
        errs = self.errors(make_skill(self.root, body=GOOD_BODY + "\nTODO fill in\n"))
        self.assertTrue(any("placeholder" in e for e in errs))

    def test_word_limit(self):
        errs = self.errors(make_skill(self.root, body=GOOD_BODY + ("word " * 950)))
        self.assertTrue(any("words" in e for e in errs))

    def test_reference_files_are_checked_too(self):
        d = make_skill(self.root)
        (d / "references").mkdir()
        (d / "references" / "x.md").write_text("a \u2014 b\n")
        self.assertTrue(any("x.md" in e and "dash" in e for e in self.errors(d)))

    def test_blocked_term_rejected(self):
        # The test adds a blocked hash for a harmless word so no real term appears here.
        v.BLOCKED_HASHES.add(v._h("zzblockedzz"))
        errs = self.errors(make_skill(self.root, body=GOOD_BODY + "\nzzblockedzz\n"))
        self.assertTrue(any("blocked" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
