from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import TypeVar, Any
from functools import partial

# Imports End


class VisitTracker:

    # Class Fields Begin
    __validateCount: int = None
    __activateCount: int = None
    __passivateCount: int = None
    __destroyed: bool = None
    __id: int = None
    __key: Any = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, key: Any, id_: int) -> None:
        pass

    def activate(self) -> None:
        pass

    def destroy(self) -> None:
        pass

    def __fail(self, message: str) -> None:
        pass

    def getActivateCount(self) -> int:
        pass

    def getId(self) -> int:
        pass

    def getKey(self) -> Any:
        pass

    def getPassivateCount(self) -> int:
        pass

    def getValidateCount(self) -> int:
        pass

    def isDestroyed(self) -> bool:
        pass

    def passivate(self) -> None:
        pass

    def reset(self) -> None:
        pass

    def toString(self) -> str:
        pass

    def validate(self) -> bool:
        pass

    # Class Methods End
