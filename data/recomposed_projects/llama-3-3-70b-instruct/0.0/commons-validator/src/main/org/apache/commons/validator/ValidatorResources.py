from __future__ import annotations

# Imports Begin
import logging
from locale import LC_ALL, setlocale

# Imports End


class ValidatorResources:

    # Class Fields Begin
    _defaultFormSet: "FormSet" = None
    __ARGS_PATTERN: str = None
    __serialVersionUID: int = None
    __VALIDATOR_RULES: str = None
    __REGISTRATIONS: list[str] = None
    __log: logging.Logger = None
    _defaultLocale: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _buildKey(self, fs: "FormSet") -> str:
        pass

    def __buildLocale(self, lang: str, country: str, variant: str) -> str:
        pass

    def __getLog(self) -> logging.Logger:
        pass

    # Class Methods End
