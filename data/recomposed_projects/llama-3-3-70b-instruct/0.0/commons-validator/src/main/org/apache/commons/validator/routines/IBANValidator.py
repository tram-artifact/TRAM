from __future__ import annotations

# Imports Begin
from typing import List
from typing import Dict
from typing import Dict
from concurrent.futures import ThreadPoolExecutor

# Imports End


class IBANValidator:

    # Class Fields Begin
    __DEFAULT_FORMATS: List["Validator"] = None
    DEFAULT_IBAN_VALIDATOR: "IBANValidator" = None
    __formatValidators: Dict[str, "Validator"] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "IBANValidator":
        pass

    def __init__(self, formatMap: List[Validator]) -> None:
        pass

    @staticmethod
    def IBANValidator1() -> "IBANValidator":
        pass

    def __createValidators(self, formatMap: List[Validator]) -> Dict[str, "Validator"]:
        pass

    def isValid(self, code: str) -> bool:
        pass

    def hasValidator(self, code: str) -> bool:
        pass

    def getDefaultValidators(self) -> List[Validator]:
        pass

    def getValidator(self, code: str) -> "Validator":
        pass

    def setValidator0(self, validator: "Validator") -> "Validator":
        pass

    def setValidator1(self, countryCode: str, length: int, format_: str) -> "Validator":
        pass

    # Class Methods End


class Validator:

    # Class Fields Begin
    __MIN_LEN: int = None
    __MAX_LEN: int = None
    countryCode: str = None
    validator: "RegexValidator" = None
    lengthOfIBAN: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, cc: str, len_: int, format_: str) -> None:
        pass

    # Class Methods End
