from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Iterable, Tuple
import itertools
from typing import List
from typing import Any
import csv
from typing import Optional
from typing import Iterable, Tuple
from enum import Enum

# Imports End


class CSVDuplicateHeaderTest:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def duplicateHeaderAllowsMissingColumnsNamesData() -> Iterable[Tuple]:
        pass

    @staticmethod
    def duplicateHeaderData() -> (
        Iterable[Tuple[DuplicateHeaderMode, bool, bool, list[str], bool]]
    ):
        pass

    # Class Methods End
