# Contributing to TypeX

Thanks for helping improve TypeX. Please read this before opening a PR.

## Setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

No third-party runtime dependency is allowed without a strong reason:
TypeX is intentionally stdlib-only (tkinter, json, ctypes, difflib).

## Development rules

- Keep modules import-safe on every platform: no GUI creation and no native
  library loading at import time (`core/native_engine.py` uses lazy loading).
- Public functions keep their existing signatures; add optional keyword
  arguments instead of breaking callers.
- Persian prose and English identifiers are both fine, but stay consistent
  inside a file.
- Add a test for every bug fix and every new core function.

## Adding dictionary words

Edit `dictionaries/persian.json` or `dictionaries/english.json`. Use the exact
shape users type (including ZWNJ where relevant). Words are normalised for
Arabic `ي/ك` and tatweel, but ZWNJ is preserved. Call
`spell_checker.reload_dictionaries()` after editing at runtime.

## Commit style

Use Conventional Commits:

```
feat(ui): add keyboard shortcut for suggestions
fix(layout): preserve trailing whitespace
docs: clarify native build steps
test: cover config merge behaviour
chore: bump version to 0.3.0
```

## Pull requests

1. Fork / branch from `main`.
2. Run the full test suite.
3. Describe what changed and why; include before/after behaviour for bug fixes.
4. Keep PRs focused — one feature or one fix per PR.

## Native helper

`asm/asm_engine.asm` targets Linux x86-64 (SysV ABI, input in `EDI`, output in
`EAX`). Changes must keep `build.sh` working and the `ctypes` signature in
`core/native_engine.py` in sync.
