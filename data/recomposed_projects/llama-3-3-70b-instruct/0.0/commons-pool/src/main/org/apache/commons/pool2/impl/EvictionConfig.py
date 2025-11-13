from __future__ import annotations

# Imports Begin
from datetime import timedelta
from typing import Union
from typing import Optional
import io

# Imports End


class EvictionConfig:

    # Class Fields Begin
    __MAX_DURATION: timedelta = None
    __idleEvictDuration: timedelta = None
    __idleSoftEvictDuration: timedelta = None
    __minIdle: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        idleEvictDuration: timedelta,
        idleSoftEvictDuration: timedelta,
        minIdle: int,
    ) -> None:
        pass

    @staticmethod
    def EvictionConfig0(
        poolIdleEvictMillis: int, poolIdleSoftEvictMillis: int, minIdle: int
    ) -> "EvictionConfig":
        pass

    def getIdleEvictDuration(self) -> timedelta:
        pass

    def getIdleEvictTime(self) -> int:
        pass

    def getIdleEvictTimeDuration(self) -> timedelta:
        pass

    def getIdleSoftEvictDuration(self) -> timedelta:
        pass

    def getIdleSoftEvictTime(self) -> int:
        pass

    def getIdleSoftEvictTimeDuration(self) -> timedelta:
        pass

    def getMinIdle(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
