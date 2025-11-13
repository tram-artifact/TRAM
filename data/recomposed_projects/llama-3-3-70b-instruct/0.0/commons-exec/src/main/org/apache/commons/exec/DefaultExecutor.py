from __future__ import annotations

# Imports Begin
import pathlib
import threading
import os
from typing import Callable
import threading
from typing import TypeVar, Generic
from contextlib import closing
from io import IOBase
import subprocess
from typing import Dict
from threading import Thread
from typing import Callable
import typing
from typing import TypeVar, Any
from src.main.org.apache.commons.exec.Executor import Executor

# Imports End


class DefaultExecutor(Executor):

    # Class Fields Begin
    __executeStreamHandler: "ExecuteStreamHandler" = None
    __workingDirectory: pathlib.Path = None
    __watchdog: "ExecuteWatchdog" = None
    __exitValues: list[int] = None
    __launcher: "CommandLauncher" = None
    __processDestroyer: "ProcessDestroyer" = None
    __executorThread: threading.Thread = None
    __exceptionCaught: OSError = None
    __threadFactory: Callable[..., threading.Thread] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder() -> Generic:
        pass

    def DefaultExecutor0(self) -> "DefaultExecutor":
        pass

    def __init__(
        self,
        threadFactory: Callable[[], threading.Thread],
        executeStreamHandler: "ExecuteStreamHandler",
        workingDirectory: pathlib.Path,
    ) -> None:
        pass

    def __checkWorkingDirectory0(self) -> None:
        pass

    def __checkWorkingDirectory1(self, directory: pathlib.Path) -> None:
        pass

    def __closeCatch(self, closeable: IOBase) -> None:
        pass

    def __closeProcessStreams(self, process: subprocess.Popen) -> None:
        pass

    def _createThread(
        self, runnable: Callable[[], None], name: str
    ) -> threading.Thread:
        pass

    def execute0(self, command: "CommandLine") -> int:
        pass

    def execute1(self, command: "CommandLine", handler: "ExecuteResultHandler") -> None:
        pass

    def execute2(self, command: "CommandLine", environment: Dict[str, str]) -> int:
        pass

    def execute3(
        self,
        command: "CommandLine",
        environment: Dict[str, str],
        handler: "ExecuteResultHandler",
    ) -> None:
        pass

    def __executeInternal(
        self,
        command: "CommandLine",
        environment: Dict[str, str],
        workingDirectory: pathlib.Path,
        streams: "ExecuteStreamHandler",
    ) -> int:
        pass

    def __getExceptionCaught(self) -> OSError:
        pass

    def _getExecutorThread(self) -> threading.Thread:
        pass

    def getProcessDestroyer(self) -> "ProcessDestroyer":
        pass

    def getStreamHandler(self) -> "ExecuteStreamHandler":
        pass

    def getThreadFactory(self) -> Callable[[], Thread]:
        pass

    def getWatchdog(self) -> "ExecuteWatchdog":
        pass

    def getWorkingDirectory(self) -> pathlib.Path:
        pass

    def isFailure(self, exitValue: int) -> bool:
        pass

    def _launch(
        self,
        command: "CommandLine",
        env: Dict[str, str],
        workingDirectory: pathlib.Path,
    ) -> subprocess.Popen:
        pass

    def __setExceptionCaught(self, e: OSError) -> None:
        pass

    def setExitValue(self, value: int) -> None:
        pass

    def setExitValues(self, values: typing.List[int]) -> None:
        pass

    def setProcessDestroyer(self, processDestroyer: "ProcessDestroyer") -> None:
        pass

    def setStreamHandler(self, streamHandler: "ExecuteStreamHandler") -> None:
        pass

    def __setStreams(
        self, streams: "ExecuteStreamHandler", process: subprocess.Popen
    ) -> None:
        pass

    def setWatchdog(self, watchdog: "ExecuteWatchdog") -> None:
        pass

    def setWorkingDirectory(self, workingDirectory: pathlib.Path) -> None:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __threadFactory: Callable[..., threading.Thread] = None
    __executeStreamHandler: "ExecuteStreamHandler" = None
    __workingDirectory: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    def asThis(self) -> Any:
        pass

    def get(self) -> "DefaultExecutor":
        pass

    def getExecuteStreamHandler(self) -> "ExecuteStreamHandler":
        pass

    def getThreadFactory(self) -> Callable[[], Thread]:
        pass

    def getWorkingDirectory(self) -> pathlib.Path:
        pass

    def setExecuteStreamHandler(
        self, executeStreamHandler: "ExecuteStreamHandler"
    ) -> Any:
        pass

    def setThreadFactory(
        self, threadFactory: Callable[[Callable[[object], None]], threading.Thread]
    ) -> Any:
        pass

    def setWorkingDirectory(self, workingDirectory: pathlib.Path) -> Any:
        pass

    # Class Methods End
