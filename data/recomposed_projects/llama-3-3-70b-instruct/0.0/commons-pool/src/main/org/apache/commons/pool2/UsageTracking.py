from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any

# Imports End


class UsageTracking(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def use(self, pooledObject: Any) -> None:
        pass

    # Class Methods End
