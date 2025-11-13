from __future__ import annotations

# Imports Begin
import threading
import tempfile
import pathlib
import ctypes
import os
import os
from typing import Callable
import io
from typing import Optional
import numpy as np
import uuid
import random
from typing import List
from collections import deque
import re
from urllib.parse import urlparse
from typing import Optional
from configparser import ConfigParser

# Imports End


class JansiLoader:

    # Class Fields Begin
    __loaded: bool = None
    __nativeLibraryPath: str = None
    __nativeLibrarySourceUrl: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def initialize() -> bool:
        pass

    @staticmethod
    def getNativeLibraryPath() -> str:
        pass

    @staticmethod
    def getNativeLibrarySourceUrl() -> str:
        pass

    @staticmethod
    def __getTempDir() -> tempfile.TemporaryDirectory:
        pass

    @staticmethod
    def cleanup() -> None:
        pass

    @staticmethod
    def __readNBytes(in_: io.BytesIO, b: bytes) -> int:
        pass

    @staticmethod
    def __contentsEquals(in1: io.BytesIO, in2: io.BytesIO) -> str:
        pass

    @staticmethod
    def __extractAndLoadLibraryFile(
        libFolderForCurrentOS: str, libraryFileName: str, targetFolder: str
    ) -> bool:
        pass

    @staticmethod
    def __randomUUID() -> str:
        pass

    @staticmethod
    def __loadNativeLibrary(libPath: pathlib.Path) -> bool:
        pass

    @staticmethod
    def __loadJansiNativeLibrary() -> None:
        pass

    @staticmethod
    def __hasResource(path: str) -> bool:
        pass

    @staticmethod
    def getMajorVersion() -> int:
        pass

    @staticmethod
    def getMinorVersion() -> int:
        pass

    @staticmethod
    def getVersion() -> str:
        pass

    # Class Methods End
