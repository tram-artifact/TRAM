from __future__ import annotations

# Imports Begin
from typing import List
from typing import NoReturn
from typing import Union
from typing import Any

# Imports End


class Digest:

    # Class Fields Begin
    __algorithm: str = None
    __args: List[str] = None
    __inputs: List[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, args: list[str]) -> None:
        pass

    def __println0(self, prefix: str, digest: bytes) -> None:
        pass

    def __println1(self, prefix: str, digest: bytes, fileName: str) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
