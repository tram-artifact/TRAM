from __future__ import annotations

# Imports Begin
from typing import List
from typing import Iterator
from src.main.org.apache.commons.cli.Parser import Parser

# Imports End


class PosixParser(Parser):

    # Class Fields Begin
    __tokens: List[str] = None
    __eatTheRest: bool = None
    __currentOption: "Option" = None
    __options: "Options" = None
    # Class Fields End

    # Class Methods Begin
    def _burstToken(self, token: str, stopAtNonOption: bool) -> None:
        pass

    def _flatten(
        self, options: "Options", arguments: List[str], stopAtNonOption: bool
    ) -> List[str]:
        pass

    def __gobble(self, iter_: Iterator[str]) -> None:
        pass

    def __init(self) -> None:
        pass

    def __processNonOptionToken(self, value: str, stopAtNonOption: bool) -> None:
        pass

    def __processOptionToken(self, token: str, stopAtNonOption: bool) -> None:
        pass

    # Class Methods End
