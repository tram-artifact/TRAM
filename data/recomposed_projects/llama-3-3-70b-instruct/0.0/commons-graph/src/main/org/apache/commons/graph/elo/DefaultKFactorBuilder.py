from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
import math

# Imports End


class DefaultKFactorBuilder:

    # Class Fields Begin
    __DEFAULT_POW_BASE: float = None
    __DEFAULT_DIVISOR: float = None
    __DEFAULT_K_FACTOR: int = None
    __tournamentGraph: "DirectedGraph" = None
    __playerRanking: Generic[TypeVar("P")] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __calculateEFactor(qA: float, qB: float) -> float:
        pass

    def __init__(
        self, tournamentGraph: "DirectedGraph", playerRanking: "PlayersRank"
    ) -> None:
        pass

    def __calculateQFactor(self, player: object) -> float:
        pass

    def __evaluateMatch(
        self, playerA: object, gameResult: "GameResult", playerB: object, kFactor: int
    ) -> bool:
        pass

    def __updateRanking(
        self, player: object, kFactor: float, sFactor: float, eFactor: float
    ) -> None:
        pass

    def withDefaultKFactor(self) -> None:
        pass

    def withKFactor(self, kFactor: int) -> None:
        pass

    # Class Methods End
