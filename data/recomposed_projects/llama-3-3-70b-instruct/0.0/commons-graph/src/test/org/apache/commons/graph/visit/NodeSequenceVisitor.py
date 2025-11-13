from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List

# Imports End


class NodeSequenceVisitor:

    # Class Fields Begin
    __vertices: List["BaseLabeledVertex"] = None
    # Class Fields End

    # Class Methods Begin
    def discoverVertex(self, vertex: "BaseLabeledVertex") -> "VisitState":
        pass

    def onCompleted(self) -> List["BaseLabeledVertex"]:
        pass

    # Class Methods End
