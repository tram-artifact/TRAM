from __future__ import annotations

# Imports Begin
import io
import os
import sys

# Imports End


class StreamPumper:

    # Class Fields Begin
    __DEFAULT_SIZE: int = None
    __is: io.BytesIO = None
    __os: io.BytesIO = None
    __size: int = None
    __finished: bool = None
    __closeWhenExhausted: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def StreamPumper0(is_: io.BytesIO, os: io.BytesIO) -> "StreamPumper":
        pass

    def __init__(
        self, is_: io.BytesIO, os: io.BytesIO, closeWhenExhausted: bool, size: int
    ) -> None:
        pass

    def isFinished(self) -> bool:
        pass

    def run(self) -> None:
        pass

    def waitFor(self) -> None:
        pass

    # Class Methods End
