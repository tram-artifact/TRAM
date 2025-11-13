from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Any
import io

# Imports End


class ProxiedObjectPool:

    # Class Fields Begin
    __pool: Generic[TypeVar("T")] = None
    __proxySource: "ProxySource" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pool: Generic[TypeVar("T")], proxySource: "ProxySource") -> None:
        pass

    def addObject(self) -> None:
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

    def invalidateObject0(self, proxy: Any) -> None:
        pass

    def returnObject(self, proxy: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
