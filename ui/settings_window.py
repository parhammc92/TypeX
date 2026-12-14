"""Settings dialog. Saving writes config.json and clears the config cache."""

from __future__ import annotations

import json
import tkinter as tk
from tkinter import ttk

from core.config import CONFIG_PATH, get as config_get, load_config, reset_cache

FEATURE_LABELS = {
    "autocorrect": "تصحیح خودکار (Autocorrect)",
    "layout_detection": "تشخیص چیدمان کیبورد",
    "spell_check": "بررسی املا",
    "suggestions": "نمایش پیشنهادها",
    "rtl": "چیدمان راست-to-چپ",
}


class SettingsWindow(tk.Toplevel):
    def __init__(self, master, on_change=None):
        super().__init__(master)
        self.title("TypeX - Settings")
        self.geometry("420x360")
        self.resizable(False, False)
        self.configure(bg="#191d26")
        self._on_change = on_change

        features = config_get("features", default={})
        self.feature_vars = {
            key: tk.BooleanVar(value=bool(features.get(key, True)))
            for key in FEATURE_LABELS
        }
        self.ratio_var = tk.DoubleVar(
            value=float(config_get("limits", "autocorrect_min_ratio", 0.75))
        )
        self.min_length_var = tk.IntVar(
            value=int(config_get("limits", "short_word_autocorrect_min_length", 3))
        )

        tk.Label(
            self,
            text="تنظیمات TypeX",
            font=("Sans", 14, "bold"),
            bg="#191d26",
            fg="#ffffff",
        ).pack(anchor="w", padx=20, pady=(18, 10))

        for key, label in FEATURE_LABELS.items():
            ttk.Checkbutton(
                self, text=label, variable=self.feature_vars[key]
            ).pack(anchor="w", padx=20, pady=3)

        tk.Label(
            self,
            text="حداقل شباهت برای تصحیح خودکار",
            bg="#191d26",
            fg="#999999",
        ).pack(anchor="w", padx=20, pady=(14, 2))
        tk.Scale(
            self,
            from_=0.5,
            to=1.0,
            resolution=0.05,
            orient="horizontal",
            variable=self.ratio_var,
            bg="#191d26",
            fg="#ffffff",
            troughcolor="#222733",
            length=330,
        ).pack(anchor="w", padx=20)

        tk.Label(
            self,
            text="کوتاهترین طول کلمه قابل تصحیح",
            bg="#191d26",
            fg="#999999",
        ).pack(anchor="w", padx=20, pady=(8, 2))
        tk.Scale(
            self,
            from_=1,
            to=8,
            orient="horizontal",
            variable=self.min_length_var,
            bg="#191d26",
            fg="#ffffff",
            troughcolor="#222733",
            length=330,
        ).pack(anchor="w", padx=20)

        button_frame = tk.Frame(self, bg="#191d26")
        button_frame.pack(fill="x", padx=20, pady=16)
        ttk.Button(button_frame, text="ذخیره", command=self._save).pack(side="right")
        ttk.Button(
            button_frame, text="لغو", command=self.destroy
        ).pack(side="right", padx=8)

    def _save(self) -> None:
        config = load_config()
        for key, var in self.feature_vars.items():
            config["features"][key] = var.get()
        config["limits"]["autocorrect_min_ratio"] = round(self.ratio_var.get(), 2)
        config["limits"]["short_word_autocorrect_min_length"] = self.min_length_var.get()

        with CONFIG_PATH.open("w", encoding="utf-8") as file:
            json.dump(config, file, ensure_ascii=False, indent=2)
            file.write("\n")

        reset_cache()
        if self._on_change:
            self._on_change()
        self.destroy()
