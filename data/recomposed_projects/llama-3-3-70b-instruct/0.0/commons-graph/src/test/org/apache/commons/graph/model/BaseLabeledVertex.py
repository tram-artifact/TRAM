from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Optional
from typing import Any

# Imports End


class BaseLabeledVertex:

    # Class Fields Begin
    __serialVersionUID: int = None
    __label: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, label: str) -> None:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getLabel(self) -> str:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
