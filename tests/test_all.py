import datetime as dt
import json
import os
import plistlib
import re
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

_TMP = tempfile.TemporaryDirectory()
os.environ["LEARN_ALGOS_HOME"] = _TMP.name  # never touch real progress

from learnalgos import config, lessons, notify, quiz, schedule, server  # noqa: E402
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


def _wipe():
    for f in ("progress.json", "daily.json"):
        p = config.data_dir() / f
        if p.exists():
            p.unlink()


MON = dt.date(2026, 1, 5)


class LessonTests(unittest.TestCase):
    def test_index_lists_every_lesson_once(self):
        files = {p.stem for p in lessons.LESSONS_DIR.glob("*.md")} - {"index", "log", "CLAUDE"}
        order = [slug for slug, _ in lessons._order()]
        self.assertEqual(len(order), len(set(order)))
        self.assertEqual(set(order), files)

    def test_every_question_belongs_to_exactly_one_lesson(self):
        used = [q for lesson in lessons.all_lessons().values() for q in lesson["questions"]]
        self.assertEqual(sorted(used), sorted(q["id"] for q in all_questions()))
        for slug, lesson in lessons.all_lessons().items():
            self.assertGreaterEqual(len(lesson["questions"]), quiz.PER_TOPIC, slug)

    def test_links_point_at_real_lessons(self):
        every = lessons.all_lessons()
        for slug, lesson in every.items():
            for other in re.findall(r"\[\[([a-z0-9-]+)\]\]", lesson["body"]) + lesson["builds_on"]:
                self.assertIn(other, every, slug)

    def test_lesson_code_runs(self):
        for slug, lesson in lessons.all_lessons().items():
            blocks = re.findall(r"```python\n(.*?)```", lesson["body"], re.S)
            self.assertTrue(blocks, slug)
            for n, code in enumerate(blocks):
                with self.subTest(lesson=slug, block=n):
                    exec(compile(code, slug, "exec"), {})

    def test_graph_covers_every_lesson(self):
        for slug in lessons.all_lessons():
            self.assertTrue(lessons.key_ideas(slug), "%s: rebuild with /understand-knowledge lessons" % slug)


class QuizTests(unittest.TestCase):
    def setUp(self):
        _wipe()

    def _finish(self, day, correct=True):
        daily = quiz.get_today(day)
        for qid in daily["ids"]:
            quiz.record_answer(qid, correct, today=day)
        return daily

    def test_first_session_is_three_questions_on_the_first_topic(self):
        daily = quiz.get_today(MON)
        first = next(iter(lessons.all_lessons().values()))
        self.assertEqual(daily["topic"], first["slug"])
        self.assertEqual(len(daily["ids"]), 3)
        self.assertTrue(set(daily["ids"]) <= set(first["questions"]))
        self.assertEqual(daily["review"], [])
        self.assertEqual(quiz.get_today(MON)["ids"], daily["ids"])

    def test_topic_waits_until_finished(self):
        first = quiz.get_today(MON)["topic"]
        self.assertEqual(quiz.get_today(MON + dt.timedelta(days=1))["topic"], first)
        self._finish(MON + dt.timedelta(days=2))
        self.assertEqual(quiz.get_today(MON + dt.timedelta(days=2))["topic"], first)  # same day
        self.assertEqual(quiz.get_today(MON + dt.timedelta(days=3))["topic"], list(lessons.all_lessons())[1])

    def test_one_missed_question_is_reviewed_later(self):
        missed = self._finish(MON, correct=False)["ids"]
        nxt = quiz.get_today(MON + dt.timedelta(days=1))
        self.assertEqual(len(nxt["ids"]), 4)
        self.assertEqual(len(nxt["review"]), quiz.MAX_REVIEWS)
        self.assertTrue(set(nxt["review"]) <= set(missed))

    def test_every_topic_gets_a_full_session_then_it_cycles(self):
        day = MON
        order = list(lessons.all_lessons())
        for slug in order + order[:2]:
            daily = self._finish(day)
            self.assertEqual(daily["topic"], slug)
            self.assertEqual(len(daily["ids"]), 3, slug)
            day += dt.timedelta(days=1)

    def test_workday_streak_ignores_weekends(self):
        fri, next_mon = dt.date(2026, 1, 9), dt.date(2026, 1, 12)
        self._finish(fri)
        self.assertEqual(quiz.stats(next_mon)["streak"], 1)
        self._finish(next_mon)
        self.assertEqual(quiz.stats(next_mon)["streak"], 2)
        self.assertEqual(quiz.stats(dt.date(2026, 1, 14))["streak"], 0)  # Tuesday missed

    def test_double_submit_counts_once(self):
        qid = self._finish(MON)["ids"][0]
        quiz.record_answer(qid, False, today=MON)
        self.assertEqual(quiz.stats(MON)["answered"], 3)

    def test_old_format_daily_file_is_replaced(self):
        config.write_json(config.data_dir() / "daily.json",
                          {"date": MON.isoformat(), "ids": [], "results": {}, "completed": False, "notified": True})
        daily = quiz.get_today(MON)
        self.assertIn("topic", daily)
        self.assertTrue(daily["notified"])

    def test_unknown_question_rejected(self):
        with self.assertRaises(ValueError):
            quiz.record_answer("nope", True)


