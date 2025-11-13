from __future__ import annotations

# Imports Begin
from typing import Dict
from typing import Dict
import os
import io

# Imports End


class DefaultProcessingEnvironment:

    # Class Fields Begin
    _procEnvironment: Dict[str, str] = None
    # Class Fields End

    # Class Methods Begin
    def __createEnvironmentMap(self) -> Dict[str, str]:
        pass

    def _createProcEnvironment(self) -> Dict[str, str]:
        pass

    def _getProcEnvCommand(self) -> "CommandLine":
        pass

    def getProcEnvironment(self) -> Dict[str, str]:
        pass

    def _runProcEnvCommand(self) -> io.StringIO:
        pass

    # Class Methods End
