from __future__ import annotations

# Imports Begin
import re
from typing import Union

# Imports End


class EmailValidator:

    # Class Fields Begin
    __SPECIAL_CHARS: str = None
    __VALID_CHARS: str = None
    __QUOTED_USER: str = None
    __ATOM: str = None
    __WORD: str = None
    __IP_DOMAIN_PATTERN: re.Pattern = None
    __TLD_PATTERN: re.Pattern = None
    __USER_PATTERN: re.Pattern = None
    __DOMAIN_PATTERN: re.Pattern = None
    __ATOM_PATTERN: re.Pattern = None
    __EMAIL_VALIDATOR: "EmailValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "EmailValidator":
        pass

    def __init__(self) -> None:
        pass

    def isValid(self, email: str) -> bool:
        pass

    def _isValidDomain(self, domain: str) -> bool:
        pass

    def _isValidUser(self, user: str) -> bool:
        pass

    def _isValidIpAddress(self, ipAddress: str) -> bool:
        pass

    def _isValidSymbolicDomain(self, domain: str) -> bool:
        pass

    def _stripComments(self, emailStr: str) -> str:
        pass

    # Class Methods End
