"""Install/remove the weekday (Mon-Fri) job using each OS's native scheduler.

macOS   launchd LaunchAgent  (runs on wake if the Mac was asleep at the scheduled time)
Windows Task Scheduler       (StartWhenAvailable, best effort)
Linux   user crontab
"""
import os
import platform
import plistlib
import shlex
import subprocess
import sys
from pathlib import Path

from . import config

LABEL = "com.learn-algorithms.daily"
WIN_TASK = "LearnAlgorithmsDaily"
CRON_MARK = "# learn-algorithms"


def parse_time(s):
    try:
        h, m = s.split(":")
        h, m = int(h), int(m)
        assert 0 <= h < 24 and 0 <= m < 60
        return h, m
    except (ValueError, AssertionError):
        raise SystemExit("Time must look like HH:MM in 24h, e.g. 09:30")


def _script():
    return str(config.ROOT / "learn.py")


def _mac_plist():
    return Path.home() / "Library" / "LaunchAgents" / (LABEL + ".plist")


def _env(base):
    """launchd/cron don't inherit your shell, so carry a custom progress folder along."""
    if os.environ.get("LEARN_ALGOS_HOME"):
        base["LEARN_ALGOS_HOME"] = os.environ["LEARN_ALGOS_HOME"]
    return base


def _run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def install(hhmm):
    h, m = parse_time(hhmm)
    system = platform.system()
    if system == "Darwin":
        plist = {
            "Label": LABEL,
            "ProgramArguments": [sys.executable, _script(), "notify"],
            "WorkingDirectory": str(config.ROOT),
            "StartCalendarInterval": [{"Weekday": day, "Hour": h, "Minute": m} for day in range(1, 6)],
            "EnvironmentVariables": _env({"PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin"}),
            "StandardOutPath": str(config.data_dir() / "notify.log"),
            "StandardErrorPath": str(config.data_dir() / "notify.log"),
        }
        path = _mac_plist()
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wb") as f:
            plistlib.dump(plist, f)
        target = "gui/%d" % os.getuid()
        _run(["launchctl", "bootout", "%s/%s" % (target, LABEL)])  # ok if not loaded yet
        r = _run(["launchctl", "bootstrap", target, str(path)])
        if r.returncode != 0:
            raise SystemExit("launchctl failed: " + (r.stderr or r.stdout).strip())
        return "LaunchAgent installed: %s" % path
    if system == "Windows":
        exe = sys.executable
        pyw = os.path.join(os.path.dirname(exe), "pythonw.exe")
        if os.path.exists(pyw):
            exe = pyw
        tr = '"%s" "%s" notify' % (exe, _script())
        r = _run(["schtasks", "/Create", "/F", "/SC", "WEEKLY", "/D", "MON,TUE,WED,THU,FRI", "/ST", "%02d:%02d" % (h, m),
                  "/TN", WIN_TASK, "/TR", tr])
        if r.returncode != 0:
            raise SystemExit("schtasks failed: " + (r.stderr or r.stdout).strip())
        _run(["powershell", "-NoProfile", "-Command",
              "$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries "
              "-DontStopIfGoingOnBatteries; Set-ScheduledTask -TaskName '%s' -Settings $s" % WIN_TASK])
        return "Scheduled task '%s' created." % WIN_TASK
    # Linux / other unix: user crontab
    existing = _run(["crontab", "-l"])
    lines = existing.stdout.splitlines() if existing.returncode == 0 else []
    lines = [l for l in lines if CRON_MARK not in l]
    extra = "".join("%s=%s " % (k, shlex.quote(v)) for k, v in _env({}).items())
    lines.append("%d %d * * 1-5 DISPLAY=:0 DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/%d/bus %s%s %s notify %s"
                 % (m, h, os.getuid(), extra, shlex.quote(sys.executable), shlex.quote(_script()), CRON_MARK))
    r = subprocess.run(["crontab", "-"], input="\n".join(lines) + "\n", text=True, capture_output=True)
    if r.returncode != 0:
        raise SystemExit("crontab failed: " + r.stderr.strip())
    return "Cron entry added."


def uninstall():
    system = platform.system()
    if system == "Darwin":
        _run(["launchctl", "bootout", "gui/%d/%s" % (os.getuid(), LABEL)])
        p = _mac_plist()
        if p.exists():
            p.unlink()
        return "LaunchAgent removed."
    if system == "Windows":
        _run(["schtasks", "/Delete", "/F", "/TN", WIN_TASK])
        return "Scheduled task removed."
    existing = _run(["crontab", "-l"])
    if existing.returncode == 0:
        lines = [l for l in existing.stdout.splitlines() if CRON_MARK not in l]
        subprocess.run(["crontab", "-"], input="\n".join(lines) + "\n", text=True, capture_output=True)
    return "Cron entry removed."


def status():
    system = platform.system()
    if system == "Darwin":
        if not _mac_plist().exists():
            return "Not installed."
        r = _run(["launchctl", "print", "gui/%d/%s" % (os.getuid(), LABEL)])
        return "Installed and loaded." if r.returncode == 0 else "Plist exists but is not loaded (run install)."
    if system == "Windows":
        r = _run(["schtasks", "/Query", "/TN", WIN_TASK])
        return "Installed." if r.returncode == 0 else "Not installed."
    existing = _run(["crontab", "-l"])
    return "Installed." if CRON_MARK in existing.stdout else "Not installed."
