import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import improve_skills as imp  # noqa: E402


def reply(files=None, summary=None):
    return json.dumps({"files": files or [], "summary": summary or ["No changes"]})


class FakeModel:
    """Returns queued replies in order and records the prompts it was sent."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.prompts = []

    def __call__(self, messages):
        self.prompts.append(messages)
        return self.replies.pop(0)


class ParseTests(unittest.TestCase):
    def test_plain_json(self):
        self.assertEqual(imp.parse_reply(reply(summary=["x"]))["summary"], ["x"])

    def test_json_in_code_fence(self):
        self.assertEqual(imp.parse_reply("```json\n" + reply() + "\n```")["files"], [])

    def test_empty_reply_raises_value_error(self):
        for empty in (None, ""):
            with self.assertRaises(ValueError):
                imp.parse_reply(empty)

    def test_garbage_raises(self):
        with self.assertRaises(ValueError):
            imp.parse_reply("sorry, I cannot")


class SafePathTests(unittest.TestCase):
    def setUp(self):
        self.skill = Path("/r/skills/api-testing")

    def test_allows_skill_md_and_references(self):
        self.assertTrue(imp.safe_path(self.skill, "SKILL.md"))
        self.assertTrue(imp.safe_path(self.skill, "references/new-topic.md"))

    def test_repo_relative_paths_are_normalized(self):
        self.assertEqual(imp.normalize_path("api-testing", "skills/api-testing/SKILL.md"), "SKILL.md")
        self.assertEqual(imp.normalize_path("api-testing", "./references/a.md"), "references/a.md")
        self.assertEqual(imp.normalize_path("api-testing", "skills/other/SKILL.md"), "skills/other/SKILL.md")

    def test_rejects_escape_and_other_types(self):
        for bad in ["../other/SKILL.md", "/etc/passwd", "references/x.sh", "scripts/a.md", "references/../../x.md", ""]:
            self.assertFalse(imp.safe_path(self.skill, bad), bad)


class ImproveSkillTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        shutil.copytree(ROOT / "skills" / "api-testing", self.repo / "skills" / "api-testing")
        shutil.copytree(ROOT / "skills" / "skill-authoring-review", self.repo / "skills" / "skill-authoring-review")
        (self.repo / "docs").mkdir()
        shutil.copy(ROOT / "docs" / "skill-style-guide.md", self.repo / "docs")
        self.skill_md = self.repo / "skills" / "api-testing" / "SKILL.md"
        self.original = self.skill_md.read_text()

    def tearDown(self):
        self._tmp.cleanup()

    def run_skill(self, model):
        return imp.improve_skill(self.repo, "api-testing", model)

    def test_no_changes(self):
        lines = self.run_skill(FakeModel(reply()))
        self.assertEqual(self.skill_md.read_text(), self.original)
        self.assertIn("No changes", lines[0])

    def test_valid_edit_is_written(self):
        new = self.original.replace("## Workflow", "Extra sentence that is fine.\n\n## Workflow", 1)
        lines = self.run_skill(FakeModel(reply([{"path": "SKILL.md", "content": new}], ["Added a sentence"])))
        self.assertEqual(self.skill_md.read_text(), new)
        self.assertIn("Added a sentence", lines)

    def test_invalid_edit_gets_one_fix_attempt(self):
        bad = self.original.replace("## Workflow", "a \u2014 b\n\n## Workflow", 1)
        good = self.original.replace("## Workflow", "a - b\n\n## Workflow", 1)
        model = FakeModel(reply([{"path": "SKILL.md", "content": bad}]), reply([{"path": "SKILL.md", "content": good}], ["Fixed"]))
        self.run_skill(model)
        self.assertEqual(self.skill_md.read_text(), good)
        self.assertIn("dash", model.prompts[1][-1]["content"])  # validator errors were fed back

    def test_still_invalid_is_reverted(self):
        bad = self.original.replace("## Workflow", "a \u2014 b\n\n## Workflow", 1)
        model = FakeModel(reply([{"path": "SKILL.md", "content": bad}]), reply([{"path": "SKILL.md", "content": bad}]))
        lines = self.run_skill(model)
        self.assertEqual(self.skill_md.read_text(), self.original)
        self.assertTrue(any("reverted" in l for l in lines))

    def test_unsafe_path_is_ignored(self):
        lines = self.run_skill(FakeModel(reply([{"path": "../../README.md", "content": "x"}])))
        self.assertFalse((self.repo / "README.md").exists())
        self.assertTrue(any("ignored" in l for l in lines))

    def test_claims_are_dropped_when_nothing_was_applied(self):
        lines = self.run_skill(FakeModel(reply([{"path": "../x.md", "content": "x"}], ["Added a great rule"])))
        self.assertNotIn("Added a great rule", lines)
        self.assertTrue(any("No changes applied" in l for l in lines))

    def test_repo_relative_path_edit_is_applied(self):
        new = self.original.replace("## Workflow", "Fine sentence.\n\n## Workflow", 1)
        self.run_skill(FakeModel(reply([{"path": "skills/api-testing/SKILL.md", "content": new}])))
        self.assertEqual(self.skill_md.read_text(), new)

    def test_new_reference_file_removed_on_revert(self):
        bad = self.original + "\na \u2014 b\n"
        files = [{"path": "SKILL.md", "content": bad}, {"path": "references/extra.md", "content": "# Extra\n"}]
        self.run_skill(FakeModel(reply(files), reply(files)))
        self.assertFalse((self.repo / "skills/api-testing/references/extra.md").exists())

    def test_model_error_leaves_skill_unchanged(self):
        def broken(_):
            raise RuntimeError("all free models busy")
        lines = self.run_skill(broken)
        self.assertEqual(self.skill_md.read_text(), self.original)
        self.assertTrue(any("skipped" in l for l in lines))

    def test_prompt_contains_style_guide_and_skill(self):
        model = FakeModel(reply())
        self.run_skill(model)
        sent = model.prompts[0][-1]["content"]
        self.assertIn("Skill style guide", sent)
        self.assertIn("name: api-testing", sent)


class TimeBudgetTests(unittest.TestCase):
    def test_stops_starting_skills_after_deadline(self):
        now = [0.0]
        seen = []

        def improve(repo, name, model):
            seen.append(name)
            now[0] += 600  # each skill takes 10 minutes
            return ["edited"]

        out = imp.run_skills(Path("/r"), ["a", "b", "c"], model=None, deadline_s=900,
                             clock=lambda: now[0], improve=improve)
        self.assertEqual(seen, ["a", "b"])
        self.assertIn("- not started: time budget used up", out)

    def test_all_skills_run_when_time_allows(self):
        out = imp.run_skills(Path("/r"), ["a", "b"], model=None, deadline_s=900,
                             clock=lambda: 0.0, improve=lambda r, n, m: ["ok"])
        self.assertEqual(out.count("- ok"), 2)


class ModelListTests(unittest.TestCase):
    def test_empty_or_unset_uses_free_defaults(self):
        for value in (None, "", " , "):
            self.assertEqual(imp.model_list(value), imp.DEFAULT_MODELS.split(","))

    def test_nemotron_is_tried_first(self):
        self.assertTrue(imp.model_list(None)[0].startswith("nvidia/nemotron"))

    def test_custom_list(self):
        self.assertEqual(imp.model_list("a:free, b:free"), ["a:free", "b:free"])


OK = '{"files": [], "summary": ["No changes"]}'


class OpenRouterRetryTests(unittest.TestCase):
    def setUp(self):
        self._orig = imp.urllib.request.urlopen

    def tearDown(self):
        imp.urllib.request.urlopen = self._orig

    def fake_urlopen(self, codes):
        import io
        def urlopen(req, timeout):
            code = codes.pop(0)
            if code != 200:
                raise imp.urllib.error.HTTPError(req.full_url, code, "err", {}, io.BytesIO(b""))
            body = json.dumps({"choices": [{"message": {"content": OK}}]}).encode()
            return io.BytesIO(body)
        imp.urllib.request.urlopen = urlopen

    def test_retries_rate_limit_then_succeeds(self):
        self.fake_urlopen([429, 503, 200])  # 3 attempts by default
        waits = []
        call = imp.openrouter_model("k", ["m:free"], sleep=waits.append)
        self.assertEqual(call([{"role": "user", "content": "x"}]), OK)
        self.assertEqual(waits, [30, 60])

    def test_empty_content_falls_through_to_next_model(self):
        import io
        sent = []
        replies = [None, OK]
        def urlopen(req, timeout):
            sent.append(json.loads(req.data)["models"])
            body = {"model": "x", "choices": [{"message": {"content": replies.pop(0)}}]}
            return io.BytesIO(json.dumps(body).encode())
        imp.urllib.request.urlopen = urlopen
        call = imp.openrouter_model("k", ["a:free", "b:free"], sleep=lambda s: None)
        self.assertEqual(call([]), OK)
        self.assertEqual(sent, [["a:free", "b:free"], ["b:free", "a:free"]])

    def test_prose_reply_without_json_falls_through_to_next_model(self):
        import io
        replies = ["Here are my thoughts on the skill.", OK]
        def urlopen(req, timeout):
            body = {"model": "x", "choices": [{"message": {"content": replies.pop(0)}}]}
            return io.BytesIO(json.dumps(body).encode())
        imp.urllib.request.urlopen = urlopen
        call = imp.openrouter_model("k", ["a:free", "b:free"], sleep=lambda s: None)
        self.assertEqual(call([]), OK)

    def test_hard_stop_raises_before_request(self):
        self.fake_urlopen([200])
        call = imp.openrouter_model("k", ["m:free"], sleep=lambda s: None, clock=lambda: 100.0, stop_at=50.0)
        with self.assertRaises(TimeoutError):
            call([])

    def test_non_retryable_error_raises_without_waiting(self):
        self.fake_urlopen([401])
        waits = []
        with self.assertRaises(imp.urllib.error.HTTPError):
            imp.openrouter_model("k", ["m:free"], sleep=waits.append)([])
        self.assertEqual(waits, [])


if __name__ == "__main__":
    unittest.main()
