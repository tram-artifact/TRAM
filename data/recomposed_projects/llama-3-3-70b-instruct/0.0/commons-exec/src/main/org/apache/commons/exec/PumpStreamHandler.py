from __future__ import annotations

# Imports Begin
from datetime import timedelta
import threading
from io import BytesIO
import io
import os
from typing import Callable
import threading
from typing import BinaryIO
import sys
from typing import Optional
from datetime import timedelta
from typing import Union
import threading
from datetime import timedelta
from datetime import datetime
from src.main.org.apache.commons.exec.ExecuteStreamHandler import ExecuteStreamHandler

# Imports End


class PumpStreamHandler(ExecuteStreamHandler):

    # Class Fields Begin
    __STOP_TIMEOUT_ADDITION: timedelta = None
    __outputThread: threading.Thread = None
    __errorThread: threading.Thread = None
    __inputThread: threading.Thread = None
    __outputStream: BytesIO = None
    __errorOutputStream: io.BytesIO = None
    __inputStream: io.BytesIO = None
    __inputStreamPumper: "InputStreamPumper" = None
    __stopTimeout: timedelta = None
    __caught: OSError = None
    __threadFactory: Callable[..., threading.Thread] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def PumpStreamHandler0() -> "PumpStreamHandler":
        pass

    @staticmethod
    def PumpStreamHandler1(allOutputStream: BinaryIO) -> "PumpStreamHandler":
        pass

    @staticmethod
    def PumpStreamHandler2(
        outputStream: BinaryIO, errorOutputStream: BinaryIO
    ) -> "PumpStreamHandler":
        pass

    @staticmethod
    def PumpStreamHandler3(
        outputStream: io.BytesIO, errorOutputStream: io.BytesIO, inputStream: io.BytesIO
    ) -> "PumpStreamHandler":
        pass

    def __init__(
        self,
        threadFactory: Callable[[], threading.Thread],
        outputStream: io.BytesIO,
        errorOutputStream: io.BytesIO,
        inputStream: io.BytesIO,
    ) -> None:
        pass

    def _createProcessErrorPump(self, is_: io.BytesIO, os: io.BytesIO) -> None:
        pass

    def _createProcessOutputPump(self, is_: io.BytesIO, os: io.BytesIO) -> None:
        pass

    def _createPump0(self, is_: io.BytesIO, os: io.BytesIO) -> threading.Thread:
        pass

    def _createPump1(
        self, is_: io.BytesIO, os: io.BytesIO, closeWhenExhausted: bool
    ) -> threading.Thread:
        pass

    def __createSystemInPump(self, is_: io.BytesIO, os: io.BytesIO) -> threading.Thread:
        pass

    def _getErr(self) -> BytesIO:
        pass

    def _getOut(self) -> BytesIO:
        pass

    def getStopTimeout(self) -> timedelta:
        pass

    def setProcessErrorStream(self, is_: io.BytesIO) -> None:
        pass

    def setProcessInputStream(self, os: io.BytesIO) -> None:
        pass

    def setProcessOutputStream(self, is_: io.BytesIO) -> None:
        pass

    def setStopTimeout0(self, timeout: timedelta) -> None:
        pass

    def setStopTimeout1(self, timeout: int) -> None:
        pass

    def start(self) -> None:
        pass

    def start0(self) -> None:
        pass

    def __start1(self, thread: threading.Thread) -> None:
        pass

    def stop(self) -> None:
        pass

    def stop0(self) -> None:
        pass

    def __stop1(self, thread: threading.Thread, timeout: timedelta) -> None:
        pass

    def _stopThread(self, thread: threading.Thread, timeoutMillis: int) -> None:
        pass

    # Class Methods End
