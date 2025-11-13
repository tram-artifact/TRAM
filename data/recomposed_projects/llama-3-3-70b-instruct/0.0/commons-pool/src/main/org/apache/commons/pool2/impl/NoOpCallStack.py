from __future__ import annotations

# Imports Begin
from io import StringIO
from src.main.org.apache.commons.pool2.impl.CallStack import CallStack

# Imports End


class NoOpCallStack(CallStack):

    # Class Fields Begin
    INSTANCE: "CallStack" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def clear(self) -> None:
        pass

    def fillInStackTrace(self) -> None:
        pass

    def printStackTrace(self, writer: StringIO) -> bool:
        pass

    # Class Methods End
