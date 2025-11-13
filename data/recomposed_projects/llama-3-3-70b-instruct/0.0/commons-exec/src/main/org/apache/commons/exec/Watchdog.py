from __future__ import annotations

# Imports Begin
from typing import List
from typing import Callable
import threading
from typing import Union
from datetime import timedelta
from typing import Callable
from threading import Thread

# Imports End


class Watchdog:

    # Class Fields Begin
    __observers: List[TimeoutObserver] = None
    __timeoutMillis: int = None
    __stopped: bool = None
    __threadFactory: Callable[..., threading.Thread] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder() -> "Builder":
        pass

    @staticmethod
    def Watchdog0(timeoutMillis: int) -> "Watchdog":
        pass

    def __init__(
        self, threadFactory: Callable[[Callable], threading.Thread], timeout: timedelta
    ) -> None:
        pass

    def addTimeoutObserver(self, to: "TimeoutObserver") -> None:
        pass

    def _fireTimeoutOccured(self) -> None:
        pass

    def removeTimeoutObserver(self, to: "TimeoutObserver") -> None:
        pass

    def run(self) -> None:
        pass

    def start(self) -> None:
        pass

    def stop(self) -> None:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __threadFactory: Callable[..., threading.Thread] = None
    __timeout: timedelta = None
    # Class Fields End

    # Class Methods Begin
    def get(self) -> "Watchdog":
        pass

    def setThreadFactory(
        self, threadFactory: Callable[[Callable], Thread]
    ) -> "Builder":
        pass

    def setTimeout(self, timeout: timedelta) -> "Builder":
        pass

    # Class Methods End
