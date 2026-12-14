# Changelog

All notable changes to this project are documented here.

## [0.2.0] - 2026-12-14

### Added

- Entry point `main.py`, JSON configuration with defaults (`core/config.py`).
- tkinter UI with layout detection, spelling check, suggestion popup and
  settings dialog.
- Optional x86-64 assembly helper and `build.sh`.
- Unit test suite (core modules, config, native helper).

### Fixed

- Native library is loaded lazily; importing TypeX no longer fails without
  `libtypex.so`.
- Layout conversion preserves whitespace and newlines.
- Reverse keyboard map keeps letters instead of punctuation on ambiguous
  glyphs (`ز`, `پ`).
- Autocorrect applies only when similarity and word-length thresholds pass.
- Persian/Arabic look-alike characters are normalised before dictionary lookup.
- RTL alignment applies to newly typed text, not only the initial widget state.

## [0.1.0] - 2026-12-13

- Initial local prototype: language detection, layout conversion, spell checker,
  suggestion engine and basic tkinter window.
