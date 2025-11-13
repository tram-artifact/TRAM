from __future__ import annotations

# Imports Begin
import importlib.machinery
from typing import Dict
import importlib
import sys
import importlib.machinery
import importlib.util

# Imports End


class Validator:

    # Class Fields Begin
    _classLoader: importlib.machinery.SourceFileLoader = None
    _useContextClassLoader: bool = None
    _onlyReturnErrors: bool = None
    __serialVersionUID: int = None
    BEAN_PARAM: str = None
    VALIDATOR_ACTION_PARAM: str = None
    VALIDATOR_RESULTS_PARAM: str = None
    FORM_PARAM: str = None
    FIELD_PARAM: str = None
    VALIDATOR_PARAM: str = None
    LOCALE_PARAM: str = None
    _resources: "ValidatorResources" = None
    _formName: str = None
    _fieldName: str = None
    _parameters: Dict[str, object] = None
    _page: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        resources: "ValidatorResources",
        formName: str,
        fieldName: str,
    ) -> None:
        pass

    @staticmethod
    def Validator2(resources: "ValidatorResources") -> "Validator":
        pass

    def setParameter(self, parameterClassName: str, parameterValue: object) -> None:
        pass

    def getParameterValue(self, parameterClassName: str) -> object:
        pass

    def getFormName(self) -> str:
        pass

    def setFormName(self, formName: str) -> None:
        pass

    def setFieldName(self, fieldName: str) -> None:
        pass

    def getPage(self) -> int:
        pass

    def setPage(self, page: int) -> None:
        pass

    def clear(self) -> None:
        pass

    def getUseContextClassLoader(self) -> bool:
        pass

    def setUseContextClassLoader(self, use: bool) -> None:
        pass

    def getClassLoader(self) -> importlib.machinery.SourceFileLoader:
        pass

    def setClassLoader(self, classLoader: importlib.abc.MetaPathFinder) -> None:
        pass

    def getOnlyReturnErrors(self) -> bool:
        pass

    def setOnlyReturnErrors(self, onlyReturnErrors: bool) -> None:
        pass

    # Class Methods End
