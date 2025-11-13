from __future__ import annotations

# Imports Begin
import io
import sys
import os
from typing import BinaryIO
import ctypes
import numpy as np
import codecs
from typing import Union

# Imports End


class AnsiConsole:

    # Class Fields Begin
    JANSI_OUT_COLORS: str = None
    JANSI_ERR_COLORS: str = None
    JANSI_COLORS_16: str = None
    JANSI_COLORS_256: str = None
    JANSI_COLORS_TRUECOLOR: str = None
    JANSI_PASSTHROUGH: str = None
    JANSI_STRIP: str = None
    JANSI_FORCE: str = None
    JANSI_EAGER: str = None
    JANSI_NORESET: str = None
    JANSI_GRACEFUL: str = None
    system_out: io.TextIOWrapper = None
    out: io.TextIOWrapper = None
    system_err: io.TextIOWrapper = None
    err: io.TextIOWrapper = None
    IS_WINDOWS: bool = None
    IS_CYGWIN: bool = None
    IS_MSYSTEM: bool = None
    IS_CONEMU: bool = None
    ENABLE_VIRTUAL_TERMINAL_PROCESSING: int = None
    STDOUT_FILENO: int = None
    STDERR_FILENO: int = None
    __initialized: bool = None
    __installed: int = None
    __virtualProcessing: int = None
    JANSI_MODE: str = None
    JANSI_OUT_MODE: str = None
    JANSI_ERR_MODE: str = None
    JANSI_MODE_STRIP: str = None
    JANSI_MODE_FORCE: str = None
    JANSI_MODE_DEFAULT: str = None
    JANSI_COLORS: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getTerminalWidth() -> int:
        pass

    def __init__(self) -> None:
        pass

    @staticmethod
    def __ansiStream(stdout: bool) -> "AnsiPrintStream":
        pass

    @staticmethod
    def __newPrintStream(out: "AnsiOutputStream", enc: str) -> "AnsiPrintStream":
        pass

    @staticmethod
    def getBoolean(name: str) -> bool:
        pass

    @staticmethod
    def out() -> "AnsiPrintStream":
        pass

    @staticmethod
    def sysOut() -> io.TextIOWrapper:
        pass

    @staticmethod
    def err() -> "AnsiPrintStream":
        pass

    @staticmethod
    def sysErr() -> io.TextIOWrapper:
        pass

    @staticmethod
    def systemInstall() -> None:
        pass

    @staticmethod
    def isInstalled() -> bool:
        pass

    @staticmethod
    def systemUninstall() -> None:
        pass

    @staticmethod
    def initStreams() -> None:
        pass

    # Class Methods End
