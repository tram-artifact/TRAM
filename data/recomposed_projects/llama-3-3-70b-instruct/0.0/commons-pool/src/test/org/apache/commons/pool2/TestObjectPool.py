from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
from typing import Final
from typing import List
from typing import List, Callable
from queue import Queue
from typing import Callable, TypeVar

# Imports End


class TestObjectPool(ABC):

    # Class Fields Begin
    __ZERO: Final[int] = None
    __ONE: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __clear(
        factory: "MethodCallPoolableObjectFactory", expectedMethods: List["MethodCall"]
    ) -> None:
        pass

    @staticmethod
    def removeDestroyObjectCall(calls: List["MethodCall"]) -> None:
        pass

    @staticmethod
    def __reset(
        pool: Queue[object],
        factory: "MethodCallPoolableObjectFactory",
        expectedMethods: List["MethodCall"],
    ) -> None:
        pass

    def _makeEmptyPool(self, factory: Callable[[], object]) -> Queue[object]:
        pass

    # Class Methods End