class ScheduleTests(unittest.TestCase):
    def test_weekend_notification_is_skipped(self):
        class Saturday(dt.date):
            @classmethod
            def today(cls):
                return cls(2026, 1, 10)

        with mock.patch.object(notify.dt, "date", Saturday), mock.patch.object(notify, "send") as send:
            self.assertEqual(notify.run_notify(), 0)
        send.assert_not_called()

    @unittest.skipUnless(sys.platform == "darwin", "launchd only")
    def test_launchd_runs_monday_to_friday(self):
        done = mock.Mock(returncode=0)
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(schedule, "_run", return_value=done), \
                mock.patch.object(schedule, "_mac_plist", return_value=Path(tmp) / "x.plist"):
            schedule.install("09:30")
            with open(Path(tmp) / "x.plist", "rb") as f:
                when = plistlib.load(f)["StartCalendarInterval"]
        self.assertEqual([w["Weekday"] for w in when], [1, 2, 3, 4, 5])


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
        self.assertEqual(len(data["questions"]), 3)
        self.assertTrue(data["lesson"]["body"])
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


    def test_lesson_endpoint(self):
        lesson = json.load(self._get("/api/lesson?slug=binary-search"))
        self.assertIn("understand-explain article:binary-search", lesson["command"])
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self._get("/api/lesson?slug=../../README")
        self.assertEqual(cm.exception.code, 404)

    def test_cross_site_style_posts_rejected(self):
        for path, expected in (("/api/answer", 415), ("/api/shutdown", 404)):
            req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path), data=b"{}",
                                         headers={"Content-Type": "text/plain"}, method="POST")
            with self.assertRaises(urllib.error.HTTPError) as cm:
                server._NO_PROXY.open(req, timeout=5)
            self.assertEqual(cm.exception.code, expected)


class ReplaceServerTests(unittest.TestCase):
    def test_background_server_has_no_idle_timeout(self):
        with mock.patch.object(server.subprocess, "Popen") as popen, \
                mock.patch.object(server, "ping", return_value=True):
            server._spawn(8765)
        self.assertNotIn("--idle-minutes", popen.call_args[0][0])

    def test_outdated_server_can_be_stopped(self):
        httpd = server.make_server(0)
        thread = threading.Thread(target=server.serve_forever, args=(httpd,), daemon=True)
        thread.start()
        self.assertTrue(server._stop(httpd.server_address[1]))
        thread.join(5)
        self.assertFalse(thread.is_alive())


if __name__ == "__main__":
    unittest.main()
