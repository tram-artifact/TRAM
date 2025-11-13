from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.fileupload.FileUploadException import (
    FileUploadException,
)

# Imports End


class FileCountLimitExceededException(FileUploadException):

    # Class Fields Begin
    __serialVersionUID: int = None
    __limit: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, message: str, limit: int) -> None:
        pass

    def getLimit(self) -> int:
        pass

    # Class Methods End
