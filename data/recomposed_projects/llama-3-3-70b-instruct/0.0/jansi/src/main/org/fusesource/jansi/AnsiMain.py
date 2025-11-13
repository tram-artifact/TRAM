from __future__ import annotations

# Imports Begin
import ctypes
import sys
import pathlib
import importlib
import sys
import numpy as np
import io
from typing import Optional
from configparser import ConfigParser
from contextlib import closing
from io import IOBase

# Imports End


class AnsiMain:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def main() -> None:
        pass

    @staticmethod
    def __getJansiVersion() -> str:
        pass

    @staticmethod
    def __diagnoseTty(stderr: bool) -> None:
        pass

    @staticmethod
    def __testAnsi(stderr: bool) -> None:
        pass

    @staticmethod
    def __getPomPropertiesVersion(path: str) -> str:
        pass

    @staticmethod
    def __printJansiLogoDemo() -> None:
        pass

    @staticmethod
    def __writeFileContent(f: pathlib.Path) -> None:
        pass

    @staticmethod
    def __closeQuietly(c: IOBase) -> None:
        pass

    # Class Methods End
