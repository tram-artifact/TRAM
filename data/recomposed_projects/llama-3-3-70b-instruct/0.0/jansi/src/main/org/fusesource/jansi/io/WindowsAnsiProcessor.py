from __future__ import annotations

# Imports Begin
import numpy as np
import io
from typing import BinaryIO
import ctypes
from src.main.org.fusesource.jansi.io.AnsiProcessor import AnsiProcessor

# Imports End


class WindowsAnsiProcessor(AnsiProcessor):

    # Class Fields Begin
    __console: int = None
    __FOREGROUND_BLACK: int = None
    __FOREGROUND_YELLOW: int = None
    __FOREGROUND_MAGENTA: int = None
    __FOREGROUND_CYAN: int = None
    __FOREGROUND_WHITE: np.int16 = None
    __BACKGROUND_BLACK: int = None
    __BACKGROUND_YELLOW: np.int16 = None
    __BACKGROUND_MAGENTA: np.int16 = None
    __BACKGROUND_CYAN: np.int16 = None
    __BACKGROUND_WHITE: np.int16 = None
    __ANSI_FOREGROUND_COLOR_MAP: np.ndarray[np.int16] = None
    __ANSI_BACKGROUND_COLOR_MAP: np.ndarray[np.int16] = None
    __info: "CONSOLE_SCREEN_BUFFER_INFO" = None
    __originalColors: int = None
    __negative: bool = None
    __savedX: int = None
    __savedY: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, ps: io.BytesIO, console: int) -> None:
        pass

    def WindowsAnsiProcessor0(
        self, ps: io.BytesIO, stdout: bool
    ) -> "WindowsAnsiProcessor":
        pass

    def WindowsAnsiProcessor1(self, ps: BinaryIO) -> "WindowsAnsiProcessor":
        pass

    def __getConsoleInfo(self) -> None:
        pass

    def __applyAttribute(self) -> None:
        pass

    def __invertAttributeColors(self, attributes: np.int16) -> np.int16:
        pass

    def __applyCursorPosition(self) -> None:
        pass

    def _processEraseScreen(self, eraseOption: int) -> None:
        pass

    def _processEraseLine(self, eraseOption: int) -> None:
        pass

    def _processCursorLeft(self, count: int) -> None:
        pass

    def _processCursorRight(self, count: int) -> None:
        pass

    def _processCursorDown(self, count: int) -> None:
        pass

    def _processCursorUp(self, count: int) -> None:
        pass

    def _processCursorTo(self, row: int, col: int) -> None:
        pass

    def _processCursorToColumn(self, x: int) -> None:
        pass

    def _processCursorUpLine(self, count: int) -> None:
        pass

    def _processCursorDownLine(self, count: int) -> None:
        pass

    def _processSetForegroundColor1(self, color: int, bright: bool) -> None:
        pass

    def _processSetForegroundColorExt0(self, paletteIndex: int) -> None:
        pass

    def _processSetForegroundColorExt1(self, r: int, g: int, b: int) -> None:
        pass

    def _processSetBackgroundColor1(self, color: int, bright: bool) -> None:
        pass

    def _processSetBackgroundColorExt0(self, paletteIndex: int) -> None:
        pass

    def _processSetBackgroundColorExt1(self, r: int, g: int, b: int) -> None:
        pass

    def _processDefaultTextColor(self) -> None:
        pass

    def _processDefaultBackgroundColor(self) -> None:
        pass

    def _processAttributeReset(self) -> None:
        pass

    def _processSetAttribute(self, attribute: int) -> None:
        pass

    def _processSaveCursorPosition(self) -> None:
        pass

    def _processRestoreCursorPosition(self) -> None:
        pass

    def _processInsertLine(self, optionInt: int) -> None:
        pass

    def _processDeleteLine(self, optionInt: int) -> None:
        pass

    def _processChangeWindowTitle(self, label: str) -> None:
        pass

    # Class Methods End
