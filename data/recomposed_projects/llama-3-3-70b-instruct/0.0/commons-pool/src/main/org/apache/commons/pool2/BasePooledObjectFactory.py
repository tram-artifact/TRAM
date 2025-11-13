from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from src.main.org.apache.commons.pool2.BaseObject import BaseObject

# Imports End


class BasePooledObjectFactory(BaseObject, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, p: "PooledObject") -> None:
        pass

    def create(self) -> Any:
        pass

    def destroyObject0(self, p: "PooledObject") -> None:
        pass

    def makeObject(self) -> "PooledObject":
        pass

    def passivateObject(self, p: "PooledObject") -> None:
        pass

    def validateObject(self, p: "PooledObject") -> bool:
        pass

    def wrap(self, obj: Any) -> "PooledObject":
        pass

    # Class Methods End
