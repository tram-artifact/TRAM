from __future__ import annotations

# Imports Begin
import copy
import io

# Imports End


class Msg:

    # Class Fields Begin
    __serialVersionUID: int = None
    _bundle: str = None
    _key: str = None
    _name: str = None
    _resource: bool = None
    # Class Fields End

    # Class Methods Begin
    def getBundle(self) -> str:
        pass

    def setBundle(self, bundle: str) -> None:
        pass

    def getName(self) -> str:
        pass

    def setName(self, name: str) -> None:
        pass

    def getKey(self) -> str:
        pass

    def setKey(self, key: str) -> None:
        pass

    def isResource(self) -> bool:
        pass

    def setResource(self, resource: bool) -> None:
        pass

    def clone(self) -> object:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
