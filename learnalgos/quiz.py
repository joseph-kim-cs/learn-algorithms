"""Daily topic selection, spaced repetition and progress tracking.

One lesson per workday, in the order of lessons/index.md. A topic stays current until
its questions are answered, so a skipped day never skips a topic. Each session asks
five multiple-choice questions: about that lesson, except that at most one is a missed question
from an earlier one.

Each question sits in a Leitner box (1-5). A wrong answer sends it back to box 1
(due again the next day); a right answer moves it up: 1, 3, 7, 14, 30 days.
"""
import datetime as dt
import random
import re
import threading

from . import config, lessons
from .bank import all_questions, public

LOCK = threading.RLock()
INTERVAL_DAYS = {1: 1, 2: 3, 3: 7, 4: 14, 5: 30}
PER_DAY = 5
SLOTS = ["mcq", "bigo", "code", "mcq", "code"]  # the mix to aim for
MAX_REVIEWS = 1  # missed questions from earlier topics, per day


def is_workday(day):
    return day.weekday() < 5


def _progress_path():
    return config.data_dir() / "progress.json"


def _daily_path():
    return config.data_dir() / "daily.json"


def _load_progress():
    p = config.read_json(_progress_path(), {})
    p.setdefault("questions", {})
    p.setdefault("history", {})
    p.setdefault("topics_done", {})  # slug -> date last completed
    return p


def _priority(rec, today):
    """Lower sorts first. Second element breaks ties (oldest due date first)."""
    if not rec:
        return (1, "")
    box = rec.get("box", 1)
    last = dt.date.fromisoformat(rec["last"])
    due = last + dt.timedelta(days=INTERVAL_DAYS[box])
    if due <= today:
        return (0 if box == 1 else 2, due.isoformat())
    return (3, due.isoformat())


def current_topic(topics_done, order):
    """The first unfinished lesson; after the last one, start over with the oldest."""
    for slug in order:
        if slug not in topics_done:
            return slug
    return min(order, key=lambda s: topics_done[s])


def exercise(qid):
    """Questions on the same exercise can give away each other's answers."""
    return re.sub(r"^(fc|fill)-|-\d+$", "", qid)


def choose(today, lesson, progress):
    """Return (question ids, review ids) for a day's session on `lesson`."""
    rng = random.Random(today.isoformat())
    bank = {q["id"]: q for q in all_questions()}
    records = progress["questions"]

    def rank(qid):
        return (_priority(records.get(qid), today), rng.random())

    pool = sorted((q for q in lesson["questions"] if q in bank), key=rank)
    missed = sorted((q for q in records if q in bank and q not in pool
                     and _priority(records[q], today)[0] == 0), key=rank)
    review = missed[:MAX_REVIEWS]
    wanted = PER_DAY - len(review)
    chosen, used = [], {exercise(q) for q in review}

    def take(qid):
        if len(chosen) < wanted and exercise(qid) not in used:
            chosen.append(qid)
            used.add(exercise(qid))
            return True
        return False

    for kind in SLOTS:
        any(take(q) for q in pool if bank[q]["type"] == kind)
    for qid in pool:  # a lesson lacking one kind still gets a full set
        take(qid)
    return chosen + review, review


def get_today(today=None):
    today = today or dt.date.today()
    with LOCK:
        bank_ids = {q["id"] for q in all_questions()}
        every = lessons.all_lessons()
        daily = config.read_json(_daily_path(), None)
        same_day = bool(daily) and daily.get("date") == today.isoformat()
        if same_day and daily.get("topic") in every and set(daily["ids"]) <= bank_ids \
                and (daily["results"] or len(daily["ids"]) == PER_DAY):
            return daily
        progress = _load_progress()
        topic = current_topic(progress["topics_done"], list(every))
        ids, review = choose(today, every[topic], progress)
        daily = {"date": today.isoformat(), "topic": topic, "ids": ids, "review": review,
                 "results": {}, "completed": False,
                 "notified": same_day and bool(daily.get("notified"))}
        config.write_json(_daily_path(), daily)
        return daily


