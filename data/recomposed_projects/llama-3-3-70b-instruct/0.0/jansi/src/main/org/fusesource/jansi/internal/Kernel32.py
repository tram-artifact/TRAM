from __future__ import annotations

# Imports Begin
import numpy as np
import ctypes
from ctypes import c_int
from ctypes import Structure, POINTER, c_ulong
from ctypes import Structure, c_ulong
import codecs

# Imports End


class Kernel32:

    # Class Fields Begin
    FOREGROUND_BLUE: np.int16 = None
    FOREGROUND_GREEN: int = None
    FOREGROUND_RED: int = None
    FOREGROUND_INTENSITY: int = None
    BACKGROUND_BLUE: int = None
    BACKGROUND_GREEN: int = None
    BACKGROUND_RED: int = None
    BACKGROUND_INTENSITY: int = None
    COMMON_LVB_LEADING_BYTE: np.int16 = None
    COMMON_LVB_TRAILING_BYTE: int = None
    COMMON_LVB_GRID_HORIZONTAL: int = None
    COMMON_LVB_GRID_LVERTICAL: int = None
    COMMON_LVB_GRID_RVERTICAL: int = None
    COMMON_LVB_REVERSE_VIDEO: int = None
    COMMON_LVB_UNDERSCORE: int = None
    FORMAT_MESSAGE_FROM_SYSTEM: int = None
    STD_INPUT_HANDLE: int = None
    STD_OUTPUT_HANDLE: int = None
    STD_ERROR_HANDLE: int = None
    INVALID_HANDLE_VALUE: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    @staticmethod
    def malloc(size: ctypes.c_long) -> ctypes.c_long:
        pass

    @staticmethod
    def free(ptr: ctypes.c_long) -> None:
        pass

    @staticmethod
    def SetConsoleTextAttribute(
        consoleOutput: ctypes.c_long, attributes: ctypes.c_short
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def WaitForSingleObject(
        hHandle: ctypes.c_long, dwMilliseconds: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def CloseHandle(handle: ctypes.c_long) -> ctypes.c_int:
        pass

    @staticmethod
    def GetLastError() -> ctypes.c_int:
        pass

    @staticmethod
    def FormatMessageW(
        flags: int,
        source: ctypes.c_long,
        messageId: int,
        languageId: int,
        buffer: bytes,
        size: int,
        args: ctypes.POINTER(ctypes.c_long),
    ) -> int:
        pass

    @staticmethod
    def GetConsoleScreenBufferInfo(
        consoleOutput: ctypes.c_long,
        consoleScreenBufferInfo: "CONSOLE_SCREEN_BUFFER_INFO",
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def GetStdHandle(stdHandle: int) -> ctypes.c_long:
        pass

    @staticmethod
    def SetConsoleCursorPosition(
        consoleOutput: ctypes.c_long, cursorPosition: "COORD"
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def FillConsoleOutputCharacterW(
        consoleOutput: ctypes.c_long,
        character: ctypes.c_wchar,
        length: c_int,
        writeCoord: "COORD",
        numberOfCharsWritten: ctypes.POINTER(ctypes.c_int),
    ) -> c_int:
        pass

    @staticmethod
    def FillConsoleOutputAttribute(
        consoleOutput: ctypes.c_long,
        attribute: ctypes.c_short,
        length: c_int,
        writeCoord: "COORD",
        numberOfAttrsWritten: ctypes.POINTER(ctypes.c_int),
    ) -> c_int:
        pass

    @staticmethod
    def WriteConsoleW(
        consoleOutput: ctypes.c_long,
        buffer: ctypes.c_wchar_p,
        numberOfCharsToWrite: ctypes.c_int,
        numberOfCharsWritten: ctypes.POINTER(ctypes.c_int),
        reserved: ctypes.c_long,
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def GetConsoleMode(
        handle: ctypes.c_long, mode: ctypes.POINTER(ctypes.c_int)
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def SetConsoleMode(handle: ctypes.c_ulong, mode: ctypes.c_int) -> ctypes.c_int:
        pass

    @staticmethod
    def _getch() -> ctypes.c_int:
        pass

    @staticmethod
    def SetConsoleTitle(title: str) -> int:
        pass

    @staticmethod
    def GetConsoleOutputCP() -> int:
        pass

    @staticmethod
    def SetConsoleOutputCP(codePageID: int) -> int:
        pass

    @staticmethod
    def ScrollConsoleScreenBuffer(
        consoleOutput: ctypes.c_long,
        scrollRectangle: "SMALL_RECT",
        clipRectangle: "SMALL_RECT",
        destinationOrigin: "COORD",
        fill: "CHAR_INFO",
    ) -> c_int:
        pass

    @staticmethod
    def __ReadConsoleInputW(
        handle: ctypes.c_long,
        inputRecord: ctypes.c_long,
        length: int,
        eventsCount: ctypes.POINTER(ctypes.c_int),
    ) -> int:
        pass

    @staticmethod
    def __PeekConsoleInputW(
        handle: ctypes.c_long,
        inputRecord: ctypes.c_long,
        length: int,
        eventsCount: ctypes.POINTER(ctypes.c_int),
    ) -> int:
        pass

    @staticmethod
    def GetNumberOfConsoleInputEvents(
        handle: ctypes.c_long, numberOfEvents: ctypes.POINTER(ctypes.c_int)
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def FlushConsoleInputBuffer(handle: ctypes.c_long) -> ctypes.c_int:
        pass

    @staticmethod
    def readConsoleInputHelper(
        handle: ctypes.c_long, count: ctypes.c_int, peek: bool
    ) -> list:
        pass

    @staticmethod
    def readConsoleKeyInput(handle: ctypes.c_long, count: int, peek: bool) -> list:
        pass

    @staticmethod
    def getLastErrorMessage() -> str:
        pass

    @staticmethod
    def getErrorMessage(errorCode: ctypes.c_int) -> str:
        pass

    # Class Methods End


class SMALL_RECT:

    # Class Fields Begin
    SIZEOF: int = None
    left: np.int16 = None
    top: np.int16 = None
    right: np.int16 = None
    bottom: np.int16 = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def width(self) -> int:
        pass

    def height(self) -> int:
        pass

    def copy(self) -> "SMALL_RECT":
        pass

    # Class Methods End


class COORD:

    # Class Fields Begin
    SIZEOF: int = None
    x: np.int16 = None
    y: np.int16 = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def copy(self) -> "COORD":
        pass

    # Class Methods End


class CONSOLE_SCREEN_BUFFER_INFO:

    # Class Fields Begin
    SIZEOF: int = None
    size: "COORD" = None
    cursorPosition: "COORD" = None
    attributes: np.int16 = None
    window: "SMALL_RECT" = None
    maximumWindowSize: "COORD" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def windowWidth(self) -> int:
        pass

    def windowHeight(self) -> int:
        pass

    # Class Methods End


class CHAR_INFO:

    # Class Fields Begin
    SIZEOF: int = None
    attributes: np.int16 = None
    unicodeChar: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    # Class Methods End


class KEY_EVENT_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    CAPSLOCK_ON: int = None
    NUMLOCK_ON: int = None
    SCROLLLOCK_ON: int = None
    ENHANCED_KEY: int = None
    LEFT_ALT_PRESSED: int = None
    LEFT_CTRL_PRESSED: int = None
    RIGHT_ALT_PRESSED: int = None
    RIGHT_CTRL_PRESSED: int = None
    SHIFT_PRESSED: int = None
    keyDown: bool = None
    repeatCount: np.int16 = None
    keyCode: np.int16 = None
    scanCode: np.int16 = None
    uchar: str = None
    controlKeyState: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class MOUSE_EVENT_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    FROM_LEFT_1ST_BUTTON_PRESSED: int = None
    FROM_LEFT_2ND_BUTTON_PRESSED: int = None
    FROM_LEFT_3RD_BUTTON_PRESSED: int = None
    FROM_LEFT_4TH_BUTTON_PRESSED: int = None
    RIGHTMOST_BUTTON_PRESSED: int = None
    CAPSLOCK_ON: int = None
    NUMLOCK_ON: int = None
    SCROLLLOCK_ON: int = None
    ENHANCED_KEY: int = None
    LEFT_ALT_PRESSED: int = None
    LEFT_CTRL_PRESSED: int = None
    RIGHT_ALT_PRESSED: int = None
    RIGHT_CTRL_PRESSED: int = None
    SHIFT_PRESSED: int = None
    DOUBLE_CLICK: int = None
    MOUSE_HWHEELED: int = None
    MOUSE_MOVED: int = None
    MOUSE_WHEELED: int = None
    mousePosition: "COORD" = None
    buttonState: int = None
    controlKeyState: int = None
    eventFlags: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class WINDOW_BUFFER_SIZE_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    size: "COORD" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class FOCUS_EVENT_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    setFocus: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    # Class Methods End


class MENU_EVENT_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    commandId: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    # Class Methods End


class INPUT_RECORD:

    # Class Fields Begin
    SIZEOF: int = None
    KEY_EVENT: int = None
    MOUSE_EVENT: int = None
    WINDOW_BUFFER_SIZE_EVENT: np.int16 = None
    FOCUS_EVENT: int = None
    MENU_EVENT: int = None
    eventType: np.int16 = None
    keyEvent: "KEY_EVENT_RECORD" = None
    mouseEvent: "MOUSE_EVENT_RECORD" = None
    windowBufferSizeEvent: "WINDOW_BUFFER_SIZE_RECORD" = None
    menuEvent: "MENU_EVENT_RECORD" = None
    focusEvent: "FOCUS_EVENT_RECORD" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    @staticmethod
    def memmove(dest: "INPUT_RECORD", src: ctypes.c_long, size: ctypes.c_long) -> None:
        pass

    # Class Methods End
