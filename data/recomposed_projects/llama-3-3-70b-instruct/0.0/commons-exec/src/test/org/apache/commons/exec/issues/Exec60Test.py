from __future__ import annotations

# Imports Begin
import unittest
import pytest
import pathlib
from src.test.org.apache.commons.exec.AbstractExecTest import AbstractExecTest

# Imports End


class Exec60Test(AbstractExecTest, unittest.TestCase):

    # Class Fields Begin
    __exec: "Executor" = None
    __pingScript: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    def testExec_60(self) -> None:
        pass

    # Class Methods End
