from __future__ import annotations

# Imports Begin
from typing import Dict
import pathlib
from pathlib import Path
import io
from typing import Set, Dict
from typing import Tuple
import sys
from typing import List
import subprocess
from src.main.org.apache.commons.exec.launcher.Java13CommandLauncher import (
    Java13CommandLauncher,
)

# Imports End


class VmsCommandLauncher(Java13CommandLauncher):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __createCommandFile(
        self, cmd: "CommandLine", env: Dict[str, str]
    ) -> pathlib.Path:
        pass

    def exec0(self, cmd: "CommandLine", env: Dict[str, str]) -> subprocess.Popen:
        pass

    def exec1(
        self, cmd: "CommandLine", env: Dict[str, str], workingDir: pathlib.Path
    ) -> subprocess.Popen:
        pass

    def isFailure(self, exitValue: int) -> bool:
        pass

    # Class Methods End
