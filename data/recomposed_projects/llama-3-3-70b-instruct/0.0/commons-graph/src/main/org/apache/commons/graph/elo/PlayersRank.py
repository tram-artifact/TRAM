from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar
from typing import Optional
from typing import Callable

# Imports End


class PlayersRank(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getRanking(self, player: object) -> float:
        pass

    def updateRanking(self, player: object, ranking: Optional[float]) -> None:
        pass

    # Class Methods End
