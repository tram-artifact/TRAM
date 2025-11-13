from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Optional
from typing import Any
from typing import TypeVar, Generic
from src.test.org.apache.commons.graph.model.BaseLabeledEdge import BaseLabeledEdge

# Imports End


class BaseLabeledWeightedEdge(BaseLabeledEdge):

    # Class Fields Begin
    __serialVersionUID: int = None
    __weight: float = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, label: str, weight: float) -> None:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getWeight(self) -> float:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
