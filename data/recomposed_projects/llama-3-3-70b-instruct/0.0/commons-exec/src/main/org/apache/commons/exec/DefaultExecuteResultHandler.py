from __future__ import annotations

# Imports Begin
import threading
from datetime import timedelta
from datetime import datetime
import time
from threading import Thread
from src.main.org.apache.commons.exec.ExecuteResultHandler import ExecuteResultHandler

# Imports End


class DefaultExecuteResultHandler(ExecuteResultHandler):

    # Class Fields Begin
    __SLEEP_TIME_MS: int = None
    __hasResult: threading.Event = None
    __exitValue: int = None
    __exception: "ExecuteException" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def getException(self) -> "ExecuteException":
        pass

    def getExitValue(self) -> int:
        pass

    def hasResult(self) -> bool:
        pass

    def onProcessComplete(self, exitValue: int) -> None:
        pass

    def onProcessFailed(self, e: "ExecuteException") -> None:
        pass

    def waitFor0(self) -> None:
        pass

    def waitFor1(self, timeout: timedelta) -> None:
        pass

    def waitFor2(self, timeoutMillis: int) -> None:
        pass

    # Class Methods End
