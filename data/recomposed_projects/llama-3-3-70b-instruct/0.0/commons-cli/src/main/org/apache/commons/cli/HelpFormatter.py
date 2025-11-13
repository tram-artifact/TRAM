from __future__ import annotations

# Imports Begin
import os
from typing import Callable
from functools import total_ordering
from io import StringIO
from typing import List
from copy import deepcopy
from typing import Iterator
import numpy as np
from typing import Callable
from dataclasses import dataclass
import io
from typing import Collection
from io import TextIOWrapper
from typing import Union
import re
from typing import Callable, TypeVar

# Imports End


class HelpFormatter:

    # Class Fields Begin
    DEFAULT_LONG_OPT_PREFIX: str = None
    DEFAULT_LONG_OPT_SEPARATOR: str = None
    DEFAULT_ARG_NAME: str = None
    defaultWidth: int = None
    defaultLeftPad: int = None
    defaultDescPad: int = None
    defaultSyntaxPrefix: str = None
    defaultNewLine: str = None
    defaultOptPrefix: str = None
    defaultLongOptPrefix: str = None
    defaultArgName: str = None
    _optionComparator: Callable[[Option, Option], int] = None
    __longOptSeparator: str = None
    DEFAULT_WIDTH: int = None
    DEFAULT_LEFT_PAD: int = None
    DEFAULT_DESC_PAD: int = None
    DEFAULT_SYNTAX_PREFIX: str = None
    DEFAULT_OPT_PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def __appendOption(self, buff: StringIO, option: "Option", required: bool) -> None:
        pass

    def __appendOptionGroup(self, buff: StringIO, group: "OptionGroup") -> None:
        pass

    def _createPadding(self, len_: int) -> str:
        pass

    def _findWrapPos(self, text: str, width: int, startPos: int) -> int:
        pass

    def getArgName(self) -> str:
        pass

    def getDescPadding(self) -> int:
        pass

    def getLeftPadding(self) -> int:
        pass

    def getLongOptPrefix(self) -> str:
        pass

    def getLongOptSeparator(self) -> str:
        pass

    def getNewLine(self) -> str:
        pass

    def getOptionComparator(self) -> Callable[[Option, Option], int]:
        pass

    def getOptPrefix(self) -> str:
        pass

    def getSyntaxPrefix(self) -> str:
        pass

    def getWidth(self) -> int:
        pass

    def printHelp0(
        self,
        width: int,
        cmdLineSyntax: str,
        header: str,
        options: "Options",
        footer: str,
    ) -> None:
        pass

    def printHelp1(
        self,
        width: int,
        cmdLineSyntax: str,
        header: str,
        options: "Options",
        footer: str,
        autoUsage: bool,
    ) -> None:
        pass

    def printHelp2(
        self,
        pw: StringIO,
        width: int,
        cmdLineSyntax: str,
        header: str,
        options: "Options",
        leftPad: int,
        descPad: int,
        footer: str,
    ) -> None:
        pass

    def printHelp3(
        self,
        pw: StringIO,
        width: int,
        cmdLineSyntax: str,
        header: str,
        options: "Options",
        leftPad: int,
        descPad: int,
        footer: str,
        autoUsage: bool,
    ) -> None:
        pass

    def printHelp4(self, cmdLineSyntax: str, options: "Options") -> None:
        pass

    def printHelp5(
        self, cmdLineSyntax: str, options: "Options", autoUsage: bool
    ) -> None:
        pass

    def printHelp6(
        self, cmdLineSyntax: str, header: str, options: "Options", footer: str
    ) -> None:
        pass

    def printHelp7(
        self,
        cmdLineSyntax: str,
        header: str,
        options: "Options",
        footer: str,
        autoUsage: bool,
    ) -> None:
        pass

    def printOptions(
        self, pw: StringIO, width: int, options: "Options", leftPad: int, descPad: int
    ) -> None:
        pass

    def printUsage0(self, pw: StringIO, width: int, cmdLineSyntax: str) -> None:
        pass

    def printUsage1(
        self, pw: StringIO, width: int, app: str, options: "Options"
    ) -> None:
        pass

    def printWrapped0(
        self, pw: StringIO, width: int, nextLineTabStop: int, text: str
    ) -> None:
        pass

    def printWrapped1(self, pw: TextIOWrapper, width: int, text: str) -> None:
        pass

    def _renderOptions(
        self, sb: StringIO, width: int, options: "Options", leftPad: int, descPad: int
    ) -> StringIO:
        pass

    def _renderWrappedText(
        self, sb: StringIO, width: int, nextLineTabStop: int, text: str
    ) -> StringIO:
        pass

    def __renderWrappedTextBlock(
        self, sb: StringIO, width: int, nextLineTabStop: int, text: str
    ) -> StringIO:
        pass

    def _rtrim(self, s: str) -> str:
        pass

    def setArgName(self, name: str) -> None:
        pass

    def setDescPadding(self, padding: int) -> None:
        pass

    def setLeftPadding(self, padding: int) -> None:
        pass

    def setLongOptPrefix(self, prefix: str) -> None:
        pass

    def setLongOptSeparator(self, longOptSeparator: str) -> None:
        pass

    def setNewLine(self, newline: str) -> None:
        pass

    def setOptionComparator(self, comparator: Callable[[Option, Option], int]) -> None:
        pass

    def setOptPrefix(self, prefix: str) -> None:
        pass

    def setSyntaxPrefix(self, prefix: str) -> None:
        pass

    def setWidth(self, width: int) -> None:
        pass

    # Class Methods End


class OptionComparator:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def compare(self, opt1: "Option", opt2: "Option") -> int:
        pass

    # Class Methods End
