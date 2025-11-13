from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic, Collection, Any

# Imports End


class Monoid(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def append(self, e1: Any, e2: Any) -> Any:
        pass

    def identity(self) -> Any:
        pass

    def inverse(self, element: Any) -> Any:
        pass

    # Class Methods End
