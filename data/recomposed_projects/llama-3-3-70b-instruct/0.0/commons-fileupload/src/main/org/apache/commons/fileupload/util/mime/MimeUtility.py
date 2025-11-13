from __future__ import annotations

# Imports Begin
from typing import Dict
import io
from typing import Union
from io import BytesIO
import numpy as np
import codecs
from typing import Optional

# Imports End


class MimeUtility:

    # Class Fields Begin
    __US_ASCII_CHARSET: str = None
    __BASE64_ENCODING_MARKER: str = None
    __QUOTEDPRINTABLE_ENCODING_MARKER: str = None
    __ENCODED_TOKEN_MARKER: str = None
    __ENCODED_TOKEN_FINISHER: str = None
    __LINEAR_WHITESPACE: str = None
    __MIME2JAVA: Dict[str, str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    @staticmethod
    def decodeText(text: str) -> str:
        pass

    @staticmethod
    def __decodeWord(word: str) -> str:
        pass

    @staticmethod
    def __javaCharset(charset: str) -> str:
        pass

    # Class Methods End
