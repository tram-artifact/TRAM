from __future__ import annotations

# Imports Begin
from abc import ABC
import io
from typing import IO
from typing import IO, Optional

# Imports End


class ExecuteStreamHandler(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def setProcessErrorStream(self, inputStream: io.IOBase) -> None:
        pass

    def setProcessInputStream(self, outputStream: IO[bytes]) -> None:
        pass

    def setProcessOutputStream(self, inputStream: io.IOBase) -> None:
        pass

    def start(self) -> None:
        pass

    def stop(self) -> None:
        pass

    # Class Methods End
