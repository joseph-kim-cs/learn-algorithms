# Learn Algorithms

One algorithm topic every workday. At 9:30 am, Monday to Friday, a notification opens today's short lesson, followed by three questions that check you understood it. Every question ends with an explanation, whether you got it right or not.

**Zero dependencies to use.** Just Python 3.8+ (standard library only).

## A day

1. **Read the lesson** (a few minutes): the idea, a worked example, Python code, costs, when to recognize it, and common mistakes.
2. **See where it fits**: a concept map of what the topic builds on and leads to, plus its key ideas.
3. **Answer three questions** about that topic: one concept or Big-O, one flash card, one fill-in-the-code (when the topic has each kind). One question you missed on an earlier topic may be added.
4. **Dig deeper** if you want: copy the command into Claude Code (below).

The 26 topics run over about five weeks, in the order of [`lessons/index.md`](lessons/index.md): foundations, core structures, trees and search, graphs, then dynamic programming and beyond. A topic stays current until you finish its questions, so a skipped day never skips a topic. After the last one, it starts over with the topic you studied longest ago. The **Learning path** tab lets you reread any lesson.

## Setup (any laptop)

```bash
git clone https://github.com/joseph-kim-cs/learn-algorithms
cd learn-algorithms
python3 learn.py install          # schedules the Mon-Fri 9:30 notification
python3 learn.py notify --force   # try it right now
```

On Windows use `py learn.py ...` instead of `python3`.

**Already installed an earlier version?** Run `git pull`, then `python3 learn.py install` again to switch from daily to weekdays.

> **Keep the folder where it is.** The scheduler points at this folder. If you move it, run `install` again.

## Understand Anything

The lessons form a linked wiki that the [Understand Anything](https://github.com/Lum1104/Understand-Anything) plugin turns into a knowledge graph (`lessons/.ua/`). The app reads that graph for each lesson's key ideas. The quiz itself does not need the plugin.

**Dig deeper:** open Claude Code on the `lessons/` folder and paste the command shown under the lesson, for example:

```
/understand-anything:understand-explain article:binary-search
```

This needs the plugin installed in Claude Code. Its graph lookup also uses Node; without Node, [`lessons/CLAUDE.md`](lessons/CLAUDE.md) tells Claude to read the lesson file and teach from that.

**After editing lessons**, rebuild the graph from Claude Code:

```
/understand-anything:understand-knowledge lessons
```

## How the notification works

The OS scheduler runs `learn.py notify`, which starts a tiny local web server (only reachable from your own machine), shows a native notification, and opens the lesson in your browser. The server keeps running until you restart or log out, so you can answer whenever you like. If a page says the app isn't running, run `python3 learn.py`.

| OS | Scheduler | Notification |
|---|---|---|
| macOS | launchd LaunchAgent (runs when the Mac wakes if it was asleep at 9:30) | `osascript` (or `terminal-notifier` if installed, which makes the click open the lesson) |
| Windows | Task Scheduler (`StartWhenAvailable`) | PowerShell toast; click opens the lesson |
| Linux | user crontab | `notify-send` |

**Tested on:** macOS. The Windows and Linux code paths follow those platforms' documented APIs but have not been run on real machines.

**macOS note:** the notification appears as coming from *Script Editor*. If you don't see it, open System Settings > Notifications > Script Editor and allow notifications.

## Commands

```
python3 learn.py                          # open today's lesson
python3 learn.py notify --force           # send the notification now
python3 learn.py status                   # schedule, today's topic and progress
python3 learn.py stats                    # streak, accuracy, weakest topics
python3 learn.py config                   # show settings (time, port, auto_open)
python3 learn.py config auto_open false   # notification only; don't open the browser
python3 learn.py install --time 08:45     # change the time
python3 learn.py uninstall
python3 learn.py serve                    # run the server in the foreground
python3 learn.py check                    # count questions and lessons
```

Keyboard shortcuts in the questions: `1`-`4` to answer, `Space` to reveal a flash card (`1` = knew it, `2` = missed it), `Enter` to continue.

## Progress and syncing between laptops

Progress lives in `~/.learn-algorithms/`, per machine, and is not committed to git. Missed questions return on a spaced-repetition schedule (1, 3, 7, 14, 30 days). The streak counts workdays, so weekends don't break it.

To share progress across laptops, point both at a synced folder:

```bash
export LEARN_ALGOS_HOME="$HOME/Dropbox/learn-algorithms-progress"
```

Set it in the shell where you run `install`; it is baked into the scheduled job on macOS/Linux. On Windows, set it as a user environment variable.

## Adding lessons and questions

- Questions are plain Python in [`learnalgos/bank/`](learnalgos/bank).
- A lesson is a markdown file in `lessons/`. Its frontmatter lists the question ids that check it and the lessons it builds on. Add it to `lessons/index.md` to place it in the path.

The tests run every lesson's code and every fill-in answer key, and check that each question belongs to exactly one lesson:

```bash
python3 -m unittest discover -s tests
```

## Layout

```
learn.py               entry point
lessons/               one markdown lesson per topic + index.md (study order)
  .ua/                 Understand Anything knowledge graph
learnalgos/
  lessons.py           loads lessons and the graph
  quiz.py              daily topic and questions, spaced repetition, streak
  server.py            local web server + JSON API
  notify.py            native notifications
  schedule.py          launchd / Task Scheduler / cron
  cli.py               commands
  bank/                the questions
web/                   the browser UI (vanilla HTML/CSS/JS)
tests/
```
