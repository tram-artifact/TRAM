from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.fileupload.FileItemHeaders import FileItemHeaders
from typing import Dict, List
from typing import List, Optional
from typing import Iterator
from typing import Iterator, List

# Imports End


class FileItemHeadersImpl(FileItemHeaders):

    # Class Fields Begin
    __serialVersionUID: int = None
    __headerNameToValueListMap: Dict[str, List[str]] = None
    # Class Fields End

    # Class Methods Begin
    def getHeader(self, name: str) -> str:
        pass

    def getHeaderNames(self) -> Iterator[str]:
        pass

    def getHeaders(self, name: str) -> Iterator[str]:
        pass

    def addHeader(self, name: str, value: str) -> None:
        pass

    # Class Methods End
