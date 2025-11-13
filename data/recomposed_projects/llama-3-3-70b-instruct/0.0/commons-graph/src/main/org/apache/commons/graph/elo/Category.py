from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Optional

# Imports End


class Category(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getMaximum(self) -> float:
        pass

    def getMinimum(self) -> float:
        pass

    # Class Methods End
