from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class ExecuteResultHandler(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def onProcessComplete(self, exitValue: int) -> None:
        pass

    def onProcessFailed(self, e: "ExecuteException") -> None:
        pass

    # Class Methods End
