from __future__ import annotations

# Imports Begin
from typing import Dict, Any
from typing import List
from typing import Dict, Optional
from copy import deepcopy
from typing import Collection
from typing import Set
import io

# Imports End


class Options:

    # Class Fields Begin
    __serialVersionUID: int = None
    __shortOpts: Dict[str, Any] = None
    __longOpts: Dict[str, Any] = None
    __requiredOpts: List[object] = None
    __optionGroups: Dict[str, "OptionGroup"] = None
    # Class Fields End

    # Class Methods Begin
    def addOption0(self, opt: "Option") -> "Options":
        pass

    def addOption1(self, opt: str, hasArg: bool, description: str) -> "Options":
        pass

    def addOption2(self, opt: str, description: str) -> "Options":
        pass

    def addOption3(
        self, opt: str, longOpt: str, hasArg: bool, description: str
    ) -> "Options":
        pass

    def addOptionGroup(self, group: "OptionGroup") -> "Options":
        pass

    def addRequiredOption(
        self, opt: str, longOpt: str, hasArg: bool, description: str
    ) -> "Options":
        pass

    def getMatchingOptions(self, opt: str) -> List[str]:
        pass

    def getOption(self, opt: str) -> "Option":
        pass

    def getOptionGroup(self, opt: "Option") -> "OptionGroup":
        pass

    def getOptionGroups(self) -> Collection[OptionGroup]:
        pass

    def getOptions(self) -> Collection[Option]:
        pass

    def getRequiredOptions(self) -> list:
        pass

    def hasLongOption(self, opt: str) -> bool:
        pass

    def hasOption(self, opt: str) -> bool:
        pass

    def hasShortOption(self, opt: str) -> bool:
        pass

    def helpOptions(self) -> List[Option]:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
