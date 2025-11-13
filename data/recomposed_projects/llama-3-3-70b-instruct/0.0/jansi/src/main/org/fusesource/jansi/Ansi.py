from __future__ import annotations

# Imports Begin
from typing import Callable
from threading import local
import io
from typing import List
from io import StringIO
from typing import Sequence
from typing import Union
from typing import Any
import enum
from abc import ABC

# Imports End


class Ansi:

    # Class Fields Begin
    DISABLE: str = None
    __detector: Callable[[], bool] = None
    __holder: local = None
    __FIRST_ESC_CHAR: int = None
    __SECOND_ESC_CHAR: str = None
    __builder: io.StringIO = None
    __attributeOptions: List[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def setDetector(detector: Callable[[], bool]) -> None:
        pass

    @staticmethod
    def isDetected() -> bool:
        pass

    @staticmethod
    def setEnabled(flag: bool) -> None:
        pass

    @staticmethod
    def isEnabled() -> bool:
        pass

    @staticmethod
    def ansi0() -> "Ansi":
        pass

    @staticmethod
    def ansi1(builder: StringIO) -> "Ansi":
        pass

    @staticmethod
    def ansi2(size: int) -> "Ansi":
        pass

    @staticmethod
    def Ansi0() -> "Ansi":
        pass

    @staticmethod
    def Ansi1(parent: "Ansi") -> "Ansi":
        pass

    @staticmethod
    def Ansi2(size: int) -> "Ansi":
        pass

    def __init__(self, constructorId: int, builder: StringIO, parent: "Ansi") -> None:
        pass

    def fg0(self, color: "Color") -> "Ansi":
        pass

    def fg1(self, color: int) -> "Ansi":
        pass

    def fgRgb0(self, color: int) -> "Ansi":
        pass

    def fgRgb1(self, r: int, g: int, b: int) -> "Ansi":
        pass

    def fgBlack(self) -> "Ansi":
        pass

    def fgBlue(self) -> "Ansi":
        pass

    def fgCyan(self) -> "Ansi":
        pass

    def fgDefault(self) -> "Ansi":
        pass

    def fgGreen(self) -> "Ansi":
        pass

    def fgMagenta(self) -> "Ansi":
        pass

    def fgRed(self) -> "Ansi":
        pass

    def fgYellow(self) -> "Ansi":
        pass

    def bg0(self, color: "Color") -> "Ansi":
        pass

    def bg1(self, color: int) -> "Ansi":
        pass

    def bgRgb0(self, color: int) -> "Ansi":
        pass

    def bgRgb1(self, r: int, g: int, b: int) -> "Ansi":
        pass

    def bgCyan(self) -> "Ansi":
        pass

    def bgDefault(self) -> "Ansi":
        pass

    def bgGreen(self) -> "Ansi":
        pass

    def bgMagenta(self) -> "Ansi":
        pass

    def bgRed(self) -> "Ansi":
        pass

    def bgYellow(self) -> "Ansi":
        pass

    def fgBright(self, color: "Color") -> "Ansi":
        pass

    def fgBrightBlack(self) -> "Ansi":
        pass

    def fgBrightBlue(self) -> "Ansi":
        pass

    def fgBrightCyan(self) -> "Ansi":
        pass

    def fgBrightDefault(self) -> "Ansi":
        pass

    def fgBrightGreen(self) -> "Ansi":
        pass

    def fgBrightMagenta(self) -> "Ansi":
        pass

    def fgBrightRed(self) -> "Ansi":
        pass

    def fgBrightYellow(self) -> "Ansi":
        pass

    def bgBright(self, color: "Color") -> "Ansi":
        pass

    def bgBrightCyan(self) -> "Ansi":
        pass

    def bgBrightDefault(self) -> "Ansi":
        pass

    def bgBrightGreen(self) -> "Ansi":
        pass

    def bgBrightMagenta(self) -> "Ansi":
        pass

    def bgBrightRed(self) -> "Ansi":
        pass

    def bgBrightYellow(self) -> "Ansi":
        pass

    def a0(self, attribute: "Attribute") -> "Ansi":
        pass

    def cursor(self, row: int, column: int) -> "Ansi":
        pass

    def cursorToColumn(self, x: int) -> "Ansi":
        pass

    def cursorUp(self, y: int) -> "Ansi":
        pass

    def cursorDown(self, y: int) -> "Ansi":
        pass

    def cursorRight(self, x: int) -> "Ansi":
        pass

    def cursorLeft(self, x: int) -> "Ansi":
        pass

    def cursorMove(self, x: int, y: int) -> "Ansi":
        pass

    def cursorDownLine0(self) -> "Ansi":
        pass

    def cursorDownLine1(self, n: int) -> "Ansi":
        pass

    def cursorUpLine0(self) -> "Ansi":
        pass

    def cursorUpLine1(self, n: int) -> "Ansi":
        pass

    def eraseScreen0(self) -> "Ansi":
        pass

    def eraseScreen1(self, kind: "Erase") -> "Ansi":
        pass

    def eraseLine0(self) -> "Ansi":
        pass

    def eraseLine1(self, kind: "Erase") -> "Ansi":
        pass

    def scrollUp(self, rows: int) -> "Ansi":
        pass

    def scrollDown(self, rows: int) -> "Ansi":
        pass

    def restorCursorPosition(self) -> "Ansi":
        pass

    def saveCursorPosition(self) -> "Ansi":
        pass

    def saveCursorPositionSCO(self) -> "Ansi":
        pass

    def saveCursorPositionDEC(self) -> "Ansi":
        pass

    def restoreCursorPosition(self) -> "Ansi":
        pass

    def restoreCursorPositionSCO(self) -> "Ansi":
        pass

    def restoreCursorPositionDEC(self) -> "Ansi":
        pass

    def reset(self) -> "Ansi":
        pass

    def bold(self) -> "Ansi":
        pass

    def boldOff(self) -> "Ansi":
        pass

    def a1(self, value: str) -> "Ansi":
        pass

    def a2(self, value: bool) -> "Ansi":
        pass

    def a3(self, value: str) -> "Ansi":
        pass

    def a4(self, value: bytes, offset: int, len_: int) -> "Ansi":
        pass

    def a5(self, value: str) -> "Ansi":
        pass

    def a6(self, value: Sequence[str], start: int, end: int) -> "Ansi":
        pass

    def a7(self, value: Union[str, bytes]) -> "Ansi":
        pass

    def a8(self, value: float) -> "Ansi":
        pass

    def a9(self, value: float) -> "Ansi":
        pass

    def a10(self, value: int) -> "Ansi":
        pass

    def a11(self, value: int) -> "Ansi":
        pass

    def a12(self, value: object) -> "Ansi":
        pass

    def a13(self, value: StringIO) -> "Ansi":
        pass

    def newline(self) -> "Ansi":
        pass

    def format_(self, pattern: str) -> "Ansi":
        pass

    def apply(self, fun: "Consumer") -> "Ansi":
        pass

    def render0(self, text: str) -> "Ansi":
        pass

    def render1(self, text: str) -> "Ansi":
        pass

    def toString(self) -> str:
        pass

    def __appendEscapeSequence0(self, command: str) -> "Ansi":
        pass

    def __appendEscapeSequence1(self, command: str, option: int) -> "Ansi":
        pass

    def __appendEscapeSequence2(self, command: str) -> "Ansi":
        pass

    def __flushAttributes(self) -> None:
        pass

    def ___appendEscapeSequence(self, command: str) -> "Ansi":
        pass

    def append0(self, csq: Union[str, bytes]) -> "Ansi":
        pass

    def append1(self, csq: Sequence[str], start: int, end: int) -> "Ansi":
        pass

    def append2(self, c: str) -> "Ansi":
        pass

    # Class Methods End


class Color(enum.Enum):

    # Class Fields Begin
    BLACK: object = None
    RED: object = None
    GREEN: object = None
    YELLOW: object = None
    BLUE: object = None
    MAGENTA: object = None
    CYAN: object = None
    WHITE: object = None
    DEFAULT: object = None
    __value: int = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, index: int, name: str) -> None:
        pass

    def toString(self) -> str:
        pass

    def value(self) -> int:
        pass

    def fg(self) -> int:
        pass

    def bg(self) -> int:
        pass

    def fgBright(self) -> int:
        pass

    def bgBright(self) -> int:
        pass

    # Class Methods End


