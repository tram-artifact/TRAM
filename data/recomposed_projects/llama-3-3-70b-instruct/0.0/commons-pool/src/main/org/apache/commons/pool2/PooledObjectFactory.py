from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Callable, TypeVar

T = TypeVar("T")
from typing import TypeVar, Generic

# Imports End


class PooledObjectFactory(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, p: "PooledObject") -> Callable[[T], None]:
        pass

    def destroyObject0(self, p: "PooledObject") -> None:
        pass

    def destroyObject1(self, p: "PooledObject", destroyMode: "DestroyMode") -> None:
        pass

    def makeObject(self) -> "PooledObject":
        pass

    def passivateObject(self, p: "PooledObject") -> None:
        pass

    def validateObject(self, p: "PooledObject") -> bool:
        pass

    # Class Methods End
