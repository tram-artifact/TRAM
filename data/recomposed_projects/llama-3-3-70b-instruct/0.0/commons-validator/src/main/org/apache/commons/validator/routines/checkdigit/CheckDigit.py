from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union

# Imports End


class CheckDigit(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def calculate(self, code: str) -> str:
        pass

    def isValid(self, code: str) -> bool:
        pass

    # Class Methods End
