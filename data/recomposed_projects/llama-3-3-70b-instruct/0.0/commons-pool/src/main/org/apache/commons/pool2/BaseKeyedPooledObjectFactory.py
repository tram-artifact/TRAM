from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Any
from src.main.org.apache.commons.pool2.BaseObject import BaseObject

# Imports End


class BaseKeyedPooledObjectFactory(BaseObject, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def create(self, key: Any) -> Any:
        pass

    def destroyObject0(self, key: Any, p: "PooledObject") -> None:
        pass

    def makeObject(self, key: Any) -> "PooledObject":
        pass

    def passivateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def validateObject(self, key: Any, p: "PooledObject") -> bool:
        pass

    def wrap(self, value: Any) -> "PooledObject":
        pass

    # Class Methods End
