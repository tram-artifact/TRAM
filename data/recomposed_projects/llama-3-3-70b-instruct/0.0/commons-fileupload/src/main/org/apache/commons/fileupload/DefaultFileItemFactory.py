from __future__ import annotations

# Imports Begin
import pathlib
from src.main.org.apache.commons.fileupload.disk.DiskFileItemFactory import (
    DiskFileItemFactory,
)

# Imports End


class DefaultFileItemFactory(DiskFileItemFactory):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, sizeThreshold: int, repository: pathlib.Path) -> None:
        pass

    @staticmethod
    def DefaultFileItemFactory1() -> "DefaultFileItemFactory":
        pass

    # Class Methods End
