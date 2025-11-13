from __future__ import annotations

# Imports Begin
from typing import Callable
import threading
import pathlib
from src.main.org.apache.commons.exec.DefaultExecutor import DefaultExecutor

# Imports End


class DaemonExecutor(DefaultExecutor):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def builder() -> "Builder":
        pass

    def __init__(
        self,
        threadFactory: Callable[[], threading.Thread],
        executeStreamHandler: "ExecuteStreamHandler",
        workingDirectory: pathlib.Path,
    ) -> None:
        pass

    def _createThread(
        self, runnable: Callable[[], None], name: str
    ) -> threading.Thread:
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def get(self) -> "DefaultExecutor":
        pass

    # Class Methods End
