import datetime as dt
import json
import os
import re
import sys
import tempfile
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

_TMP = tempfile.TemporaryDirectory()
os.environ["LEARN_ALGOS_HOME"] = _TMP.name  # never touch real progress

from learnalgos import config, quiz, server  # noqa: E402
from learnalgos.bank import all_questions, public  # noqa: E402


class BankTests(unittest.TestCase):
    def test_ids_unique_and_types_known(self):
        ids = [q["id"] for q in all_questions()]
        self.assertEqual(len(ids), len(set(ids)))
        for q in all_questions():
            self.assertIn(q["type"], {"mcq", "bigo", "flashcard", "fill"})
            self.assertTrue(q["topic"])
            self.assertTrue(q["explanation"], q["id"])

    def test_enough_of_each_type(self):
        counts = {}
        for q in all_questions():
            counts[q["type"]] = counts.get(q["type"], 0) + 1
        for t, n in counts.items():
            self.assertGreaterEqual(n, 25, t)

    def test_choice_questions(self):
        for q in all_questions():
            if q["type"] in ("mcq", "bigo"):
                self.assertTrue(0 <= q["answer"] < len(q["choices"]), q["id"])
                self.assertEqual(len(q["choices"]), len(set(q["choices"])), q["id"])
                self.assertTrue(q["prompt"], q["id"])

    def test_flashcards(self):
        for q in all_questions():
            if q["type"] == "flashcard":
                self.assertTrue(q["front"] and q["back"], q["id"])

    def test_public_hides_tests(self):
        for q in all_questions():
            self.assertNotIn("test", public(q))

    def test_fill_markers_match_blanks(self):
        for q in all_questions():
            if q["type"] != "fill":
                continue
            markers = set(re.findall(r"___(\d+)___", q["code"]))
            self.assertEqual(markers, set(q["blanks"]), q["id"])
            self.assertNotIn("___", q["solution"], q["id"])

    def test_fill_solutions_run(self):
        """Every accepted answer, substituted alone, must yield working code."""
        for q in all_questions():
            if q["type"] != "fill":
                continue
            base = {n: spec["answers"][0] for n, spec in q["blanks"].items()}
            variants = [base]
            for n, spec in q["blanks"].items():
                for alt in spec["answers"][1:]:
                    variants.append(dict(base, **{n: alt}))
            for v in variants:
                code = q["code"]
                for n, text in v.items():
                    code = code.replace("___%s___" % n, text)
                with self.subTest(id=q["id"], answers=v):
                    exec(compile(code + "\n" + q["test"], q["id"], "exec"), {})

    def test_wrong_answers_are_rejected(self):
        """Sanity check that the tests have teeth: a broken blank must fail."""
        q = next(x for x in all_questions() if x["id"] == "fill-binary-search")
        code = q["code"].replace("___1___", "<").replace("___2___", "//").replace("___3___", "mid + 1").replace("___4___", "mid - 1")
        with self.assertRaises(AssertionError):
            exec(compile(code + "\n" + q["test"], "x", "exec"), {})


class QuizTests(unittest.TestCase):
    def setUp(self):
        for f in ("progress.json", "daily.json"):
            p = config.data_dir() / f
            if p.exists():
                p.unlink()

    def test_daily_set_shape_and_stability(self):
        day = dt.date(2026, 1, 5)
        d1 = quiz.get_today(day)
        self.assertEqual(len(d1["ids"]), 5)
        self.assertEqual(len(set(d1["ids"])), 5)
        types = {q["id"]: q["type"] for q in all_questions()}
        self.assertEqual({types[i] for i in d1["ids"]}, {"mcq", "bigo", "flashcard", "fill"})
        self.assertEqual(quiz.get_today(day)["ids"], d1["ids"])

    def test_answering_completes_and_streaks(self):
        day = dt.date(2026, 1, 5)
        ids = quiz.get_today(day)["ids"]
        for i, qid in enumerate(ids):
            quiz.record_answer(qid, i % 2 == 0, today=day)
        self.assertTrue(quiz.get_today(day)["completed"])
        self.assertEqual(quiz.stats(day)["streak"], 1)
        # double-submit is ignored
        quiz.record_answer(ids[0], False, today=day)
        self.assertEqual(quiz.stats(day)["answered"], 5)
        # next day: streak survives until the day is missed
        self.assertEqual(quiz.stats(day + dt.timedelta(days=1))["streak"], 1)
        self.assertEqual(quiz.stats(day + dt.timedelta(days=2))["streak"], 0)

    def test_missed_questions_come_back_but_are_capped(self):
        day = dt.date(2026, 1, 5)
        ids = quiz.get_today(day)["ids"]
        for qid in ids:
            quiz.record_answer(qid, False, today=day)
        nxt = quiz.get_today(day + dt.timedelta(days=1))["ids"]
        self.assertEqual(len(nxt), 5)
        self.assertEqual(len(set(nxt) & set(ids)), quiz.MAX_REVIEWS)
        types = {q["id"]: q["type"] for q in all_questions()}
        self.assertEqual({types[i] for i in nxt}, {"mcq", "bigo", "flashcard", "fill"})

    def test_correct_answers_are_not_due_tomorrow(self):
        day = dt.date(2026, 1, 5)
        ids = quiz.get_today(day)["ids"]
        for qid in ids:
            quiz.record_answer(qid, True, today=day)
        nxt = quiz.get_today(day + dt.timedelta(days=1))["ids"]
        self.assertFalse(set(nxt) & set(ids))

    def test_no_repeats_until_bank_is_seen(self):
        seen = set()
        day = dt.date(2026, 1, 5)
        for n in range(6):
            d = day + dt.timedelta(days=n)
            for qid in quiz.get_today(d)["ids"]:
                self.assertNotIn(qid, seen)
                seen.add(qid)
                quiz.record_answer(qid, True, today=d)

    def test_unknown_question_rejected(self):
        with self.assertRaises(ValueError):
            quiz.record_answer("nope", True)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.make_server(0)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()
        for f in ("progress.json", "daily.json"):
            p = config.data_dir() / f
            if p.exists():
                p.unlink()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def _get(self, path, headers=None):
        req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path), headers=headers or {})
        return server._NO_PROXY.open(req, timeout=5)

    def test_ping_and_static(self):
        self.assertTrue(server.ping(self.port))
        self.assertIn(b"Daily Algorithms", self._get("/").read())
        self.assertIn("javascript", self._get("/app.js").headers["Content-Type"])

    def test_no_path_traversal(self):
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self._get("/..%2f..%2fREADME.md")
        self.assertEqual(cm.exception.code, 404)

    def test_bad_host_rejected(self):
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self._get("/api/today", {"Host": "evil.example.com"})
        self.assertEqual(cm.exception.code, 403)

    def test_today_and_answer_flow(self):
        data = json.load(self._get("/api/today"))
        self.assertEqual(len(data["questions"]), 5)
        for q in data["questions"]:
            self.assertNotIn("test", q)
        qid = data["questions"][0]["id"]
        req = urllib.request.Request("http://127.0.0.1:%d/api/answer" % self.port,
                                     data=json.dumps({"id": qid, "correct": True}).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        after = json.load(server._NO_PROXY.open(req, timeout=5))
        self.assertTrue(after["results"][qid]["correct"])
        bad = urllib.request.Request("http://127.0.0.1:%d/api/answer" % self.port,
                                     data=b'{"id": "nope", "correct": true}',
                                     headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as cm:
            server._NO_PROXY.open(bad, timeout=5)
        self.assertEqual(cm.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
