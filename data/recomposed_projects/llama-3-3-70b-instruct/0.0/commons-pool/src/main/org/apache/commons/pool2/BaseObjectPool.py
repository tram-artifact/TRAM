from __future__ import annotations

# Imports Begin
from abc import ABC
import threading
from functools import partial
from typing import TypeVar, Any
from typing import TypeVar, Callable
import io
from src.main.org.apache.commons.pool2.BaseObject import BaseObject

# Imports End


class BaseObjectPool(BaseObject, ABC):

    # Class Fields Begin
    __closed: threading.Event = None
    # Class Fields End

    # Class Methods Begin
    def addObject(self) -> None:
        pass

    def _assertOpen(self) -> None:
        pass

    def borrowObject(self) -> Any:
        pass

    def clear(self) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive(self) -> int:
        pass

    def getNumIdle(self) -> int:
        pass

    def invalidateObject0(self, obj: Any) -> None:
        pass

    def isClosed(self) -> bool:
        pass

    def returnObject(self, obj: Any) -> None:
        pass

    def _toStringAppendFields(self, builder: io.StringIO) -> None:
        pass

    # Class Methods End
