from __future__ import annotations

# Imports Begin
from abc import ABC
import io
from src.main.org.apache.commons.fileupload.FileItemHeadersSupport import (
    FileItemHeadersSupport,
)

# Imports End


class FileItemStream(FileItemHeadersSupport, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def openStream(self) -> io.IOBase:
        pass

    def getContentType(self) -> str:
        pass

    def getName(self) -> str:
        pass

    def getFieldName(self) -> str:
        pass

    def isFormField(self) -> bool:
        pass

    # Class Methods End


class ItemSkippedException:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
