from __future__ import annotations

# Imports Begin
from typing import Optional, Any
from src.main.org.apache.commons.graph.GraphException import GraphException

# Imports End


class PathNotFoundException(GraphException):

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, messagePattern: str) -> None:
        pass

    # Class Methods End
