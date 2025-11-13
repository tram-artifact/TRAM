from __future__ import annotations

# Imports Begin
from typing import List
from enum import Enum
from typing import Dict
import re
from io import StringIO
from typing import NoReturn
import typing
from typing import Set

# Imports End


class Lang:

    # Class Fields Begin
    __LANGUAGE_RULES_RN: str = None
    __languages: "Languages" = None
    __rules: List[LangRule] = None
    __Langs: Dict[NameType, Lang] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def instance(nameType: "NameType") -> "Lang":
        pass

    @staticmethod
    def loadFromResource(
        languageRulesResourceName: str, languages: "Languages"
    ) -> "Lang":
        pass

    def __init__(self, rules: List[LangRule], languages: "Languages") -> None:
        pass

    def guessLanguage(self, text: str) -> str:
        pass

    def guessLanguages(self, input_: str) -> "Languages.LanguageSet":
        pass

    # Class Methods End


class LangRule:

    # Class Fields Begin
    __acceptOnMatch: bool = None
    __languages: Set[str] = None
    __pattern: re.Pattern = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, pattern: re.Pattern, languages: Set[str], acceptOnMatch: bool
    ) -> None:
        pass

    def matches(self, txt: str) -> bool:
        pass

    # Class Methods End
