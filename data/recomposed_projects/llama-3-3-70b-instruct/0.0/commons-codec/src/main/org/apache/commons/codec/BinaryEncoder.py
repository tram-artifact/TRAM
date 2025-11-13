from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from src.main.org.apache.commons.codec.Encoder import Encoder

# Imports End


class BinaryEncoder(Encoder, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def encode(self, source: bytes) -> bytes:
        pass

    # Class Methods End
