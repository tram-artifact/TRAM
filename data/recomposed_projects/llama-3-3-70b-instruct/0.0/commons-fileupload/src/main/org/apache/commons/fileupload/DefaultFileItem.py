from __future__ import annotations

# Imports Begin
import pathlib
from src.main.org.apache.commons.fileupload.disk.DiskFileItem import DiskFileItem

# Imports End


class DefaultFileItem(DiskFileItem):

    # Class Fields Begin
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

    # Class Methods End
