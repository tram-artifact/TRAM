from __future__ import annotations

# Imports Begin
from typing import Dict
from typing import Any
from typing import Set
from typing import Dict, Any
from typing import Iterator

# Imports End


class ValidatorResults:

    # Class Fields Begin
    __serialVersionUID: int = None
    _hResults: Dict[str, "ValidatorResult"] = None
    # Class Fields End

    # Class Methods Begin
    def merge(self, results: "ValidatorResults") -> None:
        pass

    def add0(self, field: "Field", validatorName: str, result: bool) -> None:
        pass

    def add1(
        self, field: "Field", validatorName: str, result: bool, value: Any
    ) -> None:
        pass

    def clear(self) -> None:
        pass

    def isEmpty(self) -> bool:
        pass

    def getValidatorResult(self, key: str) -> "ValidatorResult":
        pass

    def getPropertyNames(self) -> Set[str]:
        pass

    def getResultValueMap(self) -> Dict[str, Any]:
        pass

    # Class Methods End
