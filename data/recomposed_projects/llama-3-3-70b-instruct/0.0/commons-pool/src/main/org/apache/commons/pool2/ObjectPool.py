from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any

# Imports End


class ObjectPool(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def addObject(self) -> None:
        pass

    def addObjects(self, count: int) -> None:
        pass

    def borrowObject(self) -> Any:
        pass

    def clear(self) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive(self) -> int:
        pass

    def getNumIdle(self) -> int:
        pass

    def invalidateObject0(self, obj: Any) -> None:
        pass

    def invalidateObject1(self, obj: Any, destroyMode: "DestroyMode") -> None:
        pass

    def returnObject(self, obj: Any) -> None:
        pass

    # Class Methods End
