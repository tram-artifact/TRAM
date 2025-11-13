from __future__ import annotations

# Imports Begin
import re
import ctypes
import pathlib
import subprocess
import sys
import subprocess
import re
from typing import Union
import io
import subprocess
import io
from typing import Type
import typing

# Imports End


class MingwSupport:

    # Class Fields Begin
    __sttyCommand: str = None
    __ttyCommand: str = None
    __columnsPatterns: re.Pattern = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def getConsoleName(self, stdout: bool) -> str:
        pass

    def getTerminalWidth(self, name: str) -> int:
        pass

    @staticmethod
    def __waitAndCapture(p: subprocess.Popen) -> str:
        pass

    def __getRedirect(self, fd: io.FileIO) -> io.IOBase:
        pass

    # Class Methods End
