from __future__ import annotations

# Imports Begin
from typing import List
from typing import Any
from typing import Dict
from typing import List, Dict
from typing import Collection
from typing import List, Optional
from copy import deepcopy
from typing import Iterator, TypeVar

# Imports End


class CommandLine:

    # Class Fields Begin
    __serialVersionUID: int = None
    __args: List[str] = None
    __options: List[Option] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _addArg(self, arg: str) -> None:
        pass

    def _addOption(self, opt: "Option") -> None:
        pass

    def getArgList(self) -> List[str]:
        pass

    def getArgs(self) -> List[str]:
        pass

    def getOptionObject0(self, opt: str) -> object:
        pass

    def getOptionObject1(self, opt: str) -> Any:
        pass

    def getOptionProperties0(self, option: "Option") -> Dict[str, str]:
        pass

    def getOptionProperties1(self, opt: str) -> Dict[str, str]:
        pass

    def getOptions(self) -> List[Option]:
        pass

    def getOptionValue0(self, opt: str) -> str:
        pass

    def getOptionValue1(self, opt: str, defaultValue: str) -> str:
        pass

    def getOptionValue2(self, option: "Option") -> str:
        pass

    def getOptionValue3(self, option: "Option", defaultValue: str) -> str:
        pass

    def getOptionValue4(self, opt: str) -> str:
        pass

    def getOptionValue5(self, opt: str, defaultValue: str) -> str:
        pass

    def getOptionValues0(self, opt: str) -> list[str]:
        pass

    def getOptionValues1(self, option: "Option") -> List[str]:
        pass

    def getOptionValues2(self, opt: str) -> List[str]:
        pass

    def getParsedOptionValue0(self, opt: str) -> object:
        pass

    def getParsedOptionValue1(self, option: "Option") -> Any:
        pass

    def getParsedOptionValue2(self, opt: str) -> object:
        pass

    def hasOption0(self, opt: str) -> bool:
        pass

    def hasOption1(self, opt: "Option") -> bool:
        pass

    def hasOption2(self, opt: str) -> bool:
        pass

    def iterator(self) -> Iterator[object]:
        pass

    def __resolveOption(self, opt: str) -> "Option":
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __commandLine: "CommandLine" = None
    # Class Fields End

    # Class Methods Begin
    def addArg(self, arg: str) -> "Builder":
        pass

    def addOption(self, opt: "Option") -> "Builder":
        pass

    def build(self) -> "CommandLine":
        pass

    # Class Methods End
