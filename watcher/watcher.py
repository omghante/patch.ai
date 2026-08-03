"""
Patch.ai — Live Telemetry Log Watcher
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Callable, List
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileModifiedEvent, FileCreatedEvent


class LogFileHandler(FileSystemEventHandler):
    def __init__(self, callback: Callable[[Path], None]):
        self.callback = callback

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith((".log", ".trace", ".json")):
            self.callback(Path(event.src_path))

    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith((".log", ".trace", ".json")):
            self.callback(Path(event.src_path))


class TelemetryWatcher:
    """Monitors log directories for runtime exceptions in real time."""

    def __init__(self, watch_dir: Path | str, callback: Callable[[Path], None]):
        self.watch_dir = Path(watch_dir).resolve()
        self.callback = callback
        self.observer = Observer()

    def start(self):
        handler = LogFileHandler(self.callback)
        self.observer.schedule(handler, str(self.watch_dir), recursive=True)
        self.observer.start()

    def stop(self):
        self.observer.stop()
        self.observer.join()
