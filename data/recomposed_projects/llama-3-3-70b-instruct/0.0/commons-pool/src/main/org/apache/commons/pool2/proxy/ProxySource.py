from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import TypeVar, Generic

# Imports End


class ProxySource(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def createProxy(self, pooledObject: Any, usageTracking: "UsageTracking") -> Any:
        pass

    def resolveProxy(self, proxy: Any) -> Any:
        pass

    # Class Methods End
