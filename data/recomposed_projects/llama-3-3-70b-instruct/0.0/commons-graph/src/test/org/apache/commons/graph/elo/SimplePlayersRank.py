from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Dict
from typing import Optional

# Imports End


class SimplePlayersRank:

    # Class Fields Begin
    __ranks: Dict[str, float] = None
    # Class Fields End

    # Class Methods Begin
    def getRanking(self, player: str) -> Optional[float]:
        pass

    def toString(self) -> str:
        pass

    def updateRanking(self, player: str, ranking: float) -> None:
        pass

    # Class Methods End
