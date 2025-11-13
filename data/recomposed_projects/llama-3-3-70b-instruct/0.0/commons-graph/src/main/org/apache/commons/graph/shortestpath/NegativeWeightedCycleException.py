from __future__ import annotations

# Imports Begin
from typing import Optional, Any
import traceback
from src.main.org.apache.commons.graph.GraphException import GraphException

# Imports End


class NegativeWeightedCycleException(GraphException):

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, messagePattern: str, cause: BaseException) -> None:
        pass

    # Class Methods End
