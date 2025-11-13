from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import TypeVar, Generic

# Imports End


class ToTailBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def to(self, tail: Any) -> "MaxFlowAlgorithmSelector":
        pass

    # Class Methods End
