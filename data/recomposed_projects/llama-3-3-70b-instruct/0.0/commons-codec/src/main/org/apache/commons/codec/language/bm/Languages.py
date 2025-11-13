from __future__ import annotations

# Imports Begin
from enum import Enum
from typing import Dict
from typing import Set
import typing
import re
from io import StringIO
from abc import ABC
from typing import Callable
from typing import Any, Union

# Imports End


class Languages:

    # Class Fields Begin
    ANY: str = None
    __LANGUAGES: Dict[NameType, Languages] = None
    __languages: Set[str] = None
    NO_LANGUAGES: "LanguageSet" = None
    ANY_LANGUAGE: "LanguageSet" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance0(nameType: "NameType") -> "Languages":
        pass

    @staticmethod
    def getInstance1(languagesResourceName: str) -> "Languages":
        pass

    @staticmethod
    def __langResourceName(nameType: "NameType") -> str:
        pass

    def __init__(self, languages: Set[str]) -> None:
        pass

    def getLanguages(self) -> Set[str]:
        pass

    # Class Methods End


class LanguageSet(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def from_(langs: Set[str]) -> "LanguageSet":
        pass

    def contains(self, language: str) -> bool:
        pass

    def getAny(self) -> str:
        pass

    def isEmpty(self) -> bool:
        pass

    def isSingleton(self) -> bool:
        pass

    def restrictTo(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def merge(self, other: "LanguageSet") -> "LanguageSet":
        pass

    # Class Methods End


class AnyLanguage(LanguageSet):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def contains(self, language: str) -> bool:
        pass

    def getAny(self) -> str:
        pass

    def isEmpty(self) -> bool:
        pass

    def isSingleton(self) -> bool:
        pass

    def restrictTo(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def merge(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class NoLanguage(LanguageSet):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def contains(self, language: str) -> bool:
        pass

    def getAny(self) -> str:
        pass

    def isEmpty(self) -> bool:
        pass

    def isSingleton(self) -> bool:
        pass

    def restrictTo(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def merge(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class SomeLanguages(LanguageSet):

    # Class Fields Begin
    __languages: Set[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, languages: Set[str]) -> None:
        pass

    def contains(self, language: str) -> bool:
        pass

    def getAny(self) -> str:
        pass

    def getLanguages(self) -> Set[str]:
        pass

    def isEmpty(self) -> bool:
        pass

    def isSingleton(self) -> bool:
        pass

    def restrictTo(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def merge(self, other: "LanguageSet") -> "LanguageSet":
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
