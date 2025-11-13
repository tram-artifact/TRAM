from __future__ import annotations

# Imports Begin
from typing import Dict, Any
from typing import Collection
import io
from typing import Iterator

# Imports End


class OptionGroup:

    # Class Fields Begin
    __serialVersionUID: int = None
    __optionMap: Dict[str, Any] = None
    __selected: str = None
    __required: bool = None
    # Class Fields End

    # Class Methods Begin
    def addOption(self, option: "Option") -> "OptionGroup":
        pass

    def getNames(self) -> Collection[str]:
        pass

    def getOptions(self) -> Collection[Option]:
        pass

    def getSelected(self) -> str:
        pass

    def isRequired(self) -> bool:
        pass

    def setRequired(self, required: bool) -> None:
        pass

    def setSelected(self, option: "Option") -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
