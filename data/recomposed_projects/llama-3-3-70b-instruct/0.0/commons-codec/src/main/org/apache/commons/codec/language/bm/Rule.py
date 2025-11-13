from __future__ import annotations

# Imports Begin
from typing import Dict, List
from enum import Enum
from typing import Sequence
from typing import Optional
import re
import re
from io import StringIO
import typing
from typing import List
from typing import NoReturn
from typing import Set
from typing import List, Optional
from typing import Union
from abc import ABC
from typing import Iterable
import io
from functools import total_ordering
from typing import Callable

# Imports End


class Rule:

    # Class Fields Begin
    ALL_STRINGS_RMATCHER: "RPattern" = None
    ALL: str = None
    __DOUBLE_QUOTE: str = None
    __HASH_INCLUDE: str = None
    __HASH_INCLUDE_LENGTH: int = None
    __RULES: Dict[NameType, Dict[RuleType, Dict[str, Dict[str, List[Rule]]]]] = None
    __lContext: "RPattern" = None
    __pattern: str = None
    __phoneme: "PhonemeExpr" = None
    __rContext: "RPattern" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __contains(chars: Sequence[str], input_: str) -> bool:
        pass

    @staticmethod
    def __createResourceName(nameType: "NameType", rt: "RuleType", lang: str) -> str:
        pass

    @staticmethod
    def __createScanner0(nameType: "NameType", rt: "RuleType", lang: str) -> re.Scanner:
        pass

    @staticmethod
    def __createScanner1(lang: str) -> re.Scanner:
        pass

    @staticmethod
    def __endsWith(input_: Sequence[str], suffix: Sequence[str]) -> bool:
        pass

    @staticmethod
    def getInstance0(
        nameType: "NameType", rt: "RuleType", langs: "Languages.LanguageSet"
    ) -> List[Rule]:
        pass

    @staticmethod
    def getInstance1(nameType: "NameType", rt: "RuleType", lang: str) -> List[Rule]:
        pass

    @staticmethod
    def getInstanceMap0(
        nameType: "NameType", rt: "RuleType", langs: "Languages.LanguageSet"
    ) -> Dict[str, List["Rule"]]:
        pass

    @staticmethod
    def getInstanceMap1(
        nameType: "NameType", rt: "RuleType", lang: str
    ) -> Dict[str, List["Rule"]]:
        pass

    @staticmethod
    def __parsePhoneme(ph: str) -> "Phoneme":
        pass

    @staticmethod
    def __parsePhonemeExpr(ph: str) -> "PhonemeExpr":
        pass

    @staticmethod
    def __parseRules(scanner: re.Scanner, location: str) -> Dict[str, List["Rule"]]:
        pass

    @staticmethod
    def __pattern(regex: str) -> "RPattern":
        pass

    @staticmethod
    def __startsWith(input_: Sequence[str], prefix: Sequence[str]) -> bool:
        pass

    @staticmethod
    def __stripQuotes(str_: str) -> str:
        pass

    def __init__(
        self, pattern: str, lContext: str, rContext: str, phoneme: "PhonemeExpr"
    ) -> None:
        pass

    def getLContext(self) -> "RPattern":
        pass

    def getPattern(self) -> str:
        pass

    def getPhoneme(self) -> "PhonemeExpr":
        pass

    def getRContext(self) -> "RPattern":
        pass

    def patternAndContextMatches(self, input_: Sequence[str], i: int) -> bool:
        pass

    # Class Methods End


class PhonemeExpr(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getPhonemes(self) -> Iterable["Phoneme"]:
        pass

    # Class Methods End


class Phoneme(PhonemeExpr):

    # Class Fields Begin
    __phonemeText: io.StringIO = None
    __languages: "Languages.LanguageSet" = None
    COMPARATOR: Callable[[Phoneme, Phoneme], int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        phonemeText: str,
        languages: "Languages.LanguageSet",
        phonemeRight: "Phoneme",
    ) -> None:
        pass

    @staticmethod
    def Phoneme0(phonemeLeft: "Phoneme", phonemeRight: "Phoneme") -> "Phoneme":
        pass

    @staticmethod
    def Phoneme1(
        phonemeLeft: "Phoneme",
        phonemeRight: "Phoneme",
        languages: "Languages.LanguageSet",
    ) -> "Phoneme":
        pass

    def append(self, str_: Union[str, bytes]) -> "Phoneme":
        pass

    def getLanguages(self) -> "Languages.LanguageSet":
        pass

    def getPhonemes(self) -> Iterable[Phoneme]:
        pass

    def getPhonemeText(self) -> Sequence[str]:
        pass

    def join(self, right: "Phoneme") -> "Phoneme":
        pass

    def mergeWithLanguage(self, lang: "LanguageSet") -> "Phoneme":
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class PhonemeList(PhonemeExpr):

    # Class Fields Begin
    __phonemes: List["Phoneme"] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, phonemes: List[Phoneme]) -> None:
        pass

    def getPhonemes(self) -> List[Phoneme]:
        pass

    # Class Methods End


class RPattern(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def isMatch(self, input_: Union[str, bytes]) -> bool:
        pass

    # Class Methods End
