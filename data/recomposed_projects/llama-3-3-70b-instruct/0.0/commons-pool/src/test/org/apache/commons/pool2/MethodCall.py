from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
from typing import Any
from typing import List, Any
from typing import Union
from typing import Optional, Any
import io

# Imports End


class MethodCall:

    # Class Fields Begin
    __name: str = None
    __params: List[object] = None
    __returned: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        param2: Any,
        params: List[Any],
        param1: Any,
        name: str,
        param: Any,
    ) -> None:
        pass

    @staticmethod
    def MethodCall0(name: str, param1: Any, param2: Any) -> "MethodCall":
        pass

    @staticmethod
    def MethodCall1(name: str, param: Any) -> "MethodCall":
        pass

    @staticmethod
    def MethodCall3(name: str) -> "MethodCall":
        pass

    def equals(self, o: Any) -> bool:
        pass

    def getName(self) -> str:
        pass

    def getParams(self) -> List[Any]:
        pass

    def getReturned(self) -> object:
        pass

    def hashCode(self) -> int:
        pass

    def returned(self, obj: object) -> "MethodCall":
        pass

    def setReturned(self, returned: object) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
