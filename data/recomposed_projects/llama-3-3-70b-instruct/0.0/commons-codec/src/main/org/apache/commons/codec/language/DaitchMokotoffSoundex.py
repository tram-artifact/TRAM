from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Dict, List
import re
from typing import TextIO
from typing import List
from typing import NoReturn
import unicodedata
import io
from typing import Any
from typing import Union, List, Set
from typing import Set
from collections import OrderedDict
from typing import List, Any

# Imports End


class DaitchMokotoffSoundex(StringEncoder):

    # Class Fields Begin
    __COMMENT: str = None
    __DOUBLE_QUOTE: str = None
    __MULTILINE_COMMENT_END: str = None
    __MULTILINE_COMMENT_START: str = None
    __RESOURCE_FILE: str = None
    __MAX_LENGTH: int = None
    __RULES: Dict[str, List["Rule"]] = None
    __FOLDINGS: Dict[str, str] = None
    __folding: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __parseRules(
        scanner: TextIO,
        location: str,
        ruleMapping: Dict[str, List[Rule]],
        asciiFoldings: Dict[str, str],
    ) -> None:
        pass

    @staticmethod
    def __stripQuotes(str_: str) -> str:
        pass

    def __init__(self, folding: bool) -> None:
        pass

    @staticmethod
    def DaitchMokotoffSoundex1() -> "DaitchMokotoffSoundex":
        pass

    def __cleanup(self, input_: str) -> str:
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, source: str) -> str:
        pass

    def soundex0(self, source: str) -> str:
        pass

    def __soundex1(self, source: str, branching: bool) -> List[str]:
        pass

    # Class Methods End


class Branch:

    # Class Fields Begin
    __builder: io.StringIO = None
    __cachedString: str = None
    __lastReplacement: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def createBranch(self) -> "Branch":
        pass

    def equals(self, other: Any) -> bool:
        pass

    def finish(self) -> None:
        pass

    def hashCode(self) -> int:
        pass

    def processNextReplacement(self, replacement: str, forceAppend: bool) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class Rule:

    # Class Fields Begin
    __pattern: str = None
    __replacementAtStart: List[str] = None
    __replacementBeforeVowel: List[str] = None
    __replacementDefault: List[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        pattern: str,
        replacementAtStart: str,
        replacementBeforeVowel: str,
        replacementDefault: str,
    ) -> None:
        pass

    def getPatternLength(self) -> int:
        pass

    def getReplacements(self, context: str, atStart: bool) -> List[str]:
        pass

    def __isVowel(self, ch: str) -> bool:
        pass

    def matches(self, context: str) -> bool:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
