from __future__ import annotations

# Imports Begin
import unittest
import pytest
from urllib.parse import urljoin, urlparse
from pathlib import Path
import os

# Imports End


class TestGenericObjectPoolClassLoaders:

    # Class Fields Begin
    __BASE_URL: str = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End


class CustomClassLoader:

    # Class Fields Begin
    __n: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, n: int) -> None:
        pass

    def findResource(self, name: str) -> str:
        pass

    # Class Methods End
