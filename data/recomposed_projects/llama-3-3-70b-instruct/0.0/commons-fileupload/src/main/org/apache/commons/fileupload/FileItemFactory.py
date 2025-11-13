from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class FileItemFactory(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def createItem(
        self, fieldName: str, contentType: str, isFormField: bool, fileName: str
    ) -> "FileItem":
        pass

    # Class Methods End
