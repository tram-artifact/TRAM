from __future__ import annotations

# Imports Begin
from typing import List
import threading
import subprocess
from src.main.org.apache.commons.exec.ProcessDestroyer import ProcessDestroyer

# Imports End


class ShutdownHookProcessDestroyer(ProcessDestroyer):

    # Class Fields Begin
    __processes: List[any] = None
    __destroyProcessThread: "ProcessDestroyerThread" = None
    __added: bool = None
    __running: threading.Event = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def add(self, process: subprocess.Popen) -> bool:
        pass

    def __addShutdownHook(self) -> None:
        pass

    def isAddedAsShutdownHook(self) -> bool:
        pass

    def isEmpty(self) -> bool:
        pass

    def remove(self, process: subprocess.Popen) -> bool:
        pass

    def __removeShutdownHook(self) -> None:
        pass

    def run(self) -> None:
        pass

    def size(self) -> int:
        pass

    # Class Methods End


class ProcessDestroyerThread:

    # Class Fields Begin
    __shouldDestroy: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def run(self) -> None:
        pass

    def setShouldDestroy(self, shouldDestroy: bool) -> None:
        pass

    # Class Methods End
