#!/usr/bin/env bash
# Build the optional native helper: asm/asm_engine.asm -> build/libtypex.so
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p build

for tool in nasm gcc; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "ERROR: '$tool' not found. Install nasm and gcc first." >&2
    exit 1
  fi
done

nasm -felf64 asm/asm_engine.asm -o build/asm_engine.o
gcc -shared -o build/libtypex.so build/asm_engine.o

echo "OK: build/libtypex.so"
file build/libtypex.so
