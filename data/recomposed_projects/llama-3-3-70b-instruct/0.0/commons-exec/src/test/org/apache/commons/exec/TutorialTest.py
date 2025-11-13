from __future__ import annotations

# Imports Begin
import unittest
import pytest
import pathlib
from datetime import timedelta
from typing import Dict
from src.main.org.apache.commons.exec.DefaultExecuteResultHandler import (
    DefaultExecuteResultHandler,
)

# Imports End


class TutorialTest(unittest.TestCase):

    # Class Fields Begin
    __testDir: pathlib.Path = None
    __acroRd32Script: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    def print_(
        self, file: pathlib.Path, printJobTimeout: timedelta, printInBackground: bool
    ) -> "PrintResultHandler":
        pass

    def testTutorialExample_test0_decomposed(self) -> None:
        pass

    def testTutorialExample_test1_decomposed(self) -> None:
        pass

    def testTutorialExample_test2_decomposed(self) -> None:
        pass

    # Class Methods End


class PrintResultHandler(DefaultExecuteResultHandler):

    # Class Fields Begin
    __watchdog: "ExecuteWatchdog" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, constructorId: int, exitValue: int, watchdog: "ExecuteWatchdog"
    ) -> None:
        pass

    def onProcessComplete(self, exitValue: int) -> None:
        pass

    def onProcessFailed(self, e: "ExecuteException") -> None:
        pass

    # Class Methods End
