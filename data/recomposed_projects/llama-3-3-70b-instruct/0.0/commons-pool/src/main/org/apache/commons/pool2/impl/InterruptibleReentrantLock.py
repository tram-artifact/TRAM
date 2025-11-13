from __future__ import annotations

# Imports Begin
import threading

# Imports End


class InterruptibleReentrantLock:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, fairness: bool) -> None:
        pass

    def interruptWaiters(self, condition: threading.Condition) -> None:
        pass

    # Class Methods End
