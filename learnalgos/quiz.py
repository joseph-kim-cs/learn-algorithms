"""Daily question selection, spaced repetition and progress tracking.

Each question sits in a Leitner box (1-5). A wrong answer sends it back to box 1
(due again tomorrow); a right answer moves it up, stretching the gap before it
returns: 1, 3, 7, 14, 30 days. Each day's set is built from four slots (one of
each question type) plus one rotating extra, preferring in order:
missed-and-due (at most 2 a day) -> never seen -> due for review -> anything else.
"""
import datetime as dt
import random
import threading

from . import config
from .bank import all_questions, public

LOCK = threading.RLock()
INTERVAL_DAYS = {1: 1, 2: 3, 3: 7, 4: 14, 5: 30}
SLOTS = ["mcq", "bigo", "flashcard", "fill"]
EXTRA_ROTATION = ["flashcard", "mcq", "fill", "bigo"]
MAX_REVIEWS = 2  # missed questions resurfaced per day


def _progress_path():
    return config.data_dir() / "progress.json"


def _daily_path():
    return config.data_dir() / "daily.json"


def _load_progress():
    p = config.read_json(_progress_path(), {})
    p.setdefault("questions", {})
    p.setdefault("history", {})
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


def choose(today, questions, progress_questions, count=5):
    rng = random.Random(today.isoformat())
    slots = (SLOTS + [EXTRA_ROTATION[today.toordinal() % len(EXTRA_ROTATION)]])[:count]

    def rank(q):
        return (_priority(progress_questions.get(q["id"]), today), rng.random())

    def slot_rank(q):
        # Missed questions beyond today's review quota wait behind unseen ones.
        (p, due), r = rank(q)
        return ((1.5 if p == 0 else p), due), r

    # Questions missed earlier and now due come back first, whatever their type,
    # but capped so a bad day can't crowd out new material.
    missed = sorted((q for q in questions if _priority(progress_questions.get(q["id"]), today)[0] == 0), key=rank)
    chosen = [q["id"] for q in missed[:MAX_REVIEWS]]
    for q in missed[:MAX_REVIEWS]:
        slots.remove(q["type"]) if q["type"] in slots else slots.pop()

    for qtype in slots:
        pool = [q for q in questions if q["type"] == qtype and q["id"] not in chosen]
        if not pool:  # type exhausted or empty: fall back to anything unchosen
            pool = [q for q in questions if q["id"] not in chosen]
        if not pool:
            break
        pool.sort(key=slot_rank)
        chosen.append(pool[0]["id"])
    rng.shuffle(chosen)
    return chosen


def get_today(today=None):
    today = today or dt.date.today()
    with LOCK:
        bank_ids = {q["id"] for q in all_questions()}
        daily = config.read_json(_daily_path(), None)
        if daily and daily.get("date") == today.isoformat() and set(daily["ids"]) <= bank_ids:
            return daily
        ids = choose(today, all_questions(), _load_progress()["questions"])
        daily = {"date": today.isoformat(), "ids": ids, "results": {},
                 "completed": False, "notified": False}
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
            progress["history"][today.isoformat()] = {
                "answered": len(daily["ids"]),
                "correct": sum(1 for r in daily["results"].values() if r["correct"]),
            }
        config.write_json(_progress_path(), progress)
        config.write_json(_daily_path(), daily)
        return daily


def streak(history, today):
    day = today if today.isoformat() in history else today - dt.timedelta(days=1)
    n = 0
    while day.isoformat() in history:
        n += 1
        day -= dt.timedelta(days=1)
    return n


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
        return {
            "streak": streak(progress["history"], today),
            "days_completed": len(progress["history"]),
            "answered": seen,
            "correct": correct,
            "mastered": mastered,
            "questions_seen": len([1 for q in progress["questions"] if q in bank]),
            "bank_size": len(bank),
            "topics": topic_list,
        }


def today_payload(today=None):
    daily = get_today(today)
    bank = {q["id"]: q for q in all_questions()}
    return {
        "date": daily["date"],
        "completed": daily["completed"],
        "questions": [public(bank[i]) for i in daily["ids"]],
        "results": daily["results"],
        "stats": stats(today),
        "time": config.load_config()["time"],
    }
