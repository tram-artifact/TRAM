from __future__ import annotations

# Imports Begin
import weakref
from typing import TypeVar, Any
import io

# Imports End


class PooledSoftReference:

    # Class Fields Begin
    __reference: weakref.ref = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, reference: weakref.ref) -> None:
        pass

    def getObject(self) -> Any:
        pass

    def getReference(self) -> weakref.ref:
        pass

    def setReference(self, reference: weakref.ref) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
