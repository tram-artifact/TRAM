from __future__ import annotations

# Imports Begin
from typing import Dict
from typing import Union
from typing import Any
from typing import Iterator

# Imports End


class ValidatorResult:

    # Class Fields Begin
    __serialVersionUID: int = None
    _hAction: Dict[str, "ResultStatus"] = None
    _field: "Field" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, field: "Field") -> None:
        pass

    def add0(self, validatorName: str, result: bool) -> None:
        pass

    def add1(self, validatorName: str, result: bool, value: Any) -> None:
        pass

    def containsAction(self, validatorName: str) -> bool:
        pass

    def isValid(self, validatorName: str) -> bool:
        pass

    def getResult(self, validatorName: str) -> object:
        pass

    def getActions(self) -> Iterator[str]:
        pass

    def getActionMap(self) -> Dict[str, "ResultStatus"]:
        pass

    def getField(self) -> "Field":
        pass

    # Class Methods End


class ResultStatus:

    # Class Fields Begin
    __serialVersionUID: int = None
    __valid: bool = None
    __result: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        result: object,
        ignored: "ValidatorResult",
        valid: bool,
    ) -> None:
        pass

    @staticmethod
    def ResultStatus0(
        ignored: "ValidatorResult", valid: bool, result: object
    ) -> "ResultStatus":
        pass

    def isValid(self) -> bool:
        pass

    def setValid(self, valid: bool) -> None:
        pass

    def getResult(self) -> object:
        pass

    def setResult(self, result: object) -> None:
        pass

    # Class Methods End
