from __future__ import annotations

# Imports Begin
import traceback
from typing import Optional, Any

# Imports End


class GraphExportException(Exception):

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, cause: BaseException, messagePattern: str) -> None:
        pass

    # Class Methods End
