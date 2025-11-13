from __future__ import annotations

# Imports Begin
from typing import Type
import typing
from datetime import date
from typing import Type, TypeVar, Any
import io
from typing import Type
from typing import Type
from urllib.parse import urlparse
from typing import Any

# Imports End


class PatternOptionBuilder:

    # Class Fields Begin
    STRING_VALUE: Type[str] = None
    OBJECT_VALUE: typing.Type[type] = None
    NUMBER_VALUE: Type[int | float | complex] = None
    DATE_VALUE: type[date] = None
    CLASS_VALUE: Type[Any] = None
    EXISTING_FILE_VALUE: Type[io.FileIO] = None
    FILE_VALUE: Type["File"] = None
    FILES_VALUE: Type[list] = None
    URL_VALUE: Type[urlparse] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getValueClass(ch: str) -> Any:
        pass

    @staticmethod
    def isValueCode(ch: str) -> bool:
        pass

    @staticmethod
    def parsePattern(pattern: str) -> "Options":
        pass

    # Class Methods End
