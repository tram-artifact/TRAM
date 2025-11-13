from __future__ import annotations

# Imports Begin
import importlib.machinery
from typing import Type, List, Any
import importlib.machinery
import types
from typing import Type, TypeVar, Any
from typing import TypeVar, Any
from typing import TypeVar, Generic
from typing import Any
import io

# Imports End


class JdkProxySource:

    # Class Fields Begin
    __classLoader: importlib.machinery.SourceFileLoader = None
    __interfaces: List[Type[Any]] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, classLoader: types.ModuleType, interfaces: List[Type]) -> None:
        pass

    def createProxy(self, pooledObject: Any, usageTracking: "UsageTracking") -> Any:
        pass

    def resolveProxy(self, proxy: Any) -> Any:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
