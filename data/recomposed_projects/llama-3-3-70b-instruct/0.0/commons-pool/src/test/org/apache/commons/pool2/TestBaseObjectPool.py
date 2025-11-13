from __future__ import annotations

# Imports Begin
import unittest
import pytest
from queue import Queue
from typing import Callable, TypeVar
from typing import TypeVar, Generic
from functools import partial
from src.test.org.apache.commons.pool2.TestObjectPool import TestObjectPool

# Imports End


class TestBaseObjectPool(TestObjectPool, unittest.TestCase):

    # Class Fields Begin
    __pool: Queue[str] = None
    # Class Fields End

    # Class Methods Begin
    def _getNthObject(self, n: int) -> object:
        pass

    def _isFifo(self) -> bool:
        pass

    def _isLifo(self) -> bool:
        pass

    def _makeEmptyPool0(self, minCapacity: int) -> Queue[str]:
        pass

    def _makeEmptyPool(self, factory: Callable[[], object]) -> Queue[object]:
        pass

    def _makeEmptyPool1(self, factory: Callable[[], object]) -> "ObjectPool":
        pass

    def testBaseAddObject_test0_decomposed(self) -> None:
        pass

    def testBaseAddObject_test1_decomposed(self) -> None:
        pass

    def testBaseBorrow_test0_decomposed(self) -> None:
        pass

    def testBaseBorrow_test1_decomposed(self) -> None:
        pass

    def testBaseBorrow_test2_decomposed(self) -> None:
        pass

    def testBaseBorrow_test3_decomposed(self) -> None:
        pass

    def testBaseBorrow_test4_decomposed(self) -> None:
        pass

    def testBaseBorrow_test5_decomposed(self) -> None:
        pass

    def testBaseBorrow_test6_decomposed(self) -> None:
        pass

    def testBaseBorrow_test7_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test0_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test1_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test2_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test3_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test4_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test5_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test6_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test7_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test8_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test9_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test10_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test11_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test12_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test13_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test14_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test15_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test16_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test17_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test18_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test19_decomposed(self) -> None:
        pass

    def testBaseBorrowReturn_test20_decomposed(self) -> None:
        pass

    def testBaseClear_test0_decomposed(self) -> None:
        pass

    def testBaseClear_test1_decomposed(self) -> None:
        pass

    def testBaseClear_test2_decomposed(self) -> None:
        pass

    def testBaseClear_test3_decomposed(self) -> None:
        pass

    def testBaseClear_test4_decomposed(self) -> None:
        pass

    def testBaseClear_test5_decomposed(self) -> None:
        pass

    def testBaseClear_test6_decomposed(self) -> None:
        pass

    def testBaseClear_test7_decomposed(self) -> None:
        pass

    def testBaseClear_test8_decomposed(self) -> None:
        pass

    def testBaseClear_test9_decomposed(self) -> None:
        pass

    def testBaseClear_test10_decomposed(self) -> None:
        pass

    def testBaseClear_test11_decomposed(self) -> None:
        pass

    def testBaseClear_test12_decomposed(self) -> None:
        pass

    def testBaseClear_test13_decomposed(self) -> None:
        pass

    def testBaseClear_test14_decomposed(self) -> None:
        pass

    def testBaseClosePool_test0_decomposed(self) -> None:
        pass

    def testBaseClosePool_test1_decomposed(self) -> None:
        pass

    def testBaseClosePool_test2_decomposed(self) -> None:
        pass

    def testBaseClosePool_test3_decomposed(self) -> None:
        pass

    def testBaseClosePool_test4_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test0_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test1_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test2_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test3_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test4_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test5_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test6_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test7_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test8_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test9_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test10_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test11_decomposed(self) -> None:
        pass

    def testBaseInvalidateObject_test12_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test0_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test1_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test2_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test3_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test4_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test5_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test6_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test7_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test8_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test9_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test10_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test11_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test12_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test13_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test14_decomposed(self) -> None:
        pass

    def testBaseNumActiveNumIdle_test15_decomposed(self) -> None:
        pass

    def testClose_test0_decomposed(self) -> None:
        pass

    def testClose_test1_decomposed(self) -> None:
        pass

    def testUnsupportedOperations_test0_decomposed(self) -> None:
        pass

    def testUnsupportedOperations_test1_decomposed(self) -> None:
        pass

    # Class Methods End


class TestObjectPool:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def borrowObject(self) -> object:
        pass

    def invalidateObject0(self, obj: object) -> None:
        pass

    def returnObject(self, obj: object) -> None:
        pass

    # Class Methods End
