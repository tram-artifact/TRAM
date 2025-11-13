from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic
from typing import Dict, TypeVar, Generic
from io import TextIOWrapper
from typing import Dict, TypeVar, Callable, Generic

V = TypeVar("V")
from typing import TypeVar, Callable, Generic, Any
from typing import Dict, TypeVar, Callable, Any
from typing import TypeVar, Callable, Any
from typing import TypeVar, Callable, Dict
from typing import TypeVar, Generic, Type
from typing import TypeVar, Any
from typing import Dict, Any
from typing import IO
import pathlib
import io
import os
from typing import BinaryIO
from datetime import datetime
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Dict, Any
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import TypeVar, Dict, Any
from typing import Any, Dict

# Imports End


class AbstractExporter(ABC):

    # Class Fields Begin
    __G: str = None
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __vertexProperties: Dict[str, "Mapper[V, Any]"] = None
    __edgeProperties: Dict[str, "Mapper[E, Any]"] = None
    __name: str = None
    __writer: TextIOWrapper = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")], name: str) -> None:
        pass

    def _addEdgeProperty(
        self, propertyName: str, edgeProperty: Callable[[TypeVar("E")], Any]
    ) -> None:
        pass

    def _addVertexProperty(
        self, propertyName: str, vertexProperty: Callable[[Any], Any]
    ) -> None:
        pass

    def _comment(self, text: str) -> None:
        pass

    def _edge(
        self, edge: Any, head: Any, tail: Any, properties: Dict[str, Any]
    ) -> None:
        pass

    def _endGraph(self) -> None:
        pass

    def _endSerialization(self) -> None:
        pass

    def _enlistEdgesProperty(self, name: str, type_: type) -> None:
        pass

    def _enlistVerticesProperty(self, name: str, type_: type) -> None:
        pass

    def _getGraph(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def _getWriter(self) -> IO[str]:
        pass

    def _startGraph(self, name: str) -> None:
        pass

    def _startSerialization(self) -> None:
        pass

    def to0(self, outputFile: pathlib.Path) -> None:
        pass

    def to1(self, outputStream: BinaryIO) -> None:
        pass

    def to2(self, writer: IO[str]) -> None:
        pass

    def _vertex(self, vertex: Any, properties: Dict[str, Any]) -> None:
        pass

    # Class Methods End
