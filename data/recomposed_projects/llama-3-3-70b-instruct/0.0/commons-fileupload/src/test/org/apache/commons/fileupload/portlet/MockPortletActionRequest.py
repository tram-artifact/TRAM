from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Dict
import io
from io import BytesIO
from typing import Union
from typing import Dict, Any
from typing import Any
from collections.abc import Iterable
from locale import LC_ALL, setlocale
from typing import List
from typing import Iterable, TypeAlias

# Imports End


class MockPortletActionRequest:

    # Class Fields Begin
    __attributes: Dict[str, object] = None
    __parameters: Dict[str, str] = None
    __characterEncoding: str = None
    __length: int = None
    __contentType: str = None
    __requestData: io.BytesIO = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, requestLength: int, byteArrayInputStream: BytesIO, contentType: str
    ) -> None:
        pass

    @staticmethod
    def MockPortletActionRequest1(
        requestData: bytes, contentType: str
    ) -> "MockPortletActionRequest":
        pass

    def getAttribute(self, key: str) -> Any:
        pass

    def getAttributeNames(self) -> Iterable:
        pass

    def getAuthType(self) -> str:
        pass

    def getContextPath(self) -> str:
        pass

    def getLocale(self) -> str:
        pass

    def getLocales(self) -> Iterable:
        pass

    def getParameter(self, key: str) -> str:
        pass

    def getParameterMap(self) -> Dict[str, Any]:
        pass

    def getParameterNames(self) -> Iterable:
        pass

    def getParameterValues(self, arg0: List[str]) -> List[str]:
        pass

    def getProperties(self, arg0: str) -> Iterable:
        pass

    def getProperty(self, arg0: str) -> str:
        pass

    def getPropertyNames(self) -> Iterable:
        pass

    def getRemoteUser(self) -> str:
        pass

    def getRequestedSessionId(self) -> str:
        pass

    def getResponseContentType(self) -> str:
        pass

    def getResponseContentTypes(self) -> Iterable:
        pass

    def getScheme(self) -> str:
        pass

    def getServerName(self) -> str:
        pass

    def getServerPort(self) -> int:
        pass

    def isRequestedSessionIdValid(self) -> bool:
        pass

    def isSecure(self) -> bool:
        pass

    def isUserInRole(self, arg0: str) -> bool:
        pass

    def removeAttribute(self, key: str) -> None:
        pass

    def setAttribute(self, key: str, value: Any) -> None:
        pass

    def getCharacterEncoding(self) -> str:
        pass

    def getContentLength(self) -> int:
        pass

    def getContentType(self) -> str:
        pass

    def getPortletInputStream(self) -> io.BytesIO:
        pass

    def getReader(self) -> io.BufferedReader:
        pass

    def setCharacterEncoding(self, characterEncoding: str) -> None:
        pass

    # Class Methods End
