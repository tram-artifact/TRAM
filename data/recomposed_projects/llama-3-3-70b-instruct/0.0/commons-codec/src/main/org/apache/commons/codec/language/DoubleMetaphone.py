from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Any
from typing import Optional
from typing import Union
import locale
import io

# Imports End


class DoubleMetaphone(StringEncoder):

    # Class Fields Begin
    __VOWELS: str = None
    __SILENT_START: list[str] = None
    __L_R_N_M_B_H_F_V_W_SPACE: list[str] = None
    __ES_EP_EB_EL_EY_IB_IL_IN_IE_EI_ER: list[str] = None
    __L_T_K_S_N_M_B_Z: list[str] = None
    __maxCodeLen: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def doubleMetaphone0(self, value: str) -> str:
        pass

    def doubleMetaphone1(self, value: str, alternate: bool) -> str:
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, value: str) -> str:
        pass

    def isDoubleMetaphoneEqual0(self, value1: str, value2: str) -> bool:
        pass

    def isDoubleMetaphoneEqual1(
        self, value1: str, value2: str, alternate: bool
    ) -> bool:
        pass

    def getMaxCodeLen(self) -> int:
        pass

    def setMaxCodeLen(self, maxCodeLen: int) -> None:
        pass

    def __handleAEIOUY(self, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleC(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleCC(
        self, value: str, result: "DoubleMetaphoneResult", index: int
    ) -> int:
        pass

    def __handleCH(
        self, value: str, result: "DoubleMetaphoneResult", index: int
    ) -> int:
        pass

    def __handleD(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleG(
        self,
        value: str,
        result: "DoubleMetaphoneResult",
        index: int,
        slavoGermanic: bool,
    ) -> int:
        pass

    def __handleGH(
        self, value: str, result: "DoubleMetaphoneResult", index: int
    ) -> int:
        pass

    def __handleH(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleJ(
        self,
        value: str,
        result: "DoubleMetaphoneResult",
        index: int,
        slavoGermanic: bool,
    ) -> int:
        pass

    def __handleL(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleP(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleR(
        self,
        value: str,
        result: "DoubleMetaphoneResult",
        index: int,
        slavoGermanic: bool,
    ) -> int:
        pass

    def __handleS(
        self,
        value: str,
        result: "DoubleMetaphoneResult",
        index: int,
        slavoGermanic: bool,
    ) -> int:
        pass

    def __handleSC(
        self, value: str, result: "DoubleMetaphoneResult", index: int
    ) -> int:
        pass

    def __handleT(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleW(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleX(self, value: str, result: "DoubleMetaphoneResult", index: int) -> int:
        pass

    def __handleZ(
        self,
        value: str,
        result: "DoubleMetaphoneResult",
        index: int,
        slavoGermanic: bool,
    ) -> int:
        pass

    def __conditionC0(self, value: str, index: int) -> bool:
        pass

    def __conditionCH0(self, value: str, index: int) -> bool:
        pass

    def __conditionCH1(self, value: str, index: int) -> bool:
        pass

    def __conditionL0(self, value: str, index: int) -> bool:
        pass

    def __conditionM0(self, value: str, index: int) -> bool:
        pass

    def __isSlavoGermanic(self, value: str) -> bool:
        pass

    def __isVowel(self, ch: str) -> bool:
        pass

    def __isSilentStart(self, value: str) -> bool:
        pass

    def __cleanInput(self, input_: str) -> str:
        pass

    def _charAt(self, value: str, index: int) -> str:
        pass

    @staticmethod
    def _contains(value: str, start: int, length: int) -> bool:
        pass

    # Class Methods End


class DoubleMetaphoneResult:

    # Class Fields Begin
    __primary: io.StringIO = None
    __alternate: io.StringIO = None
    __maxLength: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, maxLength: int) -> None:
        pass

    def append0(self, value: str) -> None:
        pass

    def append1(self, primary: str, alternate: str) -> None:
        pass

    def appendPrimary0(self, value: str) -> None:
        pass

    def appendAlternate0(self, value: str) -> None:
        pass

    def append2(self, value: str) -> None:
        pass

    def append3(self, primary: str, alternate: str) -> None:
        pass

    def appendPrimary1(self, value: str) -> None:
        pass

    def appendAlternate1(self, value: str) -> None:
        pass

    def getPrimary(self) -> str:
        pass

    def getAlternate(self) -> str:
        pass

    def isComplete(self) -> bool:
        pass

    # Class Methods End
