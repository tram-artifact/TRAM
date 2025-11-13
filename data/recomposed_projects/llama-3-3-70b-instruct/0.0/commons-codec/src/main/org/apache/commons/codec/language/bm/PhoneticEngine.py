from __future__ import annotations

# Imports Begin
from enum import Enum
from typing import Dict, Set
from typing import Iterable
import io
from typing import Iterator
from typing import NoReturn
from typing import Dict, List
from typing import List
from typing import Set
from collections import OrderedDict
from typing import Sequence
from typing import Union

# Imports End


class PhoneticEngine:

    # Class Fields Begin
    __NAME_PREFIXES: Dict[NameType, Set[str]] = None
    __DEFAULT_MAX_PHONEMES: int = None
    __lang: "Lang" = None
    __nameType: "NameType" = None
    __ruleType: "RuleType" = None
    __concat: bool = None
    __maxPhonemes: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __join(strings: Iterable[str], sep: str) -> str:
        pass

    @staticmethod
    def PhoneticEngine0(
        nameType: "NameType", ruleType: "RuleType", concat: bool
    ) -> "PhoneticEngine":
        pass

    def __init__(
        self, nameType: "NameType", ruleType: "RuleType", concat: bool, maxPhonemes: int
    ) -> None:
        pass

    def __applyFinalRules(
        self, phonemeBuilder: "PhonemeBuilder", finalRules: Dict[str, List[Rule]]
    ) -> "PhonemeBuilder":
        pass

    def encode0(self, input_: str) -> str:
        pass

    def encode1(self, input_: str, languageSet: "Languages.LanguageSet") -> str:
        pass

    def getLang(self) -> "Lang":
        pass

    def getNameType(self) -> "NameType":
        pass

    def getRuleType(self) -> "RuleType":
        pass

    def isConcat(self) -> bool:
        pass

    def getMaxPhonemes(self) -> int:
        pass

    # Class Methods End


class PhonemeBuilder:

    # Class Fields Begin
    __phonemes: set = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def empty(languages: "Languages.LanguageSet") -> "PhonemeBuilder":
        pass

    def __init__(
        self, constructorId: int, phonemes: set, phoneme: "Rule.Phoneme"
    ) -> None:
        pass

    def append(self, str_: Sequence[str]) -> None:
        pass

    def apply(self, phonemeExpr: "Rule.PhonemeExpr", maxPhonemes: int) -> None:
        pass

    def getPhonemes(self) -> set:
        pass

    def makeString(self) -> str:
        pass

    # Class Methods End


class RulesApplication:

    # Class Fields Begin
    __finalRules: Dict[str, List["Rule"]] = None
    __input: Union[str, bytes] = None
    __phonemeBuilder: "PhonemeBuilder" = None
    __i: int = None
    __maxPhonemes: int = None
    __found: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        finalRules: Dict[str, List["Rule"]],
        input_: Sequence[str],
        phonemeBuilder: "PhonemeBuilder",
        i: int,
        maxPhonemes: int,
    ) -> None:
        pass

    def getI(self) -> int:
        pass

    def getPhonemeBuilder(self) -> "PhonemeBuilder":
        pass

    def invoke(self) -> "RulesApplication":
        pass

    def isFound(self) -> bool:
        pass

    # Class Methods End
