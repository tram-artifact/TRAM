from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from typing import Dict
import pathlib
from typing import List
from typing import Callable

# Imports End


class Executor(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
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

    def getProcessDestroyer(self) -> "ProcessDestroyer":
        pass

    def getStreamHandler(self) -> "ExecuteStreamHandler":
        pass

    def getWatchdog(self) -> "ExecuteWatchdog":
        pass

    def getWorkingDirectory(self) -> pathlib.Path:
        pass

    def isFailure(self, exitValue: int) -> bool:
        pass

    def setExitValue(self, value: int) -> None:
        pass

    def setExitValues(self, values: List[int]) -> None:
        pass

    def setProcessDestroyer(self, processDestroyer: "ProcessDestroyer") -> None:
        pass

    def setStreamHandler(self, streamHandler: "ExecuteStreamHandler") -> None:
        pass

    def setWatchdog(self, watchDog: "ExecuteWatchdog") -> None:
        pass

    def setWorkingDirectory(self, dir_: pathlib.Path) -> None:
        pass

    # Class Methods End
