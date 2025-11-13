from __future__ import annotations

# Imports Begin
import codecs
from typing import Optional

# Imports End


class Charsets:

    # Class Fields Begin
    UTF_16BE: codecs.CodecInfo = None
    UTF_16LE: codecs.CodecInfo = None
    UTF_8: codecs.CodecInfo = None
    ISO_8859_1: codecs.CodecInfo = None
    US_ASCII: str = None
    UTF_16: codecs.CodecInfo = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def toCharset0(charset: str) -> str:
        pass

    @staticmethod
    def toCharset1(charset: str) -> str:
        pass

    # Class Methods End
