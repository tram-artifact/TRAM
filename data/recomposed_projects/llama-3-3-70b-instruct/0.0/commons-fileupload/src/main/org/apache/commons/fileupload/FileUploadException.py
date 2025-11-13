from __future__ import annotations

# Imports Begin
import traceback
import io
from io import StringIO

# Imports End


class FileUploadException(Exception):

    # Class Fields Begin
    __serialVersionUID: int = None
    __cause: BaseException = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def FileUploadException0() -> "FileUploadException":
        pass

    @staticmethod
    def FileUploadException1(msg: str) -> "FileUploadException":
        pass

    def __init__(self, msg: str, cause: BaseException) -> None:
        pass

    def printStackTrace0(self, stream: io.TextIOWrapper) -> None:
        pass

    def printStackTrace1(self, writer: StringIO) -> None:
        pass

    def getCause(self) -> BaseException:
        pass

    # Class Methods End