def mark_notified(today=None):
    with LOCK:
        daily = get_today(today)
        daily["notified"] = True
        config.write_json(_daily_path(), daily)


def record_answer(qid, correct, response=None, today=None):
    today = today or dt.date.today()
    with LOCK:
        daily = get_today(today)
        if qid not in daily["ids"]:
            raise ValueError("question is not part of today's set")
        if qid in daily["results"]:  # first answer wins; reloads can't double count
            return daily
        daily["results"][qid] = {"correct": bool(correct), "response": response}

        progress = _load_progress()
        rec = progress["questions"].get(qid, {"seen": 0, "correct": 0, "box": 0})
        rec["seen"] += 1
        if correct:
            rec["correct"] += 1
            rec["box"] = min(max(rec["box"], 1) + 1, 5)
        else:
            rec["box"] = 1
        rec["last"] = today.isoformat()
        rec["last_correct"] = bool(correct)
        progress["questions"][qid] = rec

        if len(daily["results"]) == len(daily["ids"]):
            daily["completed"] = True
            progress["topics_done"][daily["topic"]] = today.isoformat()
            progress["history"][today.isoformat()] = {
                "topic": daily["topic"],
                "answered": len(daily["ids"]),
                "correct": sum(1 for r in daily["results"].values() if r["correct"]),
            }
        config.write_json(_progress_path(), progress)
        config.write_json(_daily_path(), daily)
        return daily


def streak(history, today):
    """Consecutive workdays completed. Weekends never break it, and count if you study."""
    day = today if today.isoformat() in history else today - dt.timedelta(days=1)
    n = 0
    while True:
        if day.isoformat() in history:
            n += 1
        elif is_workday(day):
            return n
        day -= dt.timedelta(days=1)


def stats(today=None):
    today = today or dt.date.today()
    with LOCK:
        progress = _load_progress()
        bank = {q["id"]: q for q in all_questions()}
        seen = correct = 0
        topics = {}
        mastered = 0
        for qid, rec in progress["questions"].items():
            if qid not in bank:
                continue
            seen += rec["seen"]
            correct += rec["correct"]
            if rec.get("box", 1) >= 4:
                mastered += 1
            t = topics.setdefault(bank[qid]["topic"], {"topic": bank[qid]["topic"], "seen": 0, "correct": 0})
            t["seen"] += rec["seen"]
            t["correct"] += rec["correct"]
        topic_list = sorted(topics.values(), key=lambda t: (t["correct"] / t["seen"], -t["seen"]))
        every = lessons.all_lessons()
        return {
            "streak": streak(progress["history"], today),
            "topics_done": len([t for t in progress["topics_done"] if t in every]),
            "topics_total": len(every),
            "days_completed": len(progress["history"]),
            "answered": seen,
            "correct": correct,
            "mastered": mastered,
            "questions_seen": len([1 for q in progress["questions"] if q in bank]),
            "bank_size": len(bank),
            "topics": topic_list,
        }


def today_payload(today=None):
    today = today or dt.date.today()
    with LOCK:
        daily = get_today(today)
        every = lessons.all_lessons()
        done = _load_progress()["topics_done"]
        bank = {q["id"]: q for q in all_questions()}
        upcoming = current_topic(done, list(every))
        return {
            "date": daily["date"],
            "weekend": not is_workday(today),
            "completed": daily["completed"],
            "lesson": lessons.payload(daily["topic"], every),
            "next_title": every[upcoming]["title"] if daily["completed"] else None,
            "path": [{"slug": s, "title": l["title"], "module": l["module"], "done": done.get(s)}
                     for s, l in every.items()],
            "lessons_dir": str(lessons.LESSONS_DIR),
            "questions": [public(bank[i]) for i in daily["ids"]],
            "review": daily["review"],
            "results": daily["results"],
            "stats": stats(today),
            "time": config.load_config()["time"],
        }
