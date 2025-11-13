from __future__ import annotations

# Imports Begin
import copy
import io

# Imports End


class Arg:

    # Class Fields Begin
    __serialVersionUID: int = None
    _bundle: str = None
    _key: str = None
    _name: str = None
    _position: int = None
    _resource: bool = None
    # Class Fields End

    # Class Methods Begin
    def clone(self) -> object:
        pass

    def getBundle(self) -> str:
        pass

    def getKey(self) -> str:
        pass

    def getName(self) -> str:
        pass

    def getPosition(self) -> int:
        pass

    def isResource(self) -> bool:
        pass

    def setBundle(self, bundle: str) -> None:
        pass

    def setKey(self, key: str) -> None:
        pass

    def setName(self, name: str) -> None:
        pass

    def setPosition(self, position: int) -> None:
        pass

    def setResource(self, resource: bool) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
