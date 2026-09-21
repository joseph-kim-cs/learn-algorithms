# Learn Algorithms

Five algorithm questions a day, delivered as a notification at 9:30 am. Every question ends with an explanation, whether you got it right or not.

**Zero dependencies.** Just Python 3.8+ (standard library only). Works on macOS, Windows and Linux.

## What you get each day

Five questions, mixed from four types:

| Type | What it is |
|---|---|
| **Multiple choice** | Concepts: BFS vs DFS, when Dijkstra fails, stable sorts, DP vs greedy... |
| **Big-O** | Read a snippet (or a recurrence) and pick its complexity |
| **Flash cards** | The LeetCode 75-style patterns: two pointers, sliding window, monotonic stack, backtracking... |
| **Fill in the blanks** | Real Python solutions with blanks to type in (binary search, Kadane, Dijkstra, Union-Find, ...) |

Missed questions come back (up to 2 a day) on a spaced-repetition schedule (Leitner boxes: 1, 3, 7, 14, 30 days); questions you get right return less and less often. You'll see unseen questions before repeats. Your streak and weakest topics are shown after each session.

## Setup (any laptop)

```bash
git clone https://github.com/joseph-kim-cs/learn-algorithms
cd learn-algorithms
python3 learn.py install          # schedules the daily 9:30 notification
python3 learn.py notify --force   # try it right now
```

On Windows use `py learn.py ...` (or `python learn.py ...`) instead of `python3`.

Change the time with `python3 learn.py install --time 08:45`. Remove it with `python3 learn.py uninstall`.

> **Keep the folder where it is.** The scheduler points at this folder. If you move it, run `install` again.

### How the notification works

At 9:30 the OS scheduler runs `learn.py notify`, which starts a tiny local web server (only reachable from your own machine), shows a native notification, and opens today's quiz in your browser. The server shuts itself down after 2 hours of inactivity.

| OS | Scheduler | Notification |
|---|---|---|
| macOS | launchd LaunchAgent (runs when the Mac wakes if it was asleep at 9:30) | `osascript` (or `terminal-notifier` if installed, which makes the click open the quiz) |
| Windows | Task Scheduler (`StartWhenAvailable`) | PowerShell toast; click opens the quiz |
| Linux | user crontab | `notify-send` |

**Tested on:** macOS (end to end, including launchd). The Windows and Linux code paths are written against those platforms' documented APIs but have not been run on real machines yet, so if `install` or the notification misbehaves there, please open an issue or tell Claude which error you got.

If a notification can't be shown, the quiz opens in your browser instead, so it never fails silently.

**macOS note:** the notification appears as coming from *Script Editor*. If you don't see it, open System Settings > Notifications > Script Editor and allow notifications. The browser tab still opens either way.

### Commands

```
python3 learn.py                 # open today's quiz in the browser
python3 learn.py notify --force  # send the notification now
python3 learn.py status          # schedule, server and progress summary
python3 learn.py stats           # streak, accuracy, weakest topics
python3 learn.py config          # show settings (time, port, auto_open, idle_minutes)
python3 learn.py config auto_open false   # notification only; don't auto-open the browser
python3 learn.py install --time 08:45     # change the time
python3 learn.py uninstall
python3 learn.py serve           # run the server in the foreground
python3 learn.py check           # count questions in the bank
```

Keyboard shortcuts in the quiz: `1`-`4` to answer, `Space` to reveal a flash card (`1` = knew it, `2` = missed it), `Enter` to continue.

## Progress and syncing between laptops

Progress lives in `~/.learn-algorithms/` (`progress.json`, `daily.json`, `config.json`), per machine, and is not committed to git. To share one streak across laptops, point both at a synced folder (Dropbox, OneDrive, iCloud...):

```bash
export LEARN_ALGOS_HOME="$HOME/Dropbox/learn-algorithms-progress"
```

(Set it in the shell where you run `install`: it's baked into the scheduled job on macOS/Linux. On Windows, set it as a user environment variable instead.)

## Adding questions

The bank is plain Python in [`learnalgos/bank/`](learnalgos/bank): `mcq.py`, `bigo.py`, `flashcards.py`, `fill.py`. Append to the `QUESTIONS` list. Fill-in questions carry a `test` snippet that the suite runs against the completed code, so a wrong answer key can't slip in:

```bash
python3 -m unittest discover -s tests
```

## Layout

```
learn.py               entry point
learnalgos/
  cli.py               commands
  quiz.py              daily selection, spaced repetition, streaks
  server.py            local web server + JSON API
  notify.py            native notifications
  schedule.py          launchd / Task Scheduler / cron
  bank/                the questions
web/                   the quiz UI (vanilla HTML/CSS/JS)
tests/                 bank validation (runs every fill-in solution), quiz logic, server
```
