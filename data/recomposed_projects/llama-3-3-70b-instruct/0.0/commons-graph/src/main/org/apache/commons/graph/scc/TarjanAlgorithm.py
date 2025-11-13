from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Dict, Any
from typing import Dict, TypeVar
from typing import TypeVar, Iterable
from collections import deque
from typing import Set, TypeVar
from typing import Optional
from typing import TypeAlias
from collections import OrderedDict

# Imports End


class TarjanAlgorithm:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __getMetaInfo(
        vertex: Any, verticesMetaInfo: Dict[TypeVar("V"), "TarjanVertexMetaInfo"]
    ) -> "TarjanVertexMetaInfo":
        pass

    @staticmethod
    def __strongConnect(
        graph: Generic[TypeVar("V"), TypeVar("E")],
        vertex: Iterable[TypeVar("V")],
        verticesMetaInfo: Dict[TypeVar("V"), TarjanVertexMetaInfo],
        s: deque,
        stronglyConnectedComponent: Set[TypeVar("V")],
        index: Optional[int],
    ) -> None:
        pass

    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def perform(self) -> Set[Set[TypeVar("V")]]:
        pass

    # Class Methods End
