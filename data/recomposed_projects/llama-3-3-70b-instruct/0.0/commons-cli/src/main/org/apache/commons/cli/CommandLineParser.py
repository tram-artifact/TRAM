from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import List

# Imports End


class CommandLineParser(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def parse0(self, options: "Options", arguments: List[str]) -> "CommandLine":
        pass

    def parse1(
        self, options: "Options", arguments: List[str], stopAtNonOption: bool
    ) -> "CommandLine":
        pass

    # Class Methods End
