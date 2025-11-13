from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import TypeVar, Generic
from typing import List

# Imports End


class GraphUtils:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def buildBipartedGraph(
        nVertices: int, g: Generic[TypeVar("Vertex"), TypeVar("Edge")]
    ) -> None:
        pass

    @staticmethod
    def buildCompleteGraph(nVertices: int, g: Generic) -> None:
        pass

    @staticmethod
    def buildCrownGraph(
        nVertices: int, g: Generic[TypeVar("Vertex"), TypeVar("Edge")]
    ) -> None:
        pass

    @staticmethod
    def buildSudokuGraph(
        sudoku: Generic[TypeVar("Vertex"), TypeVar("Edge")]
    ) -> List[List[BaseLabeledVertex]]:
        pass

    def __init__(self) -> None:
        pass

    # Class Methods End
