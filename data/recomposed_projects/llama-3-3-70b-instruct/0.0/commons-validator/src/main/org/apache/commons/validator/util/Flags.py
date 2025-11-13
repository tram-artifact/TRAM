from __future__ import annotations

# Imports Begin
from copy import deepcopy
import copy
from typing import Any
import io

# Imports End


class Flags:

    # Class Fields Begin
    __serialVersionUID: int = None
    __flags: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, flags: int) -> None:
        pass

    def getFlags(self) -> int:
        pass

    def isOn(self, flag: int) -> bool:
        pass

    def isOff(self, flag: int) -> bool:
        pass

    def turnOn(self, flag: int) -> None:
        pass

    def turnOff(self, flag: int) -> None:
        pass

    def turnOffAll(self) -> None:
        pass

    def clear(self) -> None:
        pass

    def turnOnAll(self) -> None:
        pass

    def clone(self) -> object:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
