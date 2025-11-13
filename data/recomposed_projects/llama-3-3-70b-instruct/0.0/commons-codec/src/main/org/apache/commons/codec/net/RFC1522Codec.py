from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Optional
import codecs
import io
from typing import Union

# Imports End


class RFC1522Codec(ABC):

    # Class Fields Begin
    _SEP: str = None
    _POSTFIX: str = None
    _PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def _encodeText0(self, text: str, charset: str) -> str:
        pass

    def _encodeText1(self, text: str, charsetName: str) -> str:
        pass

    def _decodeText(self, text: str) -> str:
        pass

    def _getEncoding(self) -> str:
        pass

    def _doEncoding(self, bytes_: bytes) -> bytes:
        pass

    def _doDecoding(self, bytes_: bytes) -> bytes:
        pass

    # Class Methods End
