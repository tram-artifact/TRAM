from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
from typing import Any

# Imports End


class MethodCallPoolableObjectFactory:

    # Class Fields Begin
    __methodCalls: List["MethodCall"] = None
    __count: int = None
    __valid: bool = None
    __makeObjectFail: bool = None
    __activateObjectFail: bool = None
    __validateObjectFail: bool = None
    __passivateObjectFail: bool = None
    __destroyObjectFail: bool = None
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, obj: Any) -> None:
        pass

    def destroyObject(self, obj: Any) -> None:
        pass

    def getCurrentCount(self) -> int:
        pass

    def getMethodCalls(self) -> List["MethodCall"]:
        pass

    def isActivateObjectFail(self) -> bool:
        pass

    def isDestroyObjectFail(self) -> bool:
        pass

    def isMakeObjectFail(self) -> bool:
        pass

    def isPassivateObjectFail(self) -> bool:
        pass

    def isValid(self) -> bool:
        pass

    def isValidateObjectFail(self) -> bool:
        pass

    def passivateObject(self, obj: Any) -> None:
        pass

    def reset(self) -> None:
        pass

    def setActivateObjectFail(self, activateObjectFail: bool) -> None:
        pass

    def setCurrentCount(self, count: int) -> None:
        pass

    def setDestroyObjectFail(self, destroyObjectFail: bool) -> None:
        pass

    def setMakeObjectFail(self, makeObjectFail: bool) -> None:
        pass

    def setPassivateObjectFail(self, passivateObjectFail: bool) -> None:
        pass

    def setValid(self, valid: bool) -> None:
        pass

    def setValidateObjectFail(self, validateObjectFail: bool) -> None:
        pass

    def validateObject(self, obj: Any) -> bool:
        pass

    # Class Methods End
