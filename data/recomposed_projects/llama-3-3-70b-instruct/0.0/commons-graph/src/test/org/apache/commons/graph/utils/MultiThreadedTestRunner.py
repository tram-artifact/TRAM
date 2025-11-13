from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import threading

# Imports End


class MultiThreadedTestRunner:

    # Class Fields Begin
    __th: List[threading.Thread] = None
    maxWait: int = None
    __exceptions: List[Exception] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, runnables: List["TestRunner"]) -> None:
        pass

    def addException(self, e: BaseException) -> None:
        pass

    def runRunnables(self) -> None:
        pass

    # Class Methods End
