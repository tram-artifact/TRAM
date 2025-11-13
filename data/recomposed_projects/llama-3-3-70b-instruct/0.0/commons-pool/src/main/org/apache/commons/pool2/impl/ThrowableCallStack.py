from __future__ import annotations

# Imports Begin
from datetime import datetime
from io import StringIO
import time
from src.main.org.apache.commons.pool2.impl.CallStack import CallStack

# Imports End


class ThrowableCallStack(CallStack):

    # Class Fields Begin
    __messageFormat: str = None
    __dateFormat: datetime = None
    __snapshot: "Snapshot" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, messageFormat: str, useTimestamp: bool) -> None:
        pass

    def clear(self) -> None:
        pass

    def fillInStackTrace(self) -> None:
        pass

    def printStackTrace(self, writer: StringIO) -> bool:
        pass

    # Class Methods End


class Snapshot:

    # Class Fields Begin
    __serialVersionUID: int = None
    __timestampMillis: int = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
