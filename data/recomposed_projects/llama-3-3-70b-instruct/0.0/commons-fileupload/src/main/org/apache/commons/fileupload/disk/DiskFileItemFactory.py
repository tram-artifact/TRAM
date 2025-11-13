from __future__ import annotations

# Imports Begin
from pathlib import Path
import pathlib

# Imports End


class DiskFileItemFactory:

    # Class Fields Begin
    DEFAULT_SIZE_THRESHOLD: int = None
    __repository: Path = None
    __sizeThreshold: int = None
    __defaultCharset: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, sizeThreshold: int, repository: pathlib.Path) -> None:
        pass

    @staticmethod
    def DiskFileItemFactory1() -> "DiskFileItemFactory":
        pass

    def getRepository(self) -> Path:
        pass

    def setRepository(self, repository: Path) -> None:
        pass

    def getSizeThreshold(self) -> int:
        pass

    def setSizeThreshold(self, sizeThreshold: int) -> None:
        pass

    def getDefaultCharset(self) -> str:
        pass

    def setDefaultCharset(self, pCharset: str) -> None:
        pass

    # Class Methods End
