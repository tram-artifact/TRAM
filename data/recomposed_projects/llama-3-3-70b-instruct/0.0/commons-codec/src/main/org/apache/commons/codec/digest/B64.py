from __future__ import annotations

# Imports Begin
import struct
import io
import random

# Imports End


class B64:

    # Class Fields Begin
    B64T_STRING: str = None
    B64T_ARRAY: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def b64from24bit(
        b2: int, b1: int, b0: int, outLen: int, buffer: io.StringIO
    ) -> None:
        pass

    @staticmethod
    def getRandomSalt(num: int, random: random.Random) -> str:
        pass

    # Class Methods End
