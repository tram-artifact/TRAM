from __future__ import annotations

# Imports Begin
from typing import Any
import ctypes
from enum import Enum

# Imports End


class AnsiPrintStream:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, out: "AnsiOutputStream", autoFlush: bool, args: Any) -> None:
        pass

    @staticmethod
    def __determineEncoding(args: Any) -> str:
        pass

    def _getOut(self) -> "AnsiOutputStream":
        pass

    def getType(self) -> "AnsiType":
        pass

    def getColors(self) -> "AnsiColors":
        pass

    def getMode(self) -> "AnsiMode":
        pass

    def setMode(self, ansiMode: "AnsiMode") -> None:
        pass

    def isResetAtUninstall(self) -> bool:
        pass

    def setResetAtUninstall(self, resetAtClose: bool) -> None:
        pass

    def getTerminalWidth(self) -> int:
        pass

    def install(self) -> None:
        pass

    def uninstall(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
