from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
import copy
import io

# Imports End


class GenericKeyedObjectPoolConfig:

    # Class Fields Begin
    DEFAULT_MAX_TOTAL_PER_KEY: int = None
    DEFAULT_MAX_TOTAL: int = None
    DEFAULT_MIN_IDLE_PER_KEY: int = None
    DEFAULT_MAX_IDLE_PER_KEY: int = None
    __minIdlePerKey: int = None
    __maxIdlePerKey: int = None
    __maxTotalPerKey: int = None
    __maxTotal: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def clone(self) -> Generic[TypeVar("T")]:
        pass

    def getMaxIdlePerKey(self) -> int:
        pass

    def getMaxTotal(self) -> int:
        pass

    def getMaxTotalPerKey(self) -> int:
        pass

    def getMinIdlePerKey(self) -> int:
        pass

    def setMaxIdlePerKey(self, maxIdlePerKey: int) -> None:
        pass

    def setMaxTotal(self, maxTotal: int) -> None:
        pass

    def setMaxTotalPerKey(self, maxTotalPerKey: int) -> None:
        pass

    def setMinIdlePerKey(self, minIdlePerKey: int) -> None:
        pass

    def _toStringAppendFields(self, builder: io.StringIO) -> None:
        pass

    # Class Methods End
