from __future__ import annotations

# Imports Begin
import unittest
import pytest
from io import StringIO
import csv

# Imports End


class LexerTest(unittest.TestCase):

    # Class Fields Begin
    __formatWithEscaping: "CSVFormat" = None
    # Class Fields End

    # Class Methods Begin
    def __createLexer(self, input_: str, format_: "CSVFormat") -> "Lexer":
        pass

    def setUp(self) -> None:
        pass

    def testEscapingAtEOF_test0_decomposed(self) -> None:
        pass

    def testIsMetaCharCommentStart_test0_decomposed(self) -> None:
        pass

    def testReadEscapeBackspace_test0_decomposed(self) -> None:
        pass

    def testReadEscapeFF_test0_decomposed(self) -> None:
        pass

    # Class Methods End
