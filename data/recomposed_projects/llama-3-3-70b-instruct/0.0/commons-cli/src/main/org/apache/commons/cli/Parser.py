from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import List
from typing import Dict
from typing import Iterator
from typing import List, Iterator
from typing import Iterator, Any
from copy import deepcopy
from src.main.org.apache.commons.cli.CommandLineParser import CommandLineParser

# Imports End


class Parser(CommandLineParser, ABC):

    # Class Fields Begin
    _cmd: "CommandLine" = None
    __options: "Options" = None
    __requiredOptions: list = None
    # Class Fields End

    # Class Methods Begin
    def _checkRequiredOptions(self) -> None:
        pass

    def _flatten(
        self, opts: "Options", arguments: List[str], stopAtNonOption: bool
    ) -> List[str]:
        pass

    def _getOptions(self) -> "Options":
        pass

    def _getRequiredOptions(self) -> list:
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
        arguments: List[str],
        properties: Dict[str, str],
        stopAtNonOption: bool,
    ) -> "CommandLine":
        pass

    def processArgs(self, opt: "Option", iter_: Iterator[str]) -> None:
        pass

    def _processOption(self, arg: str, iter_: Iterator[str]) -> None:
        pass

    def _processProperties(self, properties: Dict[str, str]) -> None:
        pass

    def _setOptions(self, options: "Options") -> None:
        pass

    def __updateRequiredOptions(self, opt: "Option") -> None:
        pass

    # Class Methods End
