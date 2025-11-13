from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Callable, Generic
from typing import TypeVar, Any
import io

# Imports End


class ProxiedKeyedObjectPool:

    # Class Fields Begin
    __pool: Generic[TypeVar("K"), TypeVar("V")] = None
    __proxySource: Callable[[], TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        pool: Generic[TypeVar("K"), TypeVar("V")],
        proxySource: Callable[[], TypeVar("V")],
    ) -> None:
        pass

    def addObject(self, key: Any) -> None:
        pass

    def borrowObject(self, key: Any) -> Any:
        pass

    def clear0(self) -> None:
        pass

    def clear1(self, key: Any) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive0(self) -> int:
        pass

    def getNumActive1(self, key: Any) -> int:
        pass

    def getNumIdle0(self) -> int:
        pass

    def getNumIdle1(self, key: Any) -> int:
        pass

    def invalidateObject0(self, key: Any, proxy: Any) -> None:
        pass

    def returnObject(self, key: Any, proxy: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
