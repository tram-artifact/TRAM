from __future__ import annotations

# Imports Begin
from typing import TypeVar, Any
from typing import TypeVar, Generic
import types
from typing import List, Any
from typing import Any
import io
from functools import partial

# Imports End


class BaseProxyHandler:

    # Class Fields Begin
    __pooledObject: Any = None
    __usageTracking: "UsageTracking" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pooledObject: Any, usageTracking: "UsageTracking") -> None:
        pass

    def disableProxy(self) -> Any:
        pass

    def doInvoke(self, method: types.MethodType, args: List[Any]) -> Any:
        pass

    def getPooledObject(self) -> Any:
        pass

    def toString(self) -> str:
        pass

    def validateProxiedObject(self) -> None:
        pass

    # Class Methods End
