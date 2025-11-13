from __future__ import annotations

# Imports Begin
import time

# Imports End


class PerformanceLogger:

    # Class Fields Begin
    compressionTimer: "Timer" = None
    decompressionTimer: "Timer" = None
    __originalSize: int = None
    __compressedSize: int = None
    # Class Fields End

    # Class Methods Begin
    def addOriginalSize(self, value: int) -> int:
        pass

    def addCompressedSize(self, value: int) -> int:
        pass

    def getOriginalSize(self) -> int:
        pass

    def getCompressedSize(self) -> int:
        pass

    def getBitPerInt(self) -> float:
        pass

    @staticmethod
    def __getMiS(size: int, nanoTime: int) -> float:
        pass

    def getCompressSpeed(self) -> float:
        pass

    def getDecompressSpeed(self) -> float:
        pass

    # Class Methods End


class Timer:

    # Class Fields Begin
    __startNano: int = None
    __duration: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def start(self) -> None:
        pass

    def end(self) -> int:
        pass

    def getDuration(self) -> int:
        pass

    # Class Methods End
