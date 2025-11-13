from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class RankingSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def wherePlayersAreRankedIn(
        self, playersRank: Generic[TypeVar("P")]
    ) -> "KFactorBuilder":
        pass

    # Class Methods End
