from __future__ import annotations

# Imports Begin
from typing import List
from typing import Dict, Any
import sys
import re
import io
import pathlib
from typing import Optional
from typing import Union
from io import StringIO
from pathlib import Path
from typing import Any, Dict

# Imports End


class CommandLine:

    # Class Fields Begin
    __arguments: List[Argument] = None
    __executable: str = None
    __substitutionMap: Dict[str, Any] = None
    __isFile: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def parse0(line: str) -> "CommandLine":
        pass

    @staticmethod
    def parse1(line: str, substitutionMap: Dict[str, Any]) -> "CommandLine":
        pass

    @staticmethod
    def __translateCommandline(toProcess: str) -> List[str]:
        pass

    def __init__(
        self,
        constructorId: int,
        other: "CommandLine",
        executable: pathlib.Path,
        executableString: str,
    ) -> None:
        pass

    def addArgument0(self, argument: str) -> "CommandLine":
        pass

    def addArgument1(self, argument: str, handleQuoting: bool) -> "CommandLine":
        pass

    def addArguments0(self, addArguments: str) -> "CommandLine":
        pass

    def addArguments1(self, addArguments: str, handleQuoting: bool) -> "CommandLine":
        pass

    def addArguments2(self, addArguments: List[str]) -> "CommandLine":
        pass

    def addArguments3(
        self, addArguments: list[str], handleQuoting: bool
    ) -> "CommandLine":
        pass

    def __expandArgument(self, argument: str) -> str:
        pass

    def getArguments(self) -> List[str]:
        pass

    def getExecutable(self) -> str:
        pass

    def getSubstitutionMap(self) -> Dict[str, Any]:
        pass

    def isFile(self) -> bool:
        pass

    def setSubstitutionMap(self, substitutionMap: Dict[str, Any]) -> None:
        pass

    def __toCleanExecutable(self, dirtyExecutable: str) -> str:
        pass

    def toString(self) -> str:
        pass

    def toStrings(self) -> List[str]:
        pass

    # Class Methods End


class Argument:

    # Class Fields Begin
    __value: str = None
    __handleQuoting: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, value: str, handleQuoting: bool) -> None:
        pass

    def __getValue(self) -> str:
        pass

    def __isHandleQuoting(self) -> bool:
        pass

    # Class Methods End
