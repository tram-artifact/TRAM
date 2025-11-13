from __future__ import annotations

# Imports Begin
from typing import List
import io
from typing import Iterator

# Imports End


class Form:

    # Class Fields Begin
    __serialVersionUID: int = None
    _name: str = None
    _lFields: List["Field"] = None
    _inherit: str = None
    __processed: bool = None
    # Class Fields End

    # Class Methods Begin
    def getName(self) -> str:
        pass

    def setName(self, name: str) -> None:
        pass

    def getFields(self) -> List["Field"]:
        pass

    def toString(self) -> str:
        pass

    def isProcessed(self) -> bool:
        pass

    def getExtends(self) -> str:
        pass

    def setExtends(self, inherit: str) -> None:
        pass

    def isExtending(self) -> bool:
        pass

    # Class Methods End
