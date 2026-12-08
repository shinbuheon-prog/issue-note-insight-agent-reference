"""표준 라이브러리 unittest. 실행: python -m unittest discover -s tests"""
import copy
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from validate_dataset import validate  # noqa: E402
from build_dashboard import build  # noqa: E402

with open(os.path.join(ROOT, "examples", "sample-dataset.json"), encoding="utf-8") as f:
    SAMPLE = json.load(f)


class ValidateTests(unittest.TestCase):
    def test_sample_passes(self):
        self.assertEqual(validate(SAMPLE), [])

    def test_empty_risk_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][0]["implication"]["risk"] = " "
        self.assertTrue(any("risk" in e for e in validate(d)))

    def test_reasonless_watch_item_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][0]["watchlist"]["kr"][0]["reason"] = ""
        self.assertTrue(any("watchlist.kr" in e for e in validate(d)))

    def test_non_https_url_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][0]["sourceUrl"] = "javascript:alert(1)"
        self.assertTrue(any("sourceUrl" in e for e in validate(d)))

    def test_duplicate_issue_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][1]["issueNo"] = d["notes"][0]["issueNo"]
        self.assertTrue(any("issueNo 중복" in e for e in validate(d)))

    def test_unknown_category_rejected_but_other_allowed(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][0]["category"] = "nope"
        self.assertTrue(any("category" in e for e in validate(d)))
        d["notes"][0]["category"] = "other"
        self.assertEqual(validate(d), [])

    def test_empty_notes_ok(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"] = []
        self.assertEqual(validate(d), [])


class ReuseTests(unittest.TestCase):
    def test_industry_sample_passes(self):
        with open(os.path.join(ROOT, "examples", "sample-dataset-industry.json"), encoding="utf-8") as f:
            self.assertEqual(validate(json.load(f)), [])

    def test_custom_issue_pattern_enforced(self):
        d = copy.deepcopy(SAMPLE)
        d["meta"]["issuePattern"] = "^IR-\\d{4}-\\d+$"
        self.assertTrue(any("issueNo 형식" in e for e in validate(d)))

    def test_markets_keys_must_match(self):
        d = copy.deepcopy(SAMPLE)
        d["meta"]["markets"] = [{"id": "us", "label": "미국"}, {"id": "kr", "label": "한국"}]
        errs = validate(d)
        self.assertTrue(any("meta.markets에 없는 키" in e for e in errs))

    def test_bad_markets_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["meta"]["markets"] = [{"id": "KR!", "label": "x"}]
        self.assertTrue(any("meta.markets" in e for e in validate(d)))

    def test_invalid_regex_rejected(self):
        d = copy.deepcopy(SAMPLE)
        d["meta"]["issuePattern"] = "("
        self.assertTrue(any("정규식" in e for e in validate(d)))


class BuildTests(unittest.TestCase):
    def test_script_breakout_escaped(self):
        d = copy.deepcopy(SAMPLE)
        d["notes"][0]["title"] = "</script><img src=x onerror=alert(1)>"
        tpl = open(os.path.join(ROOT, "templates", "dashboard.src.html"), encoding="utf-8").read()
        html = build(d, tpl)
        self.assertEqual(html.count("</script>"), tpl.count("</script>"))
        self.assertIn("\\u003c/script>", html)


if __name__ == "__main__":
    unittest.main()
