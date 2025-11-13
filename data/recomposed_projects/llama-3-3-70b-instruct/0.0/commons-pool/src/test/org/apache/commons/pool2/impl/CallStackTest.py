from __future__ import annotations

# Imports Begin
import unittest
import pytest
from io import StringIO

# Imports End


class CallStackTest:

    # Class Fields Begin
    __writer: StringIO = None
    # Class Fields End

    # Class Methods Begin
    def testPrintClearedStackTraceIsNoOp(self, stack: "CallStack") -> None:
        pass

    def testPrintFilledStackTrace(self, stack: "CallStack") -> None:
        pass

    # Class Methods End
