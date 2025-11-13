from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import TypeVar, Protocol, Generic
from typing import List, Any
import io
from typing import TypeVar, Generic
import threading

# Imports End


class TestSynchronizedPooledObjectFactory:

    # Class Fields Begin
    __writeLock: object = None
    __factory: Protocol = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, factory: Protocol) -> None:
        pass

    def activateObject(self, p: "PooledObject") -> None:
        pass

    def destroyObject0(self, p: "PooledObject") -> None:
        pass

    def makeObject(self) -> "PooledObject":
        pass

    def passivateObject(self, p: "PooledObject") -> None:
        pass

    def toString(self) -> str:
        pass

    def validateObject(self, p: "PooledObject") -> bool:
        pass

    # Class Methods End
