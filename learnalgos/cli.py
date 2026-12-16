import argparse
import webbrowser

from . import config, lessons, notify, quiz, schedule, server


def _coerce(key, value):
    default = config.DEFAULTS[key]
    if isinstance(default, bool):
        return value.lower() in ("1", "true", "yes", "on")
    if isinstance(default, int):
        return int(value)
    return value


def cmd_open(args):
    url = server.ensure_running(config.load_config())
    print("Opening %s" % url)
    webbrowser.open(url)
    return 0


def cmd_serve(args):
    cfg = config.load_config()
    port = args.port or int(cfg["port"])
    if server.ping(port):
        print("Already running at http://localhost:%d/" % port)
        if not args.no_open:
            webbrowser.open("http://localhost:%d/" % port)
        return 0
    httpd = server.make_server(port)
    print("Serving on http://localhost:%d/  (Ctrl+C to stop)" % port, flush=True)
    if not args.no_open:
        webbrowser.open("http://localhost:%d/" % port)
    server.serve_forever(httpd, args.idle_minutes)
    return 0


def cmd_notify(args):
    return notify.run_notify(force=args.force, open_browser=False if args.no_open else None)


def cmd_install(args):
    cfg = config.load_config()
    hhmm = args.time or cfg["time"]
    schedule.parse_time(hhmm)
    cfg["time"] = hhmm
    config.save_config(cfg)
    print(schedule.install(hhmm))
    print("You'll get a notification Monday to Friday at %s. Try it now:  python3 learn.py notify --force" % hhmm)
    return 0


def cmd_uninstall(args):
    print(schedule.uninstall())
    return 0


def cmd_status(args):
    cfg = config.load_config()
    print("Schedule : %s  (Mon-Fri at %s)" % (schedule.status(), cfg["time"]))
    print("Server   : %s" % ("running on port %d" % cfg["port"] if server.ping(int(cfg["port"])) else "not running"))
    print("Progress : %s" % config.data_dir())
    return cmd_stats(args)


def cmd_stats(args):
    s = quiz.stats()
    acc = "%d%%" % round(100 * s["correct"] / s["answered"]) if s["answered"] else "-"
    print("Streak   : %d workday(s)   Topics finished: %d/%d" % (s["streak"], s["topics_done"], s["topics_total"]))
    today = quiz.get_today()
    print("Today    : %s%s" % (lessons.all_lessons()[today["topic"]]["title"],
                              " (done)" if today["completed"] else ""))
    print("Answered : %d   Accuracy: %s   Mastered: %d   Seen: %d/%d questions"
          % (s["answered"], acc, s["mastered"], s["questions_seen"], s["bank_size"]))
    if s["topics"]:
        print("Weakest topics:")
        for t in s["topics"][:5]:
            print("  %-28s %d/%d correct" % (t["topic"], t["correct"], t["seen"]))
    return 0


def cmd_config(args):
    cfg = config.load_config()
    if args.key:
        if args.key not in config.DEFAULTS:
            raise SystemExit("Unknown setting. Options: " + ", ".join(config.DEFAULTS))
        if args.value is not None:
            cfg[args.key] = _coerce(args.key, args.value)
            config.save_config(cfg)
    for k in config.DEFAULTS:
        print("%-13s %s" % (k, cfg[k]))
    if args.key == "time" and args.value:
        print("Run `python3 learn.py install` to apply the new time.")
    return 0


def cmd_check(args):
    from .bank import all_questions
    qs = all_questions()
    counts = {}
    for q in qs:
        counts[q["type"]] = counts.get(q["type"], 0) + 1
    print("%d questions: %s" % (len(qs), ", ".join("%s=%d" % kv for kv in sorted(counts.items()))))
    print("%d lessons" % len(lessons.all_lessons()))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="learn.py", description="One algorithm topic every workday.")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("open", help="open today's lesson in your browser (default)").set_defaults(fn=cmd_open)
    sp = sub.add_parser("serve", help="run the quiz server in the foreground")
    sp.add_argument("--port", type=int)
    sp.add_argument("--no-open", action="store_true")
    sp.add_argument("--idle-minutes", type=int, default=0, help="exit after this many idle minutes")
    sp.set_defaults(fn=cmd_serve)
    sn = sub.add_parser("notify", help="send today's notification (what the scheduler runs)")
    sn.add_argument("--force", action="store_true", help="send even if already sent/completed today")
    sn.add_argument("--no-open", action="store_true", help="don't open the browser")
    sn.set_defaults(fn=cmd_notify)
    si = sub.add_parser("install", help="schedule the Mon-Fri notification")
    si.add_argument("--time", help="HH:MM, 24h local time (default 09:30)")
    si.set_defaults(fn=cmd_install)
    sub.add_parser("uninstall", help="remove the daily schedule").set_defaults(fn=cmd_uninstall)
    sub.add_parser("status", help="show schedule, server and progress").set_defaults(fn=cmd_status)
    sub.add_parser("stats", help="show streak and accuracy").set_defaults(fn=cmd_stats)
    sc = sub.add_parser("config", help="show or change a setting")
    sc.add_argument("key", nargs="?")
    sc.add_argument("value", nargs="?")
    sc.set_defaults(fn=cmd_config)
    sub.add_parser("check", help="count questions in the bank").set_defaults(fn=cmd_check)

    args = p.parse_args(argv)
    if not args.cmd:
        return cmd_open(args)
    return args.fn(args)
