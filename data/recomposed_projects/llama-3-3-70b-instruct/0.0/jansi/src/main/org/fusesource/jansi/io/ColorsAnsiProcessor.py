from __future__ import annotations

# Imports Begin
import io
from typing import List
from typing import Union
from typing import Iterator, Any
from src.main.org.fusesource.jansi.io.AnsiProcessor import AnsiProcessor

# Imports End


class ColorsAnsiProcessor(AnsiProcessor):

    # Class Fields Begin
    __colors: "AnsiColors" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, os: io.BytesIO, colors: "AnsiColors") -> None:
        pass

    def _processEscapeCommand(self, options: List[object], command: int) -> bool:
        pass

    def _processOperatingSystemCommand(self, options: List[object]) -> bool:
        pass

    def _processCharsetSelect0(self, options: List[object]) -> bool:
        pass

    # Class Methods End
