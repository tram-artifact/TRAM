from __future__ import annotations

# Imports Begin
from weakref import WeakValueDictionary, ref
from typing import Dict
from typing import Protocol
from datetime import timedelta
import threading
from typing import Any
from typing import Tuple
from weakref import WeakValueDictionary, ref
import weakref
from typing import Callable
import io

# Imports End


class EvictionTimer:

    # Class Fields Begin
    __executor: object = None
    __taskMap: Dict[ref[callable], "WeakRunner"] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def cancel(evictor: Protocol, timeout: timedelta, restarting: bool) -> None:
        pass

    @staticmethod
    def getNumTasks() -> int:
        pass

    @staticmethod
    def __remove(evictor: Any) -> None:
        pass

    def __init__(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class Reaper:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def run(self) -> None:
        pass

    # Class Methods End


class WeakRunner:

    # Class Fields Begin
    __ref: weakref.ref[callable] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, ref: weakref.ReferenceType[Callable[[], None]]) -> None:
        pass

    def run(self) -> None:
        pass

    # Class Methods End
