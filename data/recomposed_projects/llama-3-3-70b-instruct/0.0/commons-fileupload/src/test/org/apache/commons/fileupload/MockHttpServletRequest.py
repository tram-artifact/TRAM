from __future__ import annotations

# Imports Begin
import unittest
import pytest
import io
from typing import Dict
from io import BytesIO
from typing import Iterable
from typing import Iterator
from io import StringIO
from typing import Any
from typing import List
from typing import Dict, List
from io import BufferedReader
from locale import LC_ALL, setlocale
import array

# Imports End


class MockHttpServletRequest:

    # Class Fields Begin
    __m_requestData: io.BytesIO = None
    __length: int = None
    __m_strContentType: str = None
    __readLimit: int = None
    __m_headers: Dict[str, str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        requestData: io.BytesIO,
        strContentType: str,
        requestLength: int,
    ) -> None:
        pass

    @staticmethod
    def MockHttpServletRequest1(
        requestData: bytes, strContentType: str
    ) -> "MockHttpServletRequest":
        pass

    def getAuthType(self) -> str:
        pass

    def getDateHeader(self, arg0: str) -> int:
        pass

    def getHeader(self, headerName: str) -> str:
        pass

    def getHeaders(self, arg0: Iterable[str]) -> Iterator[str]:
        pass

    def getHeaderNames(self) -> Iterator[str]:
        pass

    def getMethod(self) -> str:
        pass

    def getPathInfo(self) -> str:
        pass

    def getPathTranslated(self) -> str:
        pass

    def getContextPath(self) -> str:
        pass

    def getQueryString(self) -> str:
        pass

    def getRemoteUser(self) -> str:
        pass

    def isUserInRole(self, arg0: str) -> bool:
        pass

    def getRequestedSessionId(self) -> str:
        pass

    def getRequestURI(self) -> str:
        pass

    def getRequestURL(self) -> StringIO:
        pass

    def getServletPath(self) -> str:
        pass

    def isRequestedSessionIdValid(self) -> bool:
        pass

    def isRequestedSessionIdFromCookie(self) -> bool:
        pass

    def isRequestedSessionIdFromURL(self) -> bool:
        pass

    def isRequestedSessionIdFromUrl(self) -> bool:
        pass

    def getAttribute(self, arg0: str) -> Any:
        pass

    def getAttributeNames(self) -> Iterator[str]:
        pass

    def getCharacterEncoding(self) -> str:
        pass

    def setCharacterEncoding(self, arg0: str) -> None:
        pass

    def getContentLength(self) -> int:
        pass

    def setContentLength(self, length: int) -> None:
        pass

    def getContentType(self) -> str:
        pass

    def setReadLimit(self, readLimit: int) -> None:
        pass

    def getParameter(self, arg0: str) -> str:
        pass

    def getParameterNames(self) -> Iterator[str]:
        pass

    def getParameterValues(self, arg0: List[str]) -> List[str]:
        pass

    def getParameterMap(self) -> Dict[str, List[str]]:
        pass

    def getProtocol(self) -> str:
        pass

    def getScheme(self) -> str:
        pass

    def getServerName(self) -> str:
        pass

    def getLocalName(self) -> str:
        pass

    def getServerPort(self) -> int:
        pass

    def getLocalPort(self) -> int:
        pass

    def getRemotePort(self) -> int:
        pass

    def getReader(self) -> BufferedReader:
        pass

    def getRemoteAddr(self) -> str:
        pass

    def getLocalAddr(self) -> str:
        pass

    def getRemoteHost(self) -> str:
        pass

    def setAttribute(self, arg0: str, arg1: Any) -> None:
        pass

    def removeAttribute(self, arg0: str) -> None:
        pass

    def getLocale(self) -> str:
        pass

    def getLocales(self) -> list:
        pass

    def isSecure(self) -> bool:
        pass

    def getRealPath(self, arg0: str) -> str:
        pass

    # Class Methods End


class MyServletInputStream:

    # Class Fields Begin
    __in: io.BytesIO = None
    __readLimit: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pStream: io.BytesIO, readLimit: int) -> None:
        pass

    def read0(self) -> int:
        pass

    def read1(self, b: bytes, off: int, len_: int) -> int:
        pass

    # Class Methods End
