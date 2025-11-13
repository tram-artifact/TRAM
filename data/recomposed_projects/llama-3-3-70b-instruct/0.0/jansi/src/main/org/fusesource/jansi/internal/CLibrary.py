from __future__ import annotations

# Imports Begin
import ctypes
import numpy as np

# Imports End


class CLibrary:

    # Class Fields Begin
    LOADED: bool = None
    STDOUT_FILENO: int = None
    STDERR_FILENO: int = None
    HAVE_ISATTY: bool = None
    HAVE_TTYNAME: bool = None
    TCSANOW: int = None
    TCSADRAIN: int = None
    TCSAFLUSH: int = None
    TIOCGETA: int = None
    TIOCSETA: int = None
    TIOCGETD: int = None
    TIOCSETD: int = None
    TIOCGWINSZ: int = None
    TIOCSWINSZ: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    @staticmethod
    def isatty(fd: ctypes.c_int) -> ctypes.c_int:
        pass

    @staticmethod
    def ttyname(filedes: ctypes.c_int) -> str:
        pass

    @staticmethod
    def openpty(
        amaster: ctypes.POINTER(ctypes.c_int),
        aslave: ctypes.POINTER(ctypes.c_int),
        name: bytes,
        termios: "Termios",
        winsize: "WinSize",
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def tcgetattr(filedes: ctypes.c_int, termios: "Termios") -> ctypes.c_int:
        pass

    @staticmethod
    def tcsetattr(
        filedes: ctypes.c_int, optional_actions: ctypes.c_int, termios: "Termios"
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def ioctl(
        filedes: ctypes.c_int, request: ctypes.c_long, params: "WinSize"
    ) -> ctypes.c_int:
        pass

    # Class Methods End


class WinSize:

    # Class Fields Begin
    SIZEOF: int = None
    ws_row: np.int16 = None
    ws_col: np.int16 = None
    ws_xpixel: np.int16 = None
    ws_ypixel: np.int16 = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    def __init__(self, ws_row: int, ws_col: np.int16) -> None:
        pass

    # Class Methods End


class Termios:

    # Class Fields Begin
    SIZEOF: int = None
    c_iflag: int = None
    c_oflag: int = None
    c_cflag: int = None
    c_lflag: int = None
    c_cc: bytes = None
    c_ispeed: int = None
    c_ospeed: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __init() -> None:
        pass

    # Class Methods End
