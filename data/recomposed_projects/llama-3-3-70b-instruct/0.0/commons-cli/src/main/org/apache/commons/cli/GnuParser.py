from __future__ import annotations

# Imports Begin
from typing import List
from copy import deepcopy
from src.main.org.apache.commons.cli.Parser import Parser

# Imports End


class GnuParser(Parser):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def _flatten(
        self, options: "Options", arguments: List[str], stopAtNonOption: bool
    ) -> List[str]:
        pass

    # Class Methods End
