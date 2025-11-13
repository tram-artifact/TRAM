from __future__ import annotations

# Imports Begin
from typing import List
import os
import sys
import io
import re
from typing import Union
from typing import Dict, Any
from io import StringIO
from typing import Any
import pathlib

# Imports End


class StringUtils:

    # Class Fields Begin
    __EMPTY_STRING_ARRAY: List[str] = None
    __SINGLE_QUOTE: str = None
    __DOUBLE_QUOTE: str = None
    __SLASH_CHAR: str = None
    __BACKSLASH_CHAR: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def fixFileSeparatorChar(arg: str) -> str:
        pass

    @staticmethod
    def isQuoted(argument: str) -> bool:
        pass

    @staticmethod
    def quoteArgument(argument: str) -> str:
        pass

    @staticmethod
    def split(input_: str, splitChar: str) -> List[str]:
        pass

    @staticmethod
    def stringSubstitution(
        argStr: str, vars_: Dict[str, Any], isLenient: bool
    ) -> StringIO:
        pass

    @staticmethod
    def toString(strings: List[str], separator: str) -> str:
        pass

    # Class Methods End
