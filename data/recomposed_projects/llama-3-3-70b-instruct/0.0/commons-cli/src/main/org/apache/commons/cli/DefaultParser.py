from __future__ import annotations

# Imports Begin
from typing import List
from typing import Optional
from copy import deepcopy
from typing import Dict
from typing import Iterator, Any
import numbers
from src.main.org.apache.commons.cli.CommandLineParser import CommandLineParser

# Imports End


class DefaultParser(CommandLineParser):

    # Class Fields Begin
    _cmd: "CommandLine" = None
    _options: "Options" = None
    _stopAtNonOption: bool = None
    _currentToken: str = None
    _currentOption: "Option" = None
    _skipParsing: bool = None
    _expectedOpts: list = None
    __allowPartialMatching: bool = None
    __stripLeadingAndTrailingQuotes: Optional[bool] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder() -> "Builder":
        pass

    def __init__(
        self,
        constructorId: int,
        allowPartialMatching: bool,
        stripLeadingAndTrailingQuotes: Optional[bool],
    ) -> None:
        pass

    def __checkRequiredArgs(self) -> None:
        pass

    def _checkRequiredOptions(self) -> None:
        pass

    def __getLongPrefix(self, token: str) -> str:
        pass

    def __getMatchingLongOptions(self, token: str) -> List[str]:
        pass

    def _handleConcatenatedOptions(self, token: str) -> None:
        pass

    def __handleLongOption(self, token: str) -> None:
        pass

    def __handleLongOptionWithEqual(self, token: str) -> None:
        pass

    def __handleLongOptionWithoutEqual(self, token: str) -> None:
        pass

    def __handleOption(self, option: "Option") -> None:
        pass

    def __handleProperties(self, properties: Dict[str, str]) -> None:
        pass

    def __handleShortAndLongOption(self, token: str) -> None:
        pass

    def __handleToken(self, token: str) -> None:
        pass

    def __handleUnknownToken(self, token: str) -> None:
        pass

    def __isArgument(self, token: str) -> bool:
        pass

    def __isJavaProperty(self, token: str) -> bool:
        pass

    def __isLongOption(self, token: str) -> bool:
        pass

    def __isNegativeNumber(self, token: str) -> bool:
        pass

    def __isOption(self, token: str) -> bool:
        pass

    def __isShortOption(self, token: str) -> bool:
        pass

    def parse0(self, options: "Options", arguments: List[str]) -> "CommandLine":
        pass

    def parse1(
        self, options: "Options", arguments: List[str], stopAtNonOption: bool
    ) -> "CommandLine":
        pass

    def parse2(
        self, options: "Options", arguments: List[str], properties: Dict[str, str]
    ) -> "CommandLine":
        pass

    def parse3(
        self,
        options: "Options",
        arguments: list[str],
        properties: Dict[str, str],
        stopAtNonOption: bool,
    ) -> "CommandLine":
        pass

    def __stripLeadingAndTrailingQuotesDefaultOff(self, token: str) -> str:
        pass

    def __stripLeadingAndTrailingQuotesDefaultOn(self, token: str) -> str:
        pass

    def __updateRequiredOptions(self, option: "Option") -> None:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __allowPartialMatching: bool = None
    __stripLeadingAndTrailingQuotes: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def build(self) -> "DefaultParser":
        pass

    def setAllowPartialMatching(self, allowPartialMatching: bool) -> "Builder":
        pass

    def setStripLeadingAndTrailingQuotes(
        self, stripLeadingAndTrailingQuotes: Optional[bool]
    ) -> "Builder":
        pass

    # Class Methods End
