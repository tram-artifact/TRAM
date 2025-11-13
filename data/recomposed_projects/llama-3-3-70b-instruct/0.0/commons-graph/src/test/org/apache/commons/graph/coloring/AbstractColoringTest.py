from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Any
import random
from typing import Dict
from typing import Set
import typing

# Imports End


class AbstractColoringTest(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _checkColoring(
        self,
        g: Generic[TypeVar("V"), TypeVar("E")],
        coloredVertices: Generic[TypeVar("V"), TypeVar("C")],
    ) -> None:
        pass

    def _createColorMap(self, numColor: int) -> Dict[int, str]:
        pass

    def _createColorsList(self, colorNumber: int) -> typing.Set[int]:
        pass

    # Class Methods End
