from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import TypeVar, Generic

# Imports End


class KeyedPooledObjectFactory(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def destroyObject0(self, key: Any, p: "PooledObject") -> None:
        pass

    def destroyObject1(
        self, key: Any, p: "PooledObject", destroyMode: "DestroyMode"
    ) -> None:
        pass

    def makeObject(self, key: Any) -> "PooledObject":
        pass

    def passivateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def validateObject(self, key: Any, p: "PooledObject") -> bool:
        pass

    # Class Methods End
