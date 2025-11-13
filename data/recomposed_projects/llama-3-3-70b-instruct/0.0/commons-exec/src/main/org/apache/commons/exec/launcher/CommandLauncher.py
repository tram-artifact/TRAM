from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Dict
import subprocess
import pathlib

# Imports End


class CommandLauncher(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def exec0(
        self, commandLine: "CommandLine", env: Dict[str, str]
    ) -> subprocess.Popen:
        pass

    def exec1(
        self,
        commandLine: "CommandLine",
        env: Dict[str, str],
        workingDirectory: pathlib.Path,
    ) -> subprocess.Popen:
        pass

    def isFailure(self, exitValue: int) -> bool:
        pass

    # Class Methods End
