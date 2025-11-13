from __future__ import annotations

# Imports Begin
from abc import ABC
import io
from typing import Union
from pathlib import Path
from typing import IO
from src.main.org.apache.commons.fileupload.FileItemHeadersSupport import (
    FileItemHeadersSupport,
)

# Imports End


class FileItem(FileItemHeadersSupport, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getInputStream(self) -> io.IOBase:
        pass

    def getContentType(self) -> str:
        pass

    def getName(self) -> str:
        pass

    def isInMemory(self) -> bool:
        pass

    def getSize(self) -> int:
        pass

    def get(self) -> bytes:
        pass

    def getString0(self, encoding: str) -> str:
        pass

    def getString1(self) -> str:
        pass

    def write(self, file: Path) -> None:
        pass

    def delete(self) -> None:
        pass

    def getFieldName(self) -> str:
        pass

    def setFieldName(self, name: str) -> None:
        pass

    def isFormField(self) -> bool:
        pass

    def setFormField(self, state: bool) -> None:
        pass

    def getOutputStream(self) -> IO[bytes]:
        pass

    # Class Methods End
