from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Union
import threading

# Imports End


class PoolTest:

    # Class Fields Begin
    __COMMONS_POOL_EVICTIONS_TIMER_THREAD_NAME: str = None
    __EVICTION_PERIOD_IN_MILLIS: int = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End


class Foo:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    # Class Methods End

    pass


class PooledFooFactory:

    # Class Fields Begin
    __VALIDATION_WAIT_IN_MILLIS: int = None
    # Class Fields End

    # Class Methods Begin
    def activateObject(self, pooledObject: "PooledObject") -> None:
        pass

    def destroyObject(self, pooledObject: "PooledObject") -> None:
        pass

    def passivateObject(self, pooledObject: "PooledObject") -> None:
        pass

    def validateObject(self, pooledObject: "PooledObject") -> bool:
        pass

    # Class Methods End
