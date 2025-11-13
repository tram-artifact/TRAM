from __future__ import annotations

# Imports Begin
from abc import ABC
import subprocess

# Imports End


class ProcessDestroyer(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def add(self, process: subprocess.Popen) -> bool:
        pass

    def remove(self, process: subprocess.Popen) -> bool:
        pass

    def size(self) -> int:
        pass

    # Class Methods End
