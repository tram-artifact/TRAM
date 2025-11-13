from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from abc import ABC
from typing import Any

# Imports End


class AbstractCaverphone(StringEncoder, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def encode(self, source: Any) -> Any:
        pass

    def isEncodeEqual(self, str1: str, str2: str) -> bool:
        pass

    # Class Methods End
