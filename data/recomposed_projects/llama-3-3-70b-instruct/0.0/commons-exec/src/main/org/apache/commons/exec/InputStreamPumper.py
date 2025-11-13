from __future__ import annotations

# Imports Begin
import io
import threading
import sys

# Imports End


class InputStreamPumper:

    # Class Fields Begin
    SLEEPING_TIME: int = None
    __is: io.BytesIO = None
    __os: io.BytesIO = None
    __stop: threading.Event = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, is_: io.BytesIO, os: io.BytesIO) -> None:
        pass

    def run(self) -> None:
        pass

    def stopProcessing(self) -> None:
        pass

    # Class Methods End
