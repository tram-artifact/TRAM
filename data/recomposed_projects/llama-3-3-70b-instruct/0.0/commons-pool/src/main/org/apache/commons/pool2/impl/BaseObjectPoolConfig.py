from __future__ import annotations

# Imports Begin
from abc import ABC
from datetime import timedelta
from typing import TypeVar, Callable, Generic
from typing import Union
from typing import Optional
import io
from src.main.org.apache.commons.pool2.BaseObject import BaseObject

# Imports End


class BaseObjectPoolConfig(BaseObject, ABC):

    # Class Fields Begin
    DEFAULT_SOFT_MIN_EVICTABLE_IDLE_TIME_MILLIS: int = None
    DEFAULT_SOFT_MIN_EVICTABLE_IDLE_TIME: timedelta = None
    DEFAULT_SOFT_MIN_EVICTABLE_IDLE_DURATION: timedelta = None
    DEFAULT_EVICTOR_SHUTDOWN_TIMEOUT_MILLIS: int = None
    DEFAULT_EVICTOR_SHUTDOWN_TIMEOUT: timedelta = None
    DEFAULT_NUM_TESTS_PER_EVICTION_RUN: int = None
    DEFAULT_TEST_ON_CREATE: bool = None
    DEFAULT_TEST_ON_BORROW: bool = None
    DEFAULT_TEST_ON_RETURN: bool = None
    DEFAULT_TEST_WHILE_IDLE: bool = None
    DEFAULT_TIME_BETWEEN_EVICTION_RUNS_MILLIS: int = None
    DEFAULT_TIME_BETWEEN_EVICTION_RUNS: timedelta = None
    DEFAULT_BLOCK_WHEN_EXHAUSTED: bool = None
    DEFAULT_JMX_ENABLE: bool = None
    DEFAULT_JMX_NAME_PREFIX: str = None
    DEFAULT_JMX_NAME_BASE: str = None
    DEFAULT_EVICTION_POLICY_CLASS_NAME: str = None
    __lifo: bool = None
    __fairness: bool = None
    __maxWaitDuration: timedelta = None
    __minEvictableIdleDuration: timedelta = None
    __evictorShutdownTimeoutDuration: timedelta = None
    __softMinEvictableIdleDuration: timedelta = None
    __numTestsPerEvictionRun: int = None
    __evictionPolicy: Callable[[Generic], None] = None
    __evictionPolicyClassName: str = None
    __testOnCreate: bool = None
    __testOnBorrow: bool = None
    __testOnReturn: bool = None
    __testWhileIdle: bool = None
    __durationBetweenEvictionRuns: timedelta = None
    __blockWhenExhausted: bool = None
    __jmxEnabled: bool = None
    __jmxNamePrefix: str = None
    __jmxNameBase: str = None
    DEFAULT_LIFO: bool = None
    DEFAULT_FAIRNESS: bool = None
    DEFAULT_MAX_WAIT_MILLIS: int = None
    DEFAULT_MAX_WAIT: timedelta = None
    DEFAULT_MIN_EVICTABLE_IDLE_TIME_MILLIS: int = None
    DEFAULT_MIN_EVICTABLE_IDLE_DURATION: timedelta = None
    DEFAULT_MIN_EVICTABLE_IDLE_TIME: timedelta = None
    # Class Fields End

    # Class Methods Begin
    def getBlockWhenExhausted(self) -> bool:
        pass

    def getEvictionPolicy(self) -> Callable[[Generic], None]:
        pass

    def getEvictionPolicyClassName(self) -> str:
        pass

    def getEvictorShutdownTimeout(self) -> timedelta:
        pass

    def getEvictorShutdownTimeoutDuration(self) -> timedelta:
        pass

    def getEvictorShutdownTimeoutMillis(self) -> int:
        pass

    def getFairness(self) -> bool:
        pass

    def getJmxEnabled(self) -> bool:
        pass

    def getJmxNameBase(self) -> str:
        pass

    def getJmxNamePrefix(self) -> str:
        pass

    def getLifo(self) -> bool:
        pass

    def getMaxWaitDuration(self) -> timedelta:
        pass

    def getMaxWaitMillis(self) -> int:
        pass

    def getMinEvictableIdleDuration(self) -> timedelta:
        pass

    def getMinEvictableIdleTime(self) -> timedelta:
        pass

    def getMinEvictableIdleTimeMillis(self) -> int:
        pass

    def getNumTestsPerEvictionRun(self) -> int:
        pass

    def getSoftMinEvictableIdleDuration(self) -> timedelta:
        pass

    def getSoftMinEvictableIdleTime(self) -> timedelta:
        pass

    def getSoftMinEvictableIdleTimeMillis(self) -> int:
        pass

    def getTestOnBorrow(self) -> bool:
        pass

    def getTestOnCreate(self) -> bool:
        pass

    def getTestOnReturn(self) -> bool:
        pass

    def getTestWhileIdle(self) -> bool:
        pass

    def getDurationBetweenEvictionRuns(self) -> timedelta:
        pass

    def getTimeBetweenEvictionRuns(self) -> timedelta:
        pass

    def getTimeBetweenEvictionRunsMillis(self) -> int:
        pass

    def setBlockWhenExhausted(self, blockWhenExhausted: bool) -> None:
        pass

    def setEvictionPolicy(self, evictionPolicy: Callable[[Generic], None]) -> None:
        pass

    def setEvictionPolicyClassName(self, evictionPolicyClassName: str) -> None:
        pass

    def setEvictorShutdownTimeoutMillis0(
        self, evictorShutdownTimeout: timedelta
    ) -> None:
        pass

    def setEvictorShutdownTimeout(
        self, evictorShutdownTimeoutDuration: timedelta
    ) -> None:
        pass

    def setEvictorShutdownTimeoutMillis1(
        self, evictorShutdownTimeoutMillis: int
    ) -> None:
        pass

    def setFairness(self, fairness: bool) -> None:
        pass

    def setJmxEnabled(self, jmxEnabled: bool) -> None:
        pass

    def setJmxNameBase(self, jmxNameBase: str) -> None:
        pass

    def setJmxNamePrefix(self, jmxNamePrefix: str) -> None:
        pass

    def setLifo(self, lifo: bool) -> None:
        pass

    def setMaxWaitMillis(self, maxWaitMillis: int) -> None:
        pass

    def setMaxWait(self, maxWaitDuration: timedelta) -> None:
        pass

    def setMinEvictableIdleTime(self, minEvictableIdleTime: timedelta) -> None:
        pass

    def setMinEvictableIdleTimeMillis(self, minEvictableIdleTimeMillis: int) -> None:
        pass

    def setNumTestsPerEvictionRun(self, numTestsPerEvictionRun: int) -> None:
        pass

    def setSoftMinEvictableIdleTime(self, softMinEvictableIdleTime: timedelta) -> None:
        pass

    def setSoftMinEvictableIdleTimeMillis(
        self, softMinEvictableIdleTimeMillis: int
    ) -> None:
        pass

    def setTestOnBorrow(self, testOnBorrow: bool) -> None:
        pass

    def setTestOnCreate(self, testOnCreate: bool) -> None:
        pass

    def setTestOnReturn(self, testOnReturn: bool) -> None:
        pass

    def setTestWhileIdle(self, testWhileIdle: bool) -> None:
        pass

    def setTimeBetweenEvictionRuns(self, timeBetweenEvictionRuns: timedelta) -> None:
        pass

    def setTimeBetweenEvictionRunsMillis(
        self, timeBetweenEvictionRunsMillis: int
    ) -> None:
        pass

    def _toStringAppendFields(self, builder: io.StringIO) -> None:
        pass

    # Class Methods End
