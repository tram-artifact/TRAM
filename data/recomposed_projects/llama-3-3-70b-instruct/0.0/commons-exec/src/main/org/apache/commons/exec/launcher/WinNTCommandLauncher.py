from __future__ import annotations

# Imports Begin
from typing import Dict
import pathlib
import subprocess
from src.main.org.apache.commons.exec.launcher.CommandLauncherProxy import (
    CommandLauncherProxy,
)

# Imports End


class WinNTCommandLauncher(CommandLauncherProxy):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, launcher: "CommandLauncher") -> None:
        pass

    def exec1(
        self, cmd: "CommandLine", env: Dict[str, str], workingDir: pathlib.Path
    ) -> subprocess.Popen:
        pass

    # Class Methods End
