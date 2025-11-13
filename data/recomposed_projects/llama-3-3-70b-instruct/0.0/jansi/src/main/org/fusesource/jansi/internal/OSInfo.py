from __future__ import annotations

# Imports Begin
from typing import Dict
import sys
import ctypes
import subprocess
import io
from io import BytesIO
import numpy as np
import re

# Imports End


class OSInfo:

    # Class Fields Begin
    X86: str = None
    X86_64: str = None
    IA64_32: str = None
    IA64: str = None
    PPC: str = None
    PPC64: str = None
    ARM64: str = None
    __archMapping: Dict[str, str] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def main(args: list[str]) -> None:
        pass

    @staticmethod
    def getNativeLibFolderPathForCurrentOS() -> str:
        pass

    @staticmethod
    def getOSName() -> str:
        pass

    @staticmethod
    def isAndroid() -> bool:
        pass

    @staticmethod
    def isAlpine() -> bool:
        pass

    @staticmethod
    def getHardwareName() -> str:
        pass

    @staticmethod
    def __readFully(in_: io.BytesIO) -> str:
        pass

    @staticmethod
    def resolveArmArchType() -> str:
        pass

    @staticmethod
    def getArchName() -> str:
        pass

    @staticmethod
    def translateOSNameToFolderName(osName: str) -> str:
        pass

    @staticmethod
    def translateArchNameToFolderName(archName: str) -> str:
        pass

    # Class Methods End
