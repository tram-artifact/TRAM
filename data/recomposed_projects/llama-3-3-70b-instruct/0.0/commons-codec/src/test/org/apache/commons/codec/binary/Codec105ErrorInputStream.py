from __future__ import annotations

# Imports Begin
import unittest
import pytest
import io

# Imports End


class Codec105ErrorInputStream:

    # Class Fields Begin
    __EOF: int = None
    countdown: int = None
    # Class Fields End

    # Class Methods Begin
    def read(self) -> int:
        pass

    def read0(self) -> int:
        pass

    def read1(self, b: int, pos: int, len_: int) -> int:
        pass

    # Class Methods End
