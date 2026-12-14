"""TypeX core: language detection, layout conversion, spell checking,
suggestions, autocorrect and the optional native (assembly) helper.

Modules are import-safe: no GUI is created and the native library is loaded
lazily, so ``import core`` never fails on a machine without the .so file.
"""

__version__ = "0.2.0"
