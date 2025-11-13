from __future__ import annotations

# Imports Begin
from typing import List
import logging
from typing import Type, TypeVar, Any
import types
from typing import Type, List, Any
import re
from typing import Optional
import importlib.machinery
import io
import inspect
from typing import Dict, Any
from typing import List, Any
from typing import Any
import builtins
from typing import Union

# Imports End


class ValidatorAction:

    # Class Fields Begin
    __jsFunction: str = None
    __javascript: str = None
    __instance: object = None
    __dependencyList: List[str] = None
    __methodParameterList: List[str] = None
    __serialVersionUID: int = None
    __log: logging.Logger = None
    __name: str = None
    __classname: str = None
    __validationClass: Type[Any] = None
    __method: str = None
    __validationMethod: types.MethodType = None
    __methodParams: str = None
    __parameterClasses: List[Type[Any]] = None
    __depends: str = None
    __msg: str = None
    __jsFunctionName: str = None
    # Class Fields End

    # Class Methods Begin
    def getName(self) -> str:
        pass

    def setName(self, name: str) -> None:
        pass

    def getClassname(self) -> str:
        pass

    def setClassname(self, classname: str) -> None:
        pass

    def getMethod(self) -> str:
        pass

    def setMethod(self, method: str) -> None:
        pass

    def getMethodParams(self) -> str:
        pass

    def setMethodParams(self, methodParams: str) -> None:
        pass

    def getDepends(self) -> str:
        pass

    def setDepends(self, depends: str) -> None:
        pass

    def getMsg(self) -> str:
        pass

    def setMsg(self, msg: str) -> None:
        pass

    def getJsFunctionName(self) -> str:
        pass

    def setJsFunctionName(self, jsFunctionName: str) -> None:
        pass

    def setJsFunction(self, jsFunction: str) -> None:
        pass

    def getJavascript(self) -> str:
        pass

    def setJavascript(self, javascript: str) -> None:
        pass

    def _init(self) -> None:
        pass

    def _loadJavascriptFunction(self) -> None:
        pass

    def __readJavascriptFile(self, javascriptFileName: str) -> str:
        pass

    def __formatJavascriptFileName(self) -> str:
        pass

    def __javascriptAlreadyLoaded(self) -> bool:
        pass

    def __generateJsFunction(self) -> str:
        pass

    def isDependency(self, validatorName: str) -> bool:
        pass

    def getDependencyList(self) -> List[str]:
        pass

    def toString(self) -> str:
        pass

    def __loadValidationMethod(self) -> None:
        pass

    def __loadValidationClass(
        self, loader: importlib.machinery.SourceFileLoader
    ) -> None:
        pass

    def __loadParameterClasses(self, loader: type) -> None:
        pass

    def __getParameterValues(self, params: Dict[str, Any]) -> List[Any]:
        pass

    def __getValidationClassInstance(self) -> Any:
        pass

    def __isValid(self, result: Any) -> Union[bool, None]:
        pass

    def __getClassLoader(
        self, params: Dict[str, Any]
    ) -> importlib.machinery.SourceFileLoader:
        pass

    def __onlyReturnErrors(self, params: Dict[str, Any]) -> bool:
        pass

    def __getLog(self) -> logging.Logger:
        pass

    # Class Methods End
