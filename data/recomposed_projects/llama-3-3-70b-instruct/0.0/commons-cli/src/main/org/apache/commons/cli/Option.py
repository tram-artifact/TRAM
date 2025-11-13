from __future__ import annotations

# Imports Begin
from typing import Type
from typing import List
from typing import Any
from copy import deepcopy
import copy
from typing import Optional
from typing import List, Optional
from typing import Union
from typing import Type, Any
from typing import Type, TypeVar, Any
import io

# Imports End


class Option:

    # Class Fields Begin
    UNINITIALIZED: int = None
    UNLIMITED_VALUES: int = None
    __serialVersionUID: int = None
    __option: str = None
    __longOption: str = None
    __argName: str = None
    __description: str = None
    __required: bool = None
    __optionalArg: bool = None
    __argCount: int = None
    __type: type = None
    __values: List[str] = None
    __valuesep: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder0() -> "Builder":
        pass

    @staticmethod
    def builder1(option: str) -> "Builder":
        pass

    def __init__(
        self,
        constructorId: int,
        option: str,
        longOption: str,
        description: str,
        hasArg: bool,
        builder: "Builder",
    ) -> None:
        pass

    @staticmethod
    def Option1(option: str, description: str) -> "Option":
        pass

    @staticmethod
    def Option2(option: str, hasArg: bool, description: str) -> "Option":
        pass

    def acceptsArg(self) -> bool:
        pass

    def __add(self, value: str) -> None:
        pass

    def addValue(self, value: str) -> bool:
        pass

    def addValueForProcessing(self, value: str) -> None:
        pass

    def clearValues(self) -> None:
        pass

    def clone(self) -> Any:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getArgName(self) -> str:
        pass

    def getArgs(self) -> int:
        pass

    def getDescription(self) -> str:
        pass

    def getId(self) -> int:
        pass

    def getKey(self) -> str:
        pass

    def getLongOpt(self) -> str:
        pass

    def getOpt(self) -> str:
        pass

    def getType(self) -> object:
        pass

    def getValue0(self) -> str:
        pass

    def getValue1(self, index: int) -> str:
        pass

    def getValue2(self, defaultValue: str) -> str:
        pass

    def getValues(self) -> List[str]:
        pass

    def getValueSeparator(self) -> str:
        pass

    def getValuesList(self) -> List[str]:
        pass

    def hasArg(self) -> bool:
        pass

    def hasArgName(self) -> bool:
        pass

    def hasArgs(self) -> bool:
        pass

    def hashCode(self) -> int:
        pass

    def hasLongOpt(self) -> bool:
        pass

    def __hasNoValues(self) -> bool:
        pass

    def hasOptionalArg(self) -> bool:
        pass

    def hasValueSeparator(self) -> bool:
        pass

    def isRequired(self) -> bool:
        pass

    def __processValue(self, value: str) -> None:
        pass

    def requiresArg(self) -> bool:
        pass

    def setArgName(self, argName: str) -> None:
        pass

    def setArgs(self, num: int) -> None:
        pass

    def setDescription(self, description: str) -> None:
        pass

    def setLongOpt(self, longOpt: str) -> None:
        pass

    def setOptionalArg(self, optionalArg: bool) -> None:
        pass

    def setRequired(self, required: bool) -> None:
        pass

    def setType0(self, type_: type) -> None:
        pass

    def setType1(self, type_: Any) -> None:
        pass

    def setValueSeparator(self, sep: str) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __option: str = None
    __description: str = None
    __longOption: str = None
    __argName: str = None
    __required: bool = None
    __optionalArg: bool = None
    __argCount: int = None
    __type: type = None
    __valueSeparator: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, option: str) -> None:
        pass

    def argName(self, argName: str) -> "Builder":
        pass

    def build(self) -> "Option":
        pass

    def desc(self, description: str) -> "Builder":
        pass

    def hasArg0(self) -> "Builder":
        pass

    def hasArg1(self, hasArg: bool) -> "Builder":
        pass

    def hasArgs(self) -> "Builder":
        pass

    def longOpt(self, longOpt: str) -> "Builder":
        pass

    def numberOfArgs(self, numberOfArgs: int) -> "Builder":
        pass

    def option(self, option: str) -> "Builder":
        pass

    def optionalArg(self, isOptional: bool) -> "Builder":
        pass

    def required0(self) -> "Builder":
        pass

    def required1(self, required: bool) -> "Builder":
        pass

    def type_(self, type_: Type[Any]) -> "Builder":
        pass

    def valueSeparator0(self) -> "Builder":
        pass

    def valueSeparator1(self, sep: str) -> "Builder":
        pass

    # Class Methods End
