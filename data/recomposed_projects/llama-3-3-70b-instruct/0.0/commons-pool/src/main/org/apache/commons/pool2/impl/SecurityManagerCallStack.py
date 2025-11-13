from __future__ import annotations

# Imports Begin
from typing import List
import weakref
from typing import Iterable, TypeVar, Generic
from weakref import ref
import weakref
from typing import List, TypeVar
from typing import Type, TypeVar, Any
import time

# Imports End


class SecurityManagerCallStack:

    # Class Fields Begin
    __snapshot: "Snapshot" = None
    # Class Fields End

    # Class Methods Begin
    def clear(self) -> None:
        pass

    # Class Methods End


class PrivateSecurityManager:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __getCallStack(self) -> List[weakref.ref[type]]:
        pass

    # Class Methods End


class Snapshot:

    # Class Fields Begin
    __timestampMillis: int = None
    __stack: List[weakref.ref[type]] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, stack: List[weakref.ref[type]]) -> None:
        pass

    # Class Methods End
