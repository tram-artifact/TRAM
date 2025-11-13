from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Any

# Imports End


class BeiderMorseEncoder(StringEncoder):

    # Class Fields Begin
    __engine: "PhoneticEngine" = None
    # Class Fields End

    # Class Methods Begin
    def encode0(self, source: Any) -> Any:
        pass

    def encode1(self, source: str) -> str:
        pass

    def getNameType(self) -> "NameType":
        pass

    def getRuleType(self) -> "RuleType":
        pass

    def isConcat(self) -> bool:
        pass

    def setConcat(self, concat: bool) -> None:
        pass

    def setNameType(self, nameType: "NameType") -> None:
        pass

    def setRuleType(self, ruleType: "RuleType") -> None:
        pass

    def setMaxPhonemes(self, maxPhonemes: int) -> None:
        pass

    # Class Methods End
