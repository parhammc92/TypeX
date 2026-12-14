"""TypeX main window: layout detection + spell check + suggestions."""

from __future__ import annotations

import re
import tkinter as tk
from tkinter import ttk

from core.autocorrect import autocorrect_word
from core.config import get as config_get
from core.language_detector import detect_language
from core.layout_detector import detect_layout_error
from core.spell_checker import check_word
from core.suggestion_engine import suggest_words
from ui.settings_window import SettingsWindow
from ui.suggestion_popup import SuggestionPopup

WORD_RE = re.compile(r"[A-Za-z]+|[ء-يۀةپچژگ]+")


class TypeXWindow:
    def __init__(self, root):
        self.root = root
        colors = config_get("window", "colors", default={})
        self.colors = colors

        self.root.title(config_get("app", "title", "TypeX"))
        self.root.geometry(config_get("window", "geometry", "900x680"))
        self.root.minsize(*config_get("window", "min_size", [700, 500]))
        self.root.configure(bg=colors.get("background", "#111318"))

        self.popup = SuggestionPopup(root)
        self.setup_style()
        self.create_widgets()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use(config_get("window", "theme", "clam"))
        style.configure(
            "TButton",
            font=("Sans", 10, "bold"),
            padding=8,
            background=self.colors.get("button", "#30394a"),
            foreground=self.colors.get("text", "#ffffff"),
            borderwidth=0,
        )
        style.map(
            "TButton",
            background=[("active", self.colors.get("button_active", "#46536b"))],
        )

    def create_widgets(self):
        bg = self.colors.get("background", "#111318")
        panel = self.colors.get("panel", "#191d26")
        input_bg = self.colors.get("input", "#222733")
        text_fg = self.colors.get("text", "#ffffff")
        muted = self.colors.get("muted", "#999999")
        align = "right" if config_get("features", "rtl", True) else "left"

        header = tk.Frame(self.root, bg=bg)
        header.pack(fill="x", padx=30, pady=(25, 15))
        tk.Label(
            header, text=config_get("app", "name", "TypeX"),
            font=("Sans", 28, "bold"), bg=bg, fg=text_fg,
        ).pack(side="left")
        tk.Label(
            header, text="Smart Keyboard Assistant",
            font=("Sans", 10), bg=bg, fg=muted,
        ).pack(side="left", padx=15, pady=15)
        ttk.Button(header, text="⚙ تنظیمات", command=self.open_settings).pack(side="right")

        content = tk.Frame(self.root, bg=panel)
        content.pack(fill="both", expand=True, padx=30, pady=10)

        tk.Label(
            content, text="متن خود را وارد کنید",
            font=("Sans", 12, "bold"), bg=panel, fg=text_fg,
        ).pack(anchor="w", padx=20, pady=(20, 10))

        self.text_box = tk.Text(
            content, height=8, font=("Sans", 14), bg=input_bg, fg=text_fg,
            insertbackground=text_fg, relief="flat", wrap="word", undo=True,
            padx=12, pady=12, justify=align,
        )
        self.text_box.pack(fill="both", expand=True, padx=20)

        buttons = tk.Frame(content, bg=panel)
        buttons.pack(fill="x", padx=20, pady=15)
        ttk.Button(
            buttons, text="تشخیص چیدمان کیبورد", command=self.check_layout
        ).pack(side="left")
        ttk.Button(
            buttons, text="بررسی املا", command=self.check_spelling
        ).pack(side="left", padx=8)
        ttk.Button(
            buttons, text="پیشنهادها", command=self.show_suggestions
        ).pack(side="left")

        tk.Label(
            content, text="نتیجه", font=("Sans", 12, "bold"), bg=panel, fg=text_fg
        ).pack(anchor="w", padx=20, pady=5)

        self.result_box = tk.Text(
            content, height=5, font=("Sans", 12), bg=input_bg,
            fg=self.colors.get("accent", "#55d6a7"), relief="flat", wrap="word",
            padx=12, pady=12, state="disabled", justify=align,
        )
        self.result_box.pack(fill="x", padx=20, pady=(5, 20))

        self.status = tk.Label(
            self.root, text="TypeX is ready", font=("Sans", 9),
            bg=bg, fg=muted,
        )
        self.status.pack(anchor="w", padx=30, pady=12)

    # ---------- helpers ----------
    def show_result(self, text: str) -> None:
        self.result_box.config(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("1.0", text)
        self.result_box.config(state="disabled")

    def _input_text(self) -> str:
        return self.text_box.get("1.0", "end-1c")

    # ---------- actions ----------
    def check_layout(self) -> None:
        text = self._input_text()
        if not text.strip():
            self.show_result("")
            self.status.config(text="لطفاً متنی وارد کنید.")
            return
        result = detect_layout_error(text)
        self.show_result(result["converted"] if result["has_error"] else text)
        self.status.config(
            text=(
                "خطای چیدمان احتمالی تشخیص داده شد."
                if result["has_error"]
                else "چیدمان کیبورد مشکلی ندارد."
            )
            + f"  |  اطمینان: {int(result['confidence'] * 100)}%"
        )

    def check_spelling(self) -> None:
        text = self._input_text()
        if not text.strip():
            self.show_result("")
            self.status.config(text="لطفاً متنی وارد کنید.")
            return

        autocorrect = bool(config_get("features", "autocorrect", True))
        limit = int(config_get("limits", "suggestion_limit", 3))
        language = detect_language(text)

        parts: list[str] = []
        reports: list[str] = []
        position = 0

        for match in WORD_RE.finditer(text):
            word = match.group()
            parts.append(text[position:match.start()])
            word_language = detect_language(word)

            if word_language not in ("persian", "english") or check_word(word, word_language):
                parts.append(word)
            elif autocorrect:
                corrected = autocorrect_word(word, word_language)
                parts.append(corrected)
                reports.append(
                    f"{word} → {corrected}" if corrected != word
                    else f"{word} → پیشنهادی یافت نشد"
                )
            else:
                parts.append(word)
                suggestions = suggest_words(word, word_language, limit=limit)
                reports.append(
                    f"{word} → {', '.join(suggestions)}" if suggestions
                    else f"{word} → پیشنهادی یافت نشد"
                )
            position = match.end()

        parts.append(text[position:])
        corrected_text = "".join(parts)

        if autocorrect and corrected_text != text:
            self.text_box.delete("1.0", "end")
            self.text_box.insert("1.0", corrected_text)

        self.show_result("\n".join(reports) if reports else "هیچ اشتباه املایی یافت نشد.")
        self.status.config(
            text=f"زبان: {language} | تصحیح خودکار: {'ON' if autocorrect else 'OFF'}"
        )

    def show_suggestions(self) -> None:
        if not config_get("features", "suggestions", True):
            self.status.config(text="پیشنهادها در تنظیمات خاموش است.")
            return

        index = self.text_box.index("insert")
        line_start = f"{index.split('.')[0]}.0"
        before = self.text_box.get(line_start, index)
        words = WORD_RE.findall(before)
        word = words[-1] if words else ""

        if not word:
            self.status.config(text="ابتدا کلمهای بنویسید یا مکاننم را بعد از کلمه بگذارید.")
            return

        language = detect_language(word)
        if language not in ("persian", "english") or check_word(word, language):
            self.status.config(text=f"«{word}» درست است؛ پیشنهادی لازم نیست.")
            return

        limit = int(config_get("limits", "suggestion_limit", 3))
        suggestions = suggest_words(word, language, limit=limit)
        if not suggestions:
            self.status.config(text="پیشنهادی یافت نشد.")
            return

        self.popup.show(suggestions, lambda chosen: self._insert_suggestion(index, chosen))
        self.status.config(text=f"پیشنهادهایی برای «{word}»")

    def _insert_suggestion(self, index: str, word: str) -> None:
        self.text_box.insert(index, word)

    def open_settings(self) -> None:
        SettingsWindow(self.root, on_change=lambda: self.status.config(text="تنظیمات ذخیره شد."))


def main() -> None:
    root = tk.Tk()
    TypeXWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
