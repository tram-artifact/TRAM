from __future__ import annotations

# Imports Begin
from datetime import timedelta
import subprocess
import threading
from typing import Callable
import threading
from typing import Union
from typing import Callable
from threading import Thread
from src.main.org.apache.commons.exec.TimeoutObserver import TimeoutObserver

# Imports End


class ExecuteWatchdog(TimeoutObserver):

    # Class Fields Begin
    INFINITE_TIMEOUT_DURATION: timedelta = None
    __process: subprocess.Popen = None
    __hasWatchdog: bool = None
    __watch: bool = None
    __caught: "Exception" = None
    __killedProcess: bool = None
    __watchdog: "Watchdog" = None
    __processStarted: threading.Event = None
    __threadFactory: Callable[..., threading.Thread] = None
    INFINITE_TIMEOUT: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder() -> "Builder":
        pass

    @staticmethod
    def ExecuteWatchdog0(timeoutMillis: int) -> "ExecuteWatchdog":
        pass

    def __init__(
        self, threadFactory: Callable[[callable], threading.Thread], timeout: timedelta
    ) -> None:
        pass

    def checkException(self) -> None:
        pass

    def _cleanUp(self) -> None:
        pass

    def destroyProcess(self) -> None:
        pass

    def __ensureStarted(self) -> None:
        pass

    def failedToStart(self, e: "Exception") -> None:
        pass

    def isWatching(self) -> bool:
        pass

    def killedProcess(self) -> bool:
        pass

    def setProcessNotStarted(self) -> None:
        pass

    def start(self, processToMonitor: subprocess.Popen) -> None:
        pass

    def stop(self) -> None:
        pass

    def timeoutOccured(self, w: "Watchdog") -> None:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __threadFactory: Callable[..., threading.Thread] = None
    __timeout: timedelta = None
    # Class Fields End

    # Class Methods Begin
    def get(self) -> "ExecuteWatchdog":
        pass

    def setThreadFactory(
        self, threadFactory: Callable[[Callable], Thread]
    ) -> "Builder":
        pass

    def setTimeout(self, timeout: timedelta) -> "Builder":
        pass

    # Class Methods End
