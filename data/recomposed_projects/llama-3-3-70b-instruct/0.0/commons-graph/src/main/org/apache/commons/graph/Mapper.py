from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Callable

# Imports End


class Mapper(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def map_(self, input_: object) -> Callable[..., object]:
        pass

    # Class Methods End
