from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import TypeVar, Generic

# Imports End


class BaseWeightedEdge:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def map_(self, edge: Generic[TypeVar("W")]) -> float:
        pass

    # Class Methods End
