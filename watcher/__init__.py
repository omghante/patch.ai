"""
Patch.ai — Watcher Module

Provides real-time log file stream watching, diff tracking, and incident graph updates.
"""

from watcher.watcher import TelemetryWatcher
from watcher.diff_tracker import DiffTracker
from watcher.updater import GraphUpdater

__all__ = ["TelemetryWatcher", "DiffTracker", "GraphUpdater"]
