from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Any
import io

# Imports End


class BaseObject(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def toString(self) -> str:
        pass

    def _toStringAppendFields(self, builder: list) -> None:
        pass

    # Class Methods End
