from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
import threading
from queue import Queue
from typing import Optional
from collections.abc import Collection
from typing import Union
from typing import List, Any
from typing import TypeVar, Generic, Collection, Any
from functools import partial
from typing import Any
from typing import TypeVar, Generic, Any
from typing import TypeVar, Iterator
from typing import TypeVar, Collection
from typing import TypeVar, Collection, Generic

E = TypeVar("E")
from collections import deque
from threading import Lock
from typing import Iterator, TypeVar
from datetime import timedelta
from typing import TypeVar, Generic
import time
from enum import Enum
import pickle
from typing import Any, List
from typing import TypeVar, List
from typing import TypeVar, Any
from abc import ABC

# Imports End


class LinkedBlockingDeque:

    # Class Fields Begin
    __serialVersionUID: int = None
    __first: Generic[TypeVar("E")] = None
    __last: Generic[TypeVar("E")] = None
    __count: int = None
    __capacity: int = None
    __lock: "InterruptibleReentrantLock" = None
    __notEmpty: threading.Condition = None
    __notFull: threading.Condition = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def LinkedBlockingDeque0() -> "LinkedBlockingDeque":
        pass

    @staticmethod
    def LinkedBlockingDeque1(fairness: bool) -> "LinkedBlockingDeque":
        pass

    @staticmethod
    def LinkedBlockingDeque2(c: Collection) -> "LinkedBlockingDeque":
        pass

    @staticmethod
    def LinkedBlockingDeque3(capacity: int) -> "LinkedBlockingDeque":
        pass

    def __init__(
        self, constructorId: int, capacity: int, fairness: bool, c: list
    ) -> None:
        pass

    def add(self, e: Any) -> bool:
        pass

    def addFirst(self, e: Any) -> None:
        pass

    def addLast(self, e: Any) -> None:
        pass

    def clear(self) -> None:
        pass

    def contains(self, o: Any) -> bool:
        pass

    def descendingIterator(self) -> Iterator[TypeVar("E")]:
        pass

    def drainTo0(self, c: Collection[TypeVar("E")]) -> int:
        pass

    def drainTo1(self, c: Collection[E], maxElements: int) -> int:
        pass

    def element(self) -> Any:
        pass

    def getFirst(self) -> Any:
        pass

    def getLast(self) -> Any:
        pass

    def getTakeQueueLength(self) -> int:
        pass

    def hasTakeWaiters(self) -> bool:
        pass

    def interuptTakeWaiters(self) -> None:
        pass

    def iterator(self) -> Iterator[TypeVar("E")]:
        pass

    def __linkFirst(self, e: Any) -> bool:
        pass

    def __linkLast(self, e: Any) -> bool:
        pass

    def offer(self, e: Any) -> bool:
        pass

    def offer0(self, e: Any) -> bool:
        pass

    def offer1(self, e: Any, timeout: timedelta) -> bool:
        pass

    def offer2(self, e: Any, timeout: int, unit: timedelta) -> bool:
        pass

    def offerFirst(self, e: Any) -> bool:
        pass

    def offerFirst0(self, e: Any) -> bool:
        pass

    def offerFirst1(self, e: Any, timeout: timedelta) -> bool:
        pass

    def offerFirst2(self, e: Any, timeout: int, unit: timedelta) -> bool:
        pass

    def offerLast(self, e: Any) -> bool:
        pass

    def offerLast0(self, e: Any) -> bool:
        pass

    def offerLast1(self, e: Any, timeout: timedelta) -> bool:
        pass

    def offerLast2(self, e: Any, timeout: int, unit: timedelta) -> bool:
        pass

    def peek(self) -> Any:
        pass

    def peekFirst(self) -> Any:
        pass

    def peekLast(self) -> Any:
        pass

    def poll(self) -> Any:
        pass

    def poll0(self) -> Any:
        pass

    def poll1(self, timeout: timedelta) -> Any:
        pass

    def poll2(self, timeout: int, unit: timedelta) -> Any:
        pass

    def pollFirst(self) -> Any:
        pass

    def pollFirst0(self) -> Any:
        pass

    def pollFirst1(self, timeout: timedelta) -> Any:
        pass

    def pollFirst2(self, timeout: int, unit: timedelta) -> Any:
        pass

    def pollLast(self) -> Any:
        pass

    def pollLast0(self) -> Any:
        pass

    def pollLast1(self, timeout: timedelta) -> Any:
        pass

    def pollLast2(self, timeout: int, unit: timedelta) -> Any:
        pass

    def pop(self) -> Any:
        pass

    def push(self, e: Any) -> None:
        pass

    def put(self, e: Any) -> None:
        pass

    def putFirst(self, e: Any) -> None:
        pass

    def putLast(self, e: Any) -> None:
        pass

    def __readObject(self, s: pickle.Unpickler) -> None:
        pass

    def remainingCapacity(self) -> int:
        pass

    def remove0(self) -> Any:
        pass

    def remove1(self, o: object) -> bool:
        pass

    def removeFirst(self) -> Any:
        pass

    def removeFirstOccurrence(self, o: Any) -> bool:
        pass

    def removeLast(self) -> Any:
        pass

    def removeLastOccurrence(self, o: Any) -> bool:
        pass

    def size(self) -> int:
        pass

    def take(self) -> Any:
        pass

    def takeFirst(self) -> Any:
        pass

    def takeLast(self) -> Any:
        pass

    def toArray0(self) -> List[Any]:
        pass

    def toArray1(self, a: list) -> list:
        pass

    def toString(self) -> str:
        pass

    def __unlink(self, x: Generic[TypeVar("E")]) -> None:
        pass

    def __unlinkFirst(self) -> Any:
        pass

    def __unlinkLast(self) -> Any:
        pass

    def __writeObject(self, s: pickle.Pickler) -> None:
        pass

    # Class Methods End


class AbstractItr(ABC):

    # Class Fields Begin
    next: Generic[TypeVar("E")] = None
    nextItem: Any = None
    __lastRet: Generic[TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def advance(self) -> None:
        pass

    def firstNode(self) -> Generic:
        pass

    def hasNext(self) -> bool:
        pass

    def next_(self) -> Any:
        pass

    def nextNode(self, n: Generic[TypeVar("E")]) -> Generic[TypeVar("E")]:
        pass

    def remove(self) -> None:
        pass

    def __succ(self, n: Generic[TypeVar("E")]) -> Generic[TypeVar("E")]:
        pass

    # Class Methods End


class DescendingItr(AbstractItr):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def firstNode(self) -> Generic[TypeVar("E")]:
        pass

    def nextNode(self, n: Generic[TypeVar("E")]) -> Generic[TypeVar("E")]:
        pass

    # Class Methods End


class Itr(AbstractItr):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def firstNode(self) -> Generic[TypeVar("E")]:
        pass

    def nextNode(self, n: Generic[TypeVar("E")]) -> Generic[TypeVar("E")]:
        pass

    # Class Methods End


class Node:

    # Class Fields Begin
    item: Any = None
    prev: Generic[TypeVar("E")] = None
    next: Generic[TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, x: Any, p: Generic[TypeVar("E")], n: Generic[TypeVar("E")]
    ) -> None:
        pass

    # Class Methods End
