from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from src.main.org.apache.commons.codec.Decoder import Decoder

# Imports End


class StringDecoder(Decoder, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def decode(self, source: str) -> str:
        pass

    # Class Methods End