class Attribute(enum.Enum):

    # Class Fields Begin
    ITALIC_OFF: object = None
    UNDERLINE_OFF: object = None
    BLINK_OFF: object = None
    NEGATIVE_OFF: object = None
    CONCEAL_OFF: object = None
    STRIKETHROUGH_OFF: object = None
    __value: int = None
    __name: str = None
    RESET: object = None
    INTENSITY_BOLD: object = None
    INTENSITY_FAINT: object = None
    ITALIC: object = None
    UNDERLINE: object = None
    BLINK_SLOW: object = None
    BLINK_FAST: object = None
    NEGATIVE_ON: object = None
    CONCEAL_ON: object = None
    STRIKETHROUGH_ON: object = None
    UNDERLINE_DOUBLE: object = None
    INTENSITY_BOLD_OFF: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, index: int, name: str) -> None:
        pass

    def toString(self) -> str:
        pass

    def value(self) -> int:
        pass

    # Class Methods End


class Erase(enum.Enum):

    # Class Fields Begin
    FORWARD: object = None
    BACKWARD: object = None
    ALL: object = None
    __value: int = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, index: int, name: str) -> None:
        pass

    def toString(self) -> str:
        pass

    def value(self) -> int:
        pass

    # Class Methods End


class Consumer(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def apply(self, ansi: "Ansi") -> Callable[[object], None]:
        pass

    # Class Methods End


class NoAnsi(Ansi):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, args: object) -> None:
        pass

    @staticmethod
    def __determineStringBuilder(args: Any) -> io.StringIO:
        pass

    def fg0(self, color: "Color") -> "Ansi":
        pass

    def bg0(self, color: "Color") -> "Ansi":
        pass

    def fgBright(self, color: "Color") -> "Ansi":
        pass

    def bgBright(self, color: "Color") -> "Ansi":
        pass

    def fg1(self, color: int) -> "Ansi":
        pass

    def fgRgb1(self, r: int, g: int, b: int) -> "Ansi":
        pass

    def bg1(self, color: int) -> "Ansi":
        pass

    def bgRgb1(self, r: int, g: int, b: int) -> "Ansi":
        pass

    def a0(self, attribute: "Attribute") -> "Ansi":
        pass

    def cursor(self, row: int, column: int) -> "Ansi":
        pass

    def cursorToColumn(self, x: int) -> "Ansi":
        pass

    def cursorUp(self, y: int) -> "Ansi":
        pass

    def cursorRight(self, x: int) -> "Ansi":
        pass

    def cursorDown(self, y: int) -> "Ansi":
        pass

    def cursorLeft(self, x: int) -> "Ansi":
        pass

    def cursorDownLine0(self) -> "Ansi":
        pass

    def cursorDownLine1(self, n: int) -> "Ansi":
        pass

    def cursorUpLine0(self) -> "Ansi":
        pass

    def cursorUpLine1(self, n: int) -> "Ansi":
        pass

    def eraseScreen0(self) -> "Ansi":
        pass

    def eraseScreen1(self, kind: "Erase") -> "Ansi":
        pass

    def eraseLine0(self) -> "Ansi":
        pass

    def eraseLine1(self, kind: "Erase") -> "Ansi":
        pass

    def scrollUp(self, rows: int) -> "Ansi":
        pass

    def scrollDown(self, rows: int) -> "Ansi":
        pass

    def saveCursorPosition(self) -> "Ansi":
        pass

    def restorCursorPosition(self) -> "Ansi":
        pass

    def restoreCursorPosition(self) -> "Ansi":
        pass

    def reset(self) -> "Ansi":
        pass

    # Class Methods End
