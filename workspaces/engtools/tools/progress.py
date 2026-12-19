"""Show the latest build stage even when Excel is waiting for a modal dialog."""
import os
import sys
import threading
import time
from contextlib import contextmanager
from pathlib import Path


def status(message):
    line = time.strftime('[%H:%M:%S] ') + message
    print(line, flush=True)
    # The CMD file redirects stdout/stderr to the build log.
    if os.name == 'nt' and not sys.stdout.isatty():
        try:
            with open('CONOUT$', 'w', encoding='utf-8') as console:
                print(line, file=console, flush=True)
        except OSError:
            pass  # No interactive console in CI. The log still has the line.


@contextmanager
def follow(trace: Path, notify=status, interval=0.4, warn_after=30):
    """Read only fixed diagnostic codes. Never use Excel objects on the watcher thread."""
    stop = threading.Event()
    last = 0
    start = time.monotonic()

    def poll():
        nonlocal last, start
        try:
            lines = trace.read_text(encoding='utf-8-sig').splitlines()
        except (OSError, UnicodeError):
            return
        for line in lines[last:]:
            if line.isascii() and len(line) < 70 and line.replace('-', '').isalnum():
                notify('Excel VBA / ' + line)
            start = time.monotonic()
        last = max(last, len(lines))
        if time.monotonic() - start >= warn_after:
            notify('Still waiting for Excel. Check Alt+Tab for a dialog. Keep the build window open.')
            start = time.monotonic()

    def worker():
        while not stop.wait(interval):
            poll()

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    try:
        yield
    finally:
        stop.set()
        thread.join()
        poll()
