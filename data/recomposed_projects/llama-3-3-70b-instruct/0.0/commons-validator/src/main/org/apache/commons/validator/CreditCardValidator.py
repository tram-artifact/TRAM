from __future__ import annotations

# Imports Begin
from typing import List
from enum import IntFlag
from abc import ABC

# Imports End


class CreditCardValidator:

    # Class Fields Begin
    NONE: int = None
    AMEX: int = None
    VISA: int = None
    MASTERCARD: int = None
    DISCOVER: int = None
    __cardTypes: List["CreditCardType"] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, options: int) -> None:
        pass

    @staticmethod
    def CreditCardValidator1() -> "CreditCardValidator":
        pass

    def isValid(self, card: str) -> bool:
        pass

    def addAllowedCardType(self, type_: "CreditCardType") -> None:
        pass

    def _luhnCheck(self, cardNumber: str) -> bool:
        pass

    # Class Methods End


class CreditCardType(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End


class Visa(CreditCardType):

    # Class Fields Begin
    __PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End


class Amex(CreditCardType):

    # Class Fields Begin
    __PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End


class Discover(CreditCardType):

    # Class Fields Begin
    __PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End


class Mastercard(CreditCardType):

    # Class Fields Begin
    __PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End
