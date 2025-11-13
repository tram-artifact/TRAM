from __future__ import annotations

# Imports Begin
import io
from typing import Union
from io import StringIO
import ctypes
from typing import Union, List
from typing import Tuple, Union
import re
import enum
from enum import Enum

# Imports End


class AnsiRenderer:

    # Class Fields Begin
    BEGIN_TOKEN: str = None
    END_TOKEN: str = None
    CODE_TEXT_SEPARATOR: str = None
    CODE_LIST_SEPARATOR: str = None
    __BEGIN_TOKEN_LEN: int = None
    __END_TOKEN_LEN: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def render0(input_: str) -> str:
        pass

    @staticmethod
    def render1(input_: str, target: StringIO) -> StringIO:
        pass

    @staticmethod
    def render2(text: str) -> str:
        pass

    @staticmethod
    def renderCodes0() -> str:
        pass

    @staticmethod
    def renderCodes1(codes: str) -> str:
        pass

    @staticmethod
    def __render3(ansi: "Ansi") -> "Ansi":
        pass

    @staticmethod
    def test(text: str) -> bool:
        pass

    def __init__(self) -> None:
        pass

    # Class Methods End


class Code(enum.Enum):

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
    FG_BLACK: object = None
    FG_RED: object = None
    FG_GREEN: object = None
    FG_YELLOW: object = None
    FG_BLUE: object = None
    FG_MAGENTA: object = None
    FG_CYAN: object = None
    FG_WHITE: object = None
    FG_DEFAULT: object = None
    BG_BLACK: object = None
    BG_RED: object = None
    BG_GREEN: object = None
    BG_YELLOW: object = None
    BG_BLUE: object = None
    BG_MAGENTA: object = None
    BG_CYAN: object = None
    BG_WHITE: object = None
    BG_DEFAULT: object = None
    RESET: object = None
    INTENSITY_BOLD: object = None
    INTENSITY_FAINT: object = None
    ITALIC: object = None
    UNDERLINE: object = None
    BLINK_SLOW: object = None
    BLINK_FAST: object = None
    BLINK_OFF: object = None
    NEGATIVE_ON: object = None
    NEGATIVE_OFF: object = None
    CONCEAL_ON: object = None
    CONCEAL_OFF: object = None
    UNDERLINE_DOUBLE: object = None
    UNDERLINE_OFF: object = None
    BOLD: object = None
    FAINT: object = None
    __n: Enum = None
    __background: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, n: Enum, background: bool) -> None:
        pass

    def isColor(self) -> bool:
        pass

    def getColor(self) -> "Ansi.Color":
        pass

    def isAttribute(self) -> bool:
        pass

    def getAttribute(self) -> "Attribute":
        pass

    def isBackground(self) -> bool:
        pass

    # Class Methods End
