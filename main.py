"""TypeX — Smart Keyboard Assistant.

نقطهٔ ورودی اصلی برنامه:

    python main.py

واقعیت رابط کاربری در ``ui/main_window.py`` قرار دارد. این فایل فقط مسیر
پروژه را به ``sys.path`` اضافه میکند تا اجرا از هر دایرکتوری کار کند.
"""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from ui.main_window import main  # noqa: E402  (بعد از تنظیم sys.path)


if __name__ == "__main__":
    main()
