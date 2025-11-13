from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from src.main.org.apache.commons.codec.Decoder import Decoder

# Imports End


class BinaryDecoder(Decoder, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def decode(self, source: bytes) -> bytes:
        pass

    # Class Methods End
