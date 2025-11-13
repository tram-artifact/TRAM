from __future__ import annotations

# Imports Begin
import uuid
from threading import Lock
from pathlib import Path
import pathlib
from typing import Dict
from typing import Union
import tempfile
import os

# Imports End


class DiskFileItem:

    # Class Fields Begin
    __headers: "FileItemHeaders" = None
    __defaultCharset: str = None
    DEFAULT_CHARSET: str = None
    __UID: str = None
    __COUNTER: int = None
    __fieldName: str = None
    __contentType: str = None
    __isFormField: bool = None
    __fileName: str = None
    __size: int = None
    __sizeThreshold: int = None
    __repository: Path = None
    __cachedContent: bytes = None
    __tempFile: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        fieldName: str,
        contentType: str,
        isFormField: bool,
        fileName: str,
        sizeThreshold: int,
        repository: pathlib.Path,
    ) -> None:
        pass

    def getContentType(self) -> str:
        pass

    def getCharSet(self) -> str:
        pass

    def getName(self) -> str:
        pass

    def getFieldName(self) -> str:
        pass

    def setFieldName(self, fieldName: str) -> None:
        pass

    def isFormField(self) -> bool:
        pass

    def setFormField(self, state: bool) -> None:
        pass

    def _getTempFile(self) -> tempfile.TemporaryDirectory or os.path:
        pass

    @staticmethod
    def __getUniqueId() -> str:
        pass

    def getHeaders(self) -> "FileItemHeaders":
        pass

    def setHeaders(self, pHeaders: "FileItemHeaders") -> None:
        pass

    def getDefaultCharset(self) -> str:
        pass

    def setDefaultCharset(self, charset: str) -> None:
        pass

    # Class Methods End
