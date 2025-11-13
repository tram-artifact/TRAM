from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic

# Imports End


class DefaultRankingSelector:

    # Class Fields Begin
    __tournamentGraph: "DirectedGraph" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, tournamentGraph: Generic[TypeVar("P"), TypeVar("GameResult")]
    ) -> None:
        pass

    def wherePlayersAreRankedIn(
        self, playersRank: Generic[TypeVar("P")]
    ) -> "KFactorBuilder":
        pass

    # Class Methods End
