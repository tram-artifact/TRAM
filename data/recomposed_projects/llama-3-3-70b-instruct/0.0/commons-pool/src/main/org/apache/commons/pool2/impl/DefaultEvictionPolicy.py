from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic

# Imports End


class DefaultEvictionPolicy:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def evict(
        self, config: "EvictionConfig", underTest: "PooledObject", idleCount: int
    ) -> bool:
        pass

    # Class Methods End
