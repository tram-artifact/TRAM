from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Dict
import subprocess
from src.main.org.apache.commons.exec.launcher.CommandLauncherImpl import (
    CommandLauncherImpl,
)

# Imports End


class CommandLauncherProxy(CommandLauncherImpl, ABC):

    # Class Fields Begin
    __launcher: "CommandLauncher" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, launcher: "CommandLauncher") -> None:
        pass

    def exec0(self, cmd: "CommandLine", env: Dict[str, str]) -> subprocess.Popen:
        pass

    # Class Methods End
