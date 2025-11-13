from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class KFactorBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def withDefaultKFactor(self) -> None:
        pass

    def withKFactor(self, kFactor: int) -> None:
        pass

    # Class Methods End
