from __future__ import annotations

# Imports Begin
from typing import Type
from typing import Type, TypeVar, Any
from typing import Type, TypeVar, Generic
from typing import TypeVar, Generic, Type
from typing import Type, TypeVar, Tuple, Any
from typing import TypeVar, Type
from typing import Type, TypeVar, Generic
import inspect
from typing import TypeVar, Any
from typing import Any
from typing import Any, TypeVar, Type
from typing import TypeVar, Tuple, Any
from datetime import timedelta
from datetime import datetime
from typing import List, Any

# Imports End


class PoolImplUtils:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getFactoryType(factoryClass: Type[PooledObjectFactory]) -> Type[Any]:
        pass

    @staticmethod
    def __getGenericType(type_: object, clazz: object) -> Any:
        pass

    @staticmethod
    def __getParameterizedType(type_: object, clazz: object) -> type:
        pass

    @staticmethod
    def __getTypeParameter(clazz: Type[Any], argType: Any) -> Any:
        pass

    @staticmethod
    def isPositive(delay: timedelta) -> bool:
        pass

    @staticmethod
    def max_(a: datetime, b: datetime) -> datetime:
        pass

    @staticmethod
    def min_(a: datetime, b: datetime) -> datetime:
        pass

    @staticmethod
    def toChronoUnit(timeUnit: timedelta) -> timedelta:
        pass

    @staticmethod
    def nonNull(value: timedelta, defaultValue: timedelta) -> timedelta:
        pass

    @staticmethod
    def toDuration(amount: int, timeUnit: timedelta) -> timedelta:
        pass

    # Class Methods End
