from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import List, Any
from typing import Iterator, TypeVar

# Imports End


class KeyedObjectPool(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def addObject(self, key: Any) -> None:
        pass

    def addObjects0(self, keys: list, count: int) -> None:
        pass

    def addObjects1(self, key: Any, count: int) -> None:
        pass

    def borrowObject(self, key: Any) -> Any:
        pass

    def clear0(self) -> None:
        pass

    def clear1(self, key: Any) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive0(self) -> int:
        pass

    def getNumActive1(self, key: Any) -> int:
        pass

    def getNumIdle0(self) -> int:
        pass

    def getNumIdle1(self, key: Any) -> int:
        pass

    def invalidateObject0(self, key: Any, obj: Any) -> None:
        pass

    def invalidateObject1(self, key: Any, obj: Any, destroyMode: "DestroyMode") -> None:
        pass

    def returnObject(self, key: Any, obj: Any) -> None:
        pass

    # Class Methods End
