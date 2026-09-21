"""Native desktop notification (macOS, Windows, Linux) and the daily `notify` action."""
import base64
import platform
import shutil
import subprocess
import webbrowser
from xml.sax.saxutils import escape, quoteattr

from . import config, quiz, server

TITLE = "Daily Algorithms"


def _applescript_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def send(title, message, url):
    """Show a notification. Returns True if a notifier ran successfully."""
    system = platform.system()
    try:
        if system == "Darwin":
            tn = shutil.which("terminal-notifier")  # optional: makes the click open the quiz
            if tn:
                cmd = [tn, "-title", title, "-message", message, "-open", url, "-sound", "default"]
            else:
                script = "display notification %s with title %s sound name \"Glass\"" % (
                    _applescript_str(message), _applescript_str(title))
                cmd = ["osascript", "-e", script]
        elif system == "Windows":
            xml = ('<toast activationType="protocol" launch=%s><visual><binding template="ToastGeneric">'
                   "<text>%s</text><text>%s</text></binding></visual></toast>"
                   % (quoteattr(url), escape(title), escape(message)))
            ps = (
                "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null;"
                "[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null;"
                "$x = New-Object Windows.Data.Xml.Dom.XmlDocument;"
                "$x.LoadXml('%s');"
                "$t = [Windows.UI.Notifications.ToastNotification]::new($x);"
                "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("
                "'{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\\WindowsPowerShell\\v1.0\\powershell.exe').Show($t)"
                % xml.replace("'", "''"))
            enc = base64.b64encode(ps.encode("utf-16-le")).decode()
            cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-EncodedCommand", enc]
        else:
            if not shutil.which("notify-send"):
                return False
            cmd = ["notify-send", "-a", "Learn Algorithms", title, message]
        return subprocess.run(cmd, capture_output=True, timeout=20).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def run_notify(force=False, open_browser=None):
    """The 9:30 job: notify once per day, and open the quiz."""
    cfg = config.load_config()
    daily = quiz.get_today()
    if not force and (daily["notified"] or daily["completed"]):
        print("Already notified or completed today; use --force to send anyway.")
        return 0
    url = server.ensure_running(cfg)
    s = quiz.stats()
    msg = "Your %d questions for today are ready." % len(daily["ids"])
    if s["streak"]:
        msg += " Current streak: %d day%s." % (s["streak"], "" if s["streak"] == 1 else "s")
    shown = send(TITLE, msg, url)
    quiz.mark_notified()
    if open_browser is None:
        open_browser = cfg["auto_open"]
    if open_browser or not shown:  # never fail silently: fall back to opening the browser
        webbrowser.open(url)
    print("Notification %s. Quiz at %s" % ("sent" if shown else "not shown (opened browser instead)", url))
    return 0
