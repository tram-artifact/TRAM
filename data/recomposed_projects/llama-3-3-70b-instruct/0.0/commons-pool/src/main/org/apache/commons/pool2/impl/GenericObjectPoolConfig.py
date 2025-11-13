from __future__ import annotations

# Imports Begin
import copy
import io

# Imports End


class GenericObjectPoolConfig:

    # Class Fields Begin
    DEFAULT_MAX_TOTAL: int = None
    DEFAULT_MAX_IDLE: int = None
    DEFAULT_MIN_IDLE: int = None
    __maxTotal: int = None
    __maxIdle: int = None
    __minIdle: int = None
    # Class Fields End

    # Class Methods Begin
    def clone(self) -> "GenericObjectPoolConfig":
        pass

    def getMaxIdle(self) -> int:
        pass

    def getMaxTotal(self) -> int:
        pass

    def getMinIdle(self) -> int:
        pass

    def setMaxIdle(self, maxIdle: int) -> None:
        pass

    def setMaxTotal(self, maxTotal: int) -> None:
        pass

    def setMinIdle(self, minIdle: int) -> None:
        pass

    def _toStringAppendFields(self, builder: io.StringIO) -> None:
        pass

    # Class Methods End
