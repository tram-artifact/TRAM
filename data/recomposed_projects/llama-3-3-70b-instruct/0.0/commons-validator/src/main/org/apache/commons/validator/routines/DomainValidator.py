from __future__ import annotations

# Imports Begin
from typing import List
import numpy as np
from typing import Tuple, List
import re
import idna
from typing import TypeAlias
import enum

# Imports End


class DomainValidator:

    # Class Fields Begin
    mycountryCodeTLDsMinus: list[str] = None
    mycountryCodeTLDsPlus: List[str] = None
    mygenericTLDsPlus: List[str] = None
    mygenericTLDsMinus: List[str] = None
    mylocalTLDsPlus: list[str] = None
    mylocalTLDsMinus: list[str] = None
    __COUNTRY_CODE_TLDS: List[str] = None
    __LOCAL_TLDS: list[str] = None
    __inUse: bool = None
    __countryCodeTLDsPlus: List[str] = None
    __genericTLDsPlus: List[str] = None
    __countryCodeTLDsMinus: List[str] = None
    __genericTLDsMinus: List[str] = None
    __localTLDsMinus: List[str] = None
    __localTLDsPlus: List[str] = None
    __INFRASTRUCTURE_TLDS: list[str] = None
    __GENERIC_TLDS: list[str] = None
    __MAX_DOMAIN_LENGTH: int = None
    __EMPTY_STRING_ARRAY: Tuple[str, ...] = None
    __serialVersionUID: int = None
    __DOMAIN_LABEL_REGEX: str = None
    __TOP_LABEL_REGEX: str = None
    __DOMAIN_NAME_REGEX: str = None
    __UNEXPECTED_ENUM_VALUE: str = None
    __allowLocal: bool = None
    __domainRegex: "RegexValidator" = None
    __hostnameRegex: "RegexValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance0() -> "DomainValidator":
        pass

    @staticmethod
    def getInstance1(allowLocal: bool) -> "DomainValidator":
        pass

    @staticmethod
    def getInstance2(allowLocal: bool, items: List[Item]) -> "DomainValidator":
        pass

    def __init__(self, constructorId: int, items: List[Item], allowLocal: bool) -> None:
        pass

    def isValid(self, domain: str) -> bool:
        pass

    def isValidDomainSyntax(self, domain: str) -> bool:
        pass

    def isValidTld(self, tld: str) -> bool:
        pass

    def isValidInfrastructureTld(self, iTld: str) -> bool:
        pass

    def isValidGenericTld(self, gTld: str) -> bool:
        pass

    def isValidCountryCodeTld(self, ccTld: str) -> bool:
        pass

    def isValidLocalTld(self, lTld: str) -> bool:
        pass

    def isAllowLocal(self) -> bool:
        pass

    def __chompLeadingDot(self, str_: str) -> str:
        pass

    @staticmethod
    def updateTLDOverride(table: "ArrayType", tlds: List[str]) -> None:
        pass

    @staticmethod
    def getTLDEntries(table: "ArrayType") -> List[str]:
        pass

    def getOverrides(self, table: "ArrayType") -> List[str]:
        pass

    @staticmethod
    def unicodeToASCII(input_: str) -> str:
        pass

    @staticmethod
    def __isOnlyASCII(input_: str) -> bool:
        pass

    @staticmethod
    def __arrayContains(sortedArray: List[str], key: str) -> bool:
        pass

    # Class Methods End


class LazyHolder:

    # Class Fields Begin
    __DOMAIN_VALIDATOR: "DomainValidator" = None
    __DOMAIN_VALIDATOR_WITH_LOCAL: "DomainValidator" = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End


class ArrayType(enum.Enum):

    # Class Fields Begin
    GENERIC_PLUS: object = None
    GENERIC_MINUS: object = None
    COUNTRY_CODE_PLUS: object = None
    COUNTRY_CODE_MINUS: object = None
    GENERIC_RO: object = None
    COUNTRY_CODE_RO: object = None
    INFRASTRUCTURE_RO: object = None
    LOCAL_RO: object = None
    LOCAL_PLUS: object = None
    LOCAL_MINUS: object = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End


class Item:

    # Class Fields Begin
    type: "ArrayType" = None
    values: List[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, type_: "ArrayType", values: List[str]) -> None:
        pass

    # Class Methods End


class IDNBUGHOLDER:

    # Class Fields Begin
    __IDN_TOASCII_PRESERVES_TRAILING_DOTS: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __keepsTrailingDot() -> bool:
        pass

    # Class Methods End
