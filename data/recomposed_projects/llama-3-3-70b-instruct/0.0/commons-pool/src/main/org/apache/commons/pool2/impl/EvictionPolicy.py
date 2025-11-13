from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class EvictionPolicy(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def evict(
        self, config: "EvictionConfig", underTest: "PooledObject", idleCount: int
    ) -> bool:
        pass

    # Class Methods End
