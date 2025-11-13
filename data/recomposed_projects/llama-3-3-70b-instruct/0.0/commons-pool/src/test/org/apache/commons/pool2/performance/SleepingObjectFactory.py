from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Type

# Imports End


class SleepingObjectFactory:

    # Class Fields Begin
    __counter: int = None
    __debug: bool = None
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, obj: Type[int]) -> None:
        pass

    def __debug(self, method: str, obj: object) -> None:
        pass

    def destroyObject(self, obj: Type[int]) -> None:
        pass

    def isDebug(self) -> bool:
        pass

    def passivateObject(self, obj: Type[int]) -> None:
        pass

    def setDebug(self, b: bool) -> None:
        pass

    def validateObject(self, obj: Type["PooledObject"]) -> bool:
        pass

    # Class Methods End
