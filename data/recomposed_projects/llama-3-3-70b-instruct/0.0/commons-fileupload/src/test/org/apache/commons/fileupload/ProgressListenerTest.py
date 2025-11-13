from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Optional
from src.main.org.apache.commons.fileupload.ProgressListener import ProgressListener

# Imports End


class ProgressListenerTest:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    # Class Methods End

    pass


class ProgressListenerImpl(ProgressListener):

    # Class Fields Begin
    __expectedContentLength: int = None
    __expectedItems: int = None
    __bytesRead: Optional[int] = None
    __items: Optional[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pContentLength: int, pItems: int) -> None:
        pass

    def update(self, pBytesRead: int, pContentLength: int, pItems: int) -> None:
        pass

    def checkFinished(self) -> None:
        pass

    # Class Methods End
