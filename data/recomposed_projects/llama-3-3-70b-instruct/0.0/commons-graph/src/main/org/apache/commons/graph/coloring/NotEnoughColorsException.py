from __future__ import annotations

# Imports Begin
from typing import Any, Set
from src.main.org.apache.commons.graph.GraphException import GraphException

# Imports End


class NotEnoughColorsException(GraphException):

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, colors: Set[Any]) -> None:
        pass

    # Class Methods End
