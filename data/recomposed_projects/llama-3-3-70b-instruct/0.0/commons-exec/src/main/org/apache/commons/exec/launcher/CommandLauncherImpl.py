from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Dict
import subprocess
import pathlib
from src.main.org.apache.commons.exec.launcher.CommandLauncher import CommandLauncher

# Imports End


class CommandLauncherImpl(CommandLauncher, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def exec0(self, cmd: "CommandLine", env: Dict[str, str]) -> subprocess.Popen:
        pass

    def exec1(
        self, cmd: "CommandLine", env: Dict[str, str], workingDir: pathlib.Path
    ) -> subprocess.Popen:
        pass

    def isFailure(self, exitValue: int) -> bool:
        pass

    # Class Methods End
