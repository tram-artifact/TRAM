from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
import traceback

# Imports End


class TestRunner(ABC):

    # Class Fields Begin
    __runner: "MultiThreadedTestRunner" = None
    # Class Fields End

    # Class Methods Begin
    def run(self) -> None:
        pass

    def runTest(self) -> None:
        pass

    def setTestRunner(self, runner: "MultiThreadedTestRunner") -> None:
        pass

    # Class Methods End
