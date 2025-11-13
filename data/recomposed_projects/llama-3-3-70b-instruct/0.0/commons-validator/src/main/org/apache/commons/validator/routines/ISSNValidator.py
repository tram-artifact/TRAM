from __future__ import annotations

# Imports Begin
import re
from typing import Any
from typing import Union

# Imports End


class ISSNValidator:

    # Class Fields Begin
    __serialVersionUID: int = None
    __ISSN_REGEX: str = None
    __ISSN_LEN: int = None
    __ISSN_PREFIX: str = None
    __EAN_ISSN_REGEX: str = None
    __EAN_ISSN_LEN: int = None
    __VALIDATOR: "CodeValidator" = None
    __EAN_VALIDATOR: "CodeValidator" = None
    __ISSN_VALIDATOR: "ISSNValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "ISSNValidator":
        pass

    def validateEan(self, code: str) -> Any:
        pass

    def isValid(self, code: str) -> bool:
        pass

    def validate(self, code: str) -> object:
        pass

    def convertToEAN13(self, issn: str, suffix: str) -> str:
        pass

    def extractFromEAN13(self, ean13: str) -> str:
        pass

    # Class Methods End
