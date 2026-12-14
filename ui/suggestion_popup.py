"""Small reusable popup that shows word suggestions."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class SuggestionPopup(tk.Toplevel):
    def __init__(self, master, title: str = "TypeX - Suggestions"):
        super().__init__(master)
        self.withdraw()
        self.title(title)
        self.geometry("360x240")
        self.resizable(False, False)
        self.configure(bg="#191d26")

        self._on_select = None

        tk.Label(
            self,
            text="پیشنهادها (روی گزینه دوبار کلیک کنید)",
            font=("Sans", 10, "bold"),
            bg="#191d26",
            fg="#ffffff",
        ).pack(anchor="w", padx=12, pady=(12, 6))

        self.listbox = tk.Listbox(
            self,
            font=("Sans", 12),
            bg="#222733",
            fg="#55d6a7",
            selectbackground="#30394a",
            relief="flat",
            justify="right",
        )
        self.listbox.pack(fill="both", expand=True, padx=12)
        self.listbox.bind("<Double-Button-1>", self._choose)

        ttk.Button(self, text="Insert / درج", command=self._choose).pack(
            anchor="e", padx=12, pady=10
        )
        self.protocol("WM_DELETE_WINDOW", self.withdraw)

    def show(self, suggestions: list[str], on_select) -> None:
        self._on_select = on_select
        self.listbox.delete(0, "end")
        for word in suggestions:
            self.listbox.insert("end", word)
        if suggestions:
            self.listbox.selection_set(0)
        self.deiconify()
        self.lift()
        self.focus_set()

    def _choose(self, event=None) -> None:
        selection = self.listbox.curselection()
        if selection and self._on_select:
            self._on_select(self.listbox.get(selection[0]))
        self.withdraw()
