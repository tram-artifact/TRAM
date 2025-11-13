from __future__ import annotations

# Imports Begin
from threading import Thread
from typing import Callable
import threading

# Imports End


class ThreadUtil:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def newThread(
        threadFactory: Callable[[Callable], Thread],
        runnable: Callable[[], None],
        prefix: str,
        daemon: bool,
    ) -> threading.Thread:
        pass

    # Class Methods End
