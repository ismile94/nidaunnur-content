"""python3 -m unittest discover push"""
import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path

import announce as an

TEXT = {x: {"title": f"Başlık {x}", "body": "Metin"} for x in an.LANGS}
ITEM = {"id": "ornek-1", "target": "khatm", "text": TEXT}


class Phone:
    """Firebase'in yerine geçer."""

    def __init__(self, bad=(), lost=()):
        self.bad, self.lost, self.got = bad, lost, []

    def __call__(self, msg, dry):
        lang = msg["topic"].rsplit("_", 1)[1]
        if lang in self.bad:
            raise an.Stop("400")
        if dry:
            return
        self.got.append(msg["topic"])
        if lang in self.lost:
            raise an.Unsure("timeout")


class AnnounceTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.write(ITEM)
        an.write(self.root / "sent.json", {})

    def write(self, item):
        an.write(self.root / "announcements.json", {"announcements": [item]})

    def sent(self):
        return json.loads((self.root / "sent.json").read_text())

    def go(self, to, phone=None, *more, connect=None):
        phone = phone or Phone()
        plan = str(self.root / "plan.json")
        with contextlib.redirect_stdout(io.StringIO()):
            an.main(["reserve", "--id", "ornek-1", "--to", to, "--plan", plan, *more], self.root)
            an.main(["send", "--plan", plan], self.root, connect or (lambda: phone))
        return phone.got

    def test_everyone_only_after_test_and_only_once(self):
        with self.assertRaisesRegex(an.Stop, "yalnızca bana"):
            self.go("all")
        self.assertEqual(set(self.go("test")), {f"announce_test_{x}" for x in an.LANGS})
        self.assertEqual(set(self.go("all")), {f"announce_{x}" for x in an.LANGS})
        with self.assertRaisesRegex(an.Stop, "zaten"):
            self.go("all")

    def test_changed_text_is_tested_again(self):
        self.go("test")
        for change in ({"target": "quran"}, {"text": {**TEXT, "tr": {"title": "Yeni", "body": "Metin"}}}):
            self.write({**ITEM, **change})
            with self.assertRaisesRegex(an.Stop, "yalnızca bana"):
                self.go("all")

    def test_missing_languages_need_a_tick_and_can_follow(self):
        self.write({**ITEM, "text": {"tr": TEXT["tr"]}})
        self.go("test")
        with self.assertRaisesRegex(an.Stop, "Eksik diller"):
            self.go("all")
        self.assertEqual(self.go("all", None, "--allow-missing"), ["announce_tr"])
        self.write(ITEM)
        self.go("test")
        self.assertEqual(len(self.go("all")), 13)

    def test_one_bad_language_stops_all(self):
        self.go("test")
        phone = Phone(bad=("ha",))
        with self.assertRaises(an.Stop):
            self.go("all", phone)
        self.assertEqual(phone.got, [])
        self.assertNotIn("all", self.sent()["ornek-1"])

    def test_no_answer_is_never_sent_twice(self):
        self.go("test")
        with self.assertRaisesRegex(an.Stop, "gitmiş olabilir"):
            self.go("all", Phone(lost=("tr",)))
        with self.assertRaisesRegex(an.Stop, "zaten"):
            self.go("all")

    def test_missing_key_leaves_no_record(self):
        def no_key():
            raise an.Stop("anahtar yok")
        with self.assertRaisesRegex(an.Stop, "anahtar yok"):
            self.go("test", connect=no_key)
        self.assertEqual(self.sent(), {})

    def test_message_is_silent(self):
        m = an.message({**ITEM, "hours": 2}, "tr", "all", 1000)
        self.assertNotIn("sound", json.dumps(m))
        self.assertEqual(m["android"]["ttl"], "7200s")
        self.assertEqual(m["apns"]["headers"]["apns-expiration"], "8200")
        self.assertEqual(m["data"], {"announcement": "ornek-1", "target": "khatm"})

    def test_bad_files(self):
        for change in ({"id": "Büyük"}, {"target": "uzay"}, {"link": "http://x.y"}, {"link": "https://x.y"},
                       {"hours": 0}, {"hours": True}, {"text": {}}, {"text": {"xx": TEXT["tr"]}}, {"baslik": 1},
                       {"text": {"tr": {"title": "a" * 51, "body": "b"}}}, {"text": {"tr": "metin"}}):
            item = copy.deepcopy(ITEM) | change
            self.assertTrue(an.problems({"announcements": [item]}), change)
        self.assertEqual(an.problems({"announcements": [ITEM]}), [])
        self.assertTrue(an.problems({"announcements": [ITEM, ITEM]}))


if __name__ == "__main__":
    unittest.main()
