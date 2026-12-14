"""Optional native (x86-64 Linux) helper for ASCII-letter detection.

The shared object is loaded *lazily*: importing TypeX never crashes because
of a missing library. Only is_ascii_letter() needs it, and the raised error
contains the exact build command.
"""

from __future__ import annotations

import ctypes
from functools import lru_cache
from pathlib import Path

from core.config import get as config_get, resolve_path


def library_path() -> Path:
    return resolve_path(config_get("paths", "native_library", "build/libtypex.so"))


@lru_cache(maxsize=1)
def load_engine():
    """Load and configure libtypex.so, with actionable error messages."""
    path = library_path()
    if not path.exists():
        raise FileNotFoundError(
            f"Native library not found: {path}\n"
            "Build it on Linux x86-64 with: ./build.sh"
        )
    try:
        library = ctypes.CDLL(str(path))
    except OSError as exc:
        raise OSError(
            f"Cannot load {path}: {exc}\n"
            "The .so must be built for the current OS/architecture "
            "(x86-64 Linux). Run ./build.sh again."
        ) from exc

    library.tx_is_ascii_letter.argtypes = [ctypes.c_int]
    library.tx_is_ascii_letter.restype = ctypes.c_int
    return library


def is_ascii_letter(character: str) -> bool:
    if len(character) != 1:
        raise ValueError("Input must be exactly one character")
    return bool(load_engine().tx_is_ascii_letter(ord(character)))


def __getattr__(name: str):
    """Keep the old ``from core.native_engine import engine`` working."""
    if name == "engine":
        return load_engine()
    raise AttributeError(name)
