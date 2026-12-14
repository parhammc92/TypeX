# TypeX — Smart Keyboard Assistant

A small, offline typing assistant for Persian and English. TypeX detects
wrong-keyboard-layout text, checks spelling, suggests words and applies
conservative autocorrection. It uses only the Python standard library.

دستیار تایپ محلی و آفلاین برای فارسی و انگلیسی: تشخیص اشتباه چیدمان کیبورد،
بررسی املا، پیشنهاد کلمه و تصحیح خودکار محافظهکارانه.

## Features

| Feature | Status |
|---|---|
| Language detection (Persian / English / mixed) | ✅ |
| Persian keyboard layout conversion + error detection | ✅ |
| Local dictionaries + word suggestions (`difflib`) | ✅ |
| Conservative autocorrection (similarity threshold) | ✅ |
| tkinter UI: layout / spelling / suggestions / settings | ✅ |
| Optional x86-64 assembly helper (`tx_is_ascii_letter`) | ✅ |
| Unit tests | ✅ |
| System-wide keyboard hook / IME | ❌ planned |
| Next-word prediction (trie / bigram) | ❌ planned |

## Quick start

```bash
git clone https://github.com/parhammc92/TypeX.git
cd TypeX
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt   # no runtime deps
.venv/bin/python main.py
```

On Windows use `.venv\Scripts\python.exe main.py`.

The native helper is optional: without it the app still works, and only
`core.native_engine.is_ascii_letter()` raises a clear "run ./build.sh" error.

## Build the native helper (Linux x86-64 only)

```bash
./build.sh
# nasm -felf64 asm/asm_engine.asm -o build/asm_engine.o
# gcc -shared -o build/libtypex.so build/asm_engine.o
```

Requires `nasm` and `gcc`. Build output goes to `build/` and is gitignored.
Native tests are skipped automatically when the library is not present.

## Tests

```bash
.venv/bin/python -m unittest discover -s tests -v
```

## Project layout

```
main.py                 entry point
config.json             colours, feature flags, paths, thresholds
build.sh                NASM + GCC -> libtypex.so
asm/asm_engine.asm      tx_is_ascii_letter (x86-64 SysV: EDI -> EAX)
core/                   config, language, layout, spell, suggestions, autocorrect, native
ui/                     main window, suggestion popup, settings window
dictionaries/           persian.json, english.json
tests/                  unittest suite
```

## Configuration

`config.json` is merged over built-in defaults, so deleting a key is safe.
Changing it from the ⚙ Settings window clears the cache immediately; editing
it by hand requires a restart.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and PRs are welcome.

## License

[MIT](LICENSE)
