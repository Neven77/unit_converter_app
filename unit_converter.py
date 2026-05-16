import tkinter as tk
from tkinter import ttk

# Umrechnungstabellen: Alle Einheiten relativ zu einer Basiseinheit
CATEGORIES: dict[str, dict[str, float]] = {
    "Länge": {
        "Meter (m)": 1.0,
        "Kilometer (km)": 1000.0,
        "Zentimeter (cm)": 0.01,
        "Millimeter (mm)": 0.001,
        "Mikrometer (µm)": 1e-6,
        "Meile (mi)": 1609.344,
        "Yard (yd)": 0.9144,
        "Fuß (ft)": 0.3048,
        "Zoll (in)": 0.0254,
        "Seemeile (nmi)": 1852.0,
    },
    "Gewicht": {
        "Kilogramm (kg)": 1.0,
        "Gramm (g)": 0.001,
        "Milligramm (mg)": 1e-6,
        "Tonne (t)": 1000.0,
        "Pfund (lb)": 0.453592,
        "Unze (oz)": 0.0283495,
    },
    "Fläche": {
        "Quadratmeter (m²)": 1.0,
        "Quadratkilometer (km²)": 1e6,
        "Hektar (ha)": 10000.0,
        "Ar (a)": 100.0,
        "Quadratzentimeter (cm²)": 1e-4,
        "Quadratfuß (ft²)": 0.092903,
        "Acre": 4046.86,
    },
    "Volumen": {
        "Liter (L)": 1.0,
        "Milliliter (mL)": 0.001,
        "Kubikmeter (m³)": 1000.0,
        "Kubikzentimeter (cm³)": 0.001,
        "Gallone US (gal)": 3.78541,
        "Quart US (qt)": 0.946353,
        "Pint US (pt)": 0.473176,
        "Flüssigunze US (fl oz)": 0.0295735,
    },
    "Temperatur": {
        "Celsius (°C)": None,
        "Fahrenheit (°F)": None,
        "Kelvin (K)": None,
    },
    "Geschwindigkeit": {
        "Meter/Sekunde (m/s)": 1.0,
        "Kilometer/Stunde (km/h)": 1 / 3.6,
        "Meilen/Stunde (mph)": 0.44704,
        "Knoten (kn)": 0.514444,
        "Fuß/Sekunde (ft/s)": 0.3048,
    },
    "Zeit": {
        "Sekunde (s)": 1.0,
        "Millisekunde (ms)": 0.001,
        "Minute (min)": 60.0,
        "Stunde (h)": 3600.0,
        "Tag (d)": 86400.0,
        "Woche": 604800.0,
        "Jahr (365d)": 31536000.0,
    },
    "Druck": {
        "Pascal (Pa)": 1.0,
        "Kilopascal (kPa)": 1000.0,
        "Bar": 100000.0,
        "Millibar (mbar)": 100.0,
        "Atmosphäre (atm)": 101325.0,
        "PSI": 6894.76,
        "mmHg": 133.322,
    },
}


def convert(value: float, category: str, from_unit: str, to_unit: str) -> float:
    """Rechnet *value* von *from_unit* nach *to_unit* innerhalb einer Kategorie um."""
    if category == "Temperatur":
        return _convert_temperature(value, from_unit, to_unit)

    table = CATEGORIES[category]
    base_value = value * table[from_unit]
    return base_value / table[to_unit]


def _convert_temperature(value: float, from_u: str, to_u: str) -> float:
    # Erst in Celsius umrechnen
    if from_u.startswith("Celsius"):
        c = value
    elif from_u.startswith("Fahrenheit"):
        c = (value - 32) * 5 / 9
    else:  # Kelvin
        c = value - 273.15

    # Dann in Zieleinheit
    if to_u.startswith("Celsius"):
        return c
    elif to_u.startswith("Fahrenheit"):
        return c * 9 / 5 + 32
    else:  # Kelvin
        return c + 273.15


# ── Farben & Design-Konstanten ──────────────────────────────────────────────
COL_BG        = "#1e1e2e"       # Hintergrund (dunkel)
COL_CARD      = "#2a2a3c"       # Karten-Hintergrund
COL_ACCENT    = "#7c3aed"       # Akzentfarbe (violett)
COL_ACCENT_HV = "#9333ea"       # Akzent-Hover
COL_SUCCESS   = "#22c55e"       # Grün für Ergebnis
COL_TEXT      = "#e2e8f0"       # Heller Text
COL_TEXT_DIM  = "#94a3b8"       # Gedimmter Text
COL_INPUT_BG  = "#374151"       # Eingabefeld-Hintergrund
COL_INPUT_FG  = "#f8fafc"       # Eingabefeld-Text
COL_SWAP      = "#f59e0b"       # Tauschen-Button (amber)
COL_SWAP_HV   = "#d97706"
COL_RESET     = "#64748b"       # Zurücksetzen (grau)
COL_RESET_HV  = "#475569"
COL_ERROR     = "#ef4444"       # Fehlerfarbe

CATEGORY_COLORS: dict[str, str] = {
    "Länge":           "#3b82f6",
    "Gewicht":         "#ef4444",
    "Fläche":          "#22c55e",
    "Volumen":         "#06b6d4",
    "Temperatur":      "#f97316",
    "Geschwindigkeit":  "#8b5cf6",
    "Zeit":            "#ec4899",
    "Druck":           "#14b8a6",
}

CATEGORY_ICONS: dict[str, str] = {
    "Länge":           "📏",
    "Gewicht":         "⚖️",
    "Fläche":          "📐",
    "Volumen":         "🧪",
    "Temperatur":      "🌡️",
    "Geschwindigkeit":  "🚀",
    "Zeit":            "⏱️",
    "Druck":           "💨",
}


class UnitConverterApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("⚡ Maßeinheiten-Umrechner")
        root.geometry("560x620")
        root.minsize(520, 580)
        root.configure(bg=COL_BG)
        root.resizable(True, True)

        # --- Header ---
        header = tk.Frame(root, bg=COL_ACCENT, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header, text="⚡ Maßeinheiten-Umrechner",
            font=("Segoe UI", 16, "bold"), fg="white", bg=COL_ACCENT,
        ).pack(expand=True)

        # --- Scrollbarer Hauptbereich ---
        container = tk.Frame(root, bg=COL_BG)
        container.pack(fill="both", expand=True, padx=20, pady=12)

        # --- Kategorie-Buttons ---
        cat_label = tk.Label(
            container, text="Kategorie wählen", font=("Segoe UI", 10, "bold"),
            fg=COL_TEXT_DIM, bg=COL_BG, anchor="w",
        )
        cat_label.pack(fill="x", pady=(0, 6))

        cat_frame = tk.Frame(container, bg=COL_BG)
        cat_frame.pack(fill="x", pady=(0, 12))

        self.cat_var = tk.StringVar(value=list(CATEGORIES.keys())[0])
        self.cat_buttons: dict[str, tk.Button] = {}

        for i, cat in enumerate(CATEGORIES):
            color = CATEGORY_COLORS.get(cat, COL_ACCENT)
            icon = CATEGORY_ICONS.get(cat, "")
            btn = tk.Button(
                cat_frame, text=f"{icon}\n{cat}",
                font=("Segoe UI", 8), fg="white", bg=color,
                activebackground=color, activeforeground="white",
                bd=0, relief="flat", cursor="hand2", width=9, height=3,
                command=lambda c=cat: self._select_category(c),
            )
            btn.grid(row=i // 4, column=i % 4, padx=3, pady=3, sticky="nsew")
            self.cat_buttons[cat] = btn

        for c in range(4):
            cat_frame.columnconfigure(c, weight=1)

        # --- Konvertierungs-Karte ---
        card = tk.Frame(container, bg=COL_CARD, bd=0, highlightthickness=1,
                        highlightbackground="#3f3f5c")
        card.pack(fill="x", pady=(0, 12), ipady=12)

        inner = tk.Frame(card, bg=COL_CARD)
        inner.pack(fill="x", padx=20, pady=8)

        # Von-Einheit
        tk.Label(inner, text="VON", font=("Segoe UI", 8, "bold"),
                 fg=COL_TEXT_DIM, bg=COL_CARD, anchor="w").grid(
            row=0, column=0, sticky="w", pady=(0, 2)
        )
        self.from_var = tk.StringVar()
        self.from_combo = ttk.Combobox(
            inner, textvariable=self.from_var, state="readonly", width=28,
            font=("Segoe UI", 10),
        )
        self.from_combo.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        self.from_combo.bind("<<ComboboxSelected>>", lambda _: self._live_convert())

        # Eingabefeld
        tk.Label(inner, text="WERT", font=("Segoe UI", 8, "bold"),
                 fg=COL_TEXT_DIM, bg=COL_CARD, anchor="w").grid(
            row=2, column=0, sticky="w", pady=(0, 2)
        )
        self.input_var = tk.StringVar(value="1")
        self.input_entry = tk.Entry(
            inner, textvariable=self.input_var, font=("Segoe UI", 14, "bold"),
            bg=COL_INPUT_BG, fg=COL_INPUT_FG, insertbackground=COL_INPUT_FG,
            bd=0, relief="flat", highlightthickness=2,
            highlightcolor=COL_ACCENT, highlightbackground="#4b5563",
        )
        self.input_entry.grid(row=3, column=0, sticky="ew", pady=(0, 10), ipady=6)
        self.input_var.trace_add("write", lambda *_: self._live_convert())

        # Swap-Zeile
        swap_frame = tk.Frame(inner, bg=COL_CARD)
        swap_frame.grid(row=4, column=0, sticky="ew", pady=4)

        swap_line_l = tk.Frame(swap_frame, bg="#3f3f5c", height=1)
        swap_line_l.pack(side="left", fill="x", expand=True, pady=8)

        self.swap_btn = tk.Button(
            swap_frame, text="⇅  Tauschen", font=("Segoe UI", 9, "bold"),
            fg="white", bg=COL_SWAP, activebackground=COL_SWAP_HV,
            activeforeground="white", bd=0, relief="flat", cursor="hand2",
            padx=14, pady=4, command=self._swap,
        )
        self.swap_btn.pack(side="left", padx=10)
        self.swap_btn.bind("<Enter>", lambda e: e.widget.config(bg=COL_SWAP_HV))
        self.swap_btn.bind("<Leave>", lambda e: e.widget.config(bg=COL_SWAP))

        swap_line_r = tk.Frame(swap_frame, bg="#3f3f5c", height=1)
        swap_line_r.pack(side="left", fill="x", expand=True, pady=8)

        # Nach-Einheit
        tk.Label(inner, text="NACH", font=("Segoe UI", 8, "bold"),
                 fg=COL_TEXT_DIM, bg=COL_CARD, anchor="w").grid(
            row=5, column=0, sticky="w", pady=(0, 2)
        )
        self.to_var = tk.StringVar()
        self.to_combo = ttk.Combobox(
            inner, textvariable=self.to_var, state="readonly", width=28,
            font=("Segoe UI", 10),
        )
        self.to_combo.grid(row=6, column=0, sticky="ew")
        self.to_combo.bind("<<ComboboxSelected>>", lambda _: self._live_convert())

        inner.columnconfigure(0, weight=1)

        # --- Ergebnis-Karte ---
        result_card = tk.Frame(container, bg="#1a3a2a", bd=0,
                               highlightthickness=1, highlightbackground="#2d5a3d")
        result_card.pack(fill="x", pady=(0, 10), ipady=10)

        self.result_var = tk.StringVar(value="—")
        self.result_label = tk.Label(
            result_card, textvariable=self.result_var,
            font=("Segoe UI", 18, "bold"), fg=COL_SUCCESS, bg="#1a3a2a",
            anchor="center",
        )
        self.result_label.pack(expand=True, padx=16, pady=4)

        self.formula_var = tk.StringVar(value="")
        tk.Label(
            result_card, textvariable=self.formula_var,
            font=("Segoe UI", 9), fg=COL_TEXT_DIM, bg="#1a3a2a", anchor="center",
        ).pack(padx=16)

        # --- Aktions-Buttons ---
        action_frame = tk.Frame(container, bg=COL_BG)
        action_frame.pack(fill="x")

        self.convert_btn = tk.Button(
            action_frame, text="✨ Umrechnen", font=("Segoe UI", 11, "bold"),
            fg="white", bg=COL_ACCENT, activebackground=COL_ACCENT_HV,
            activeforeground="white", bd=0, relief="flat", cursor="hand2",
            padx=20, pady=8, command=self._convert,
        )
        self.convert_btn.pack(side="left", expand=True, fill="x", padx=(0, 4))
        self.convert_btn.bind("<Enter>", lambda e: e.widget.config(bg=COL_ACCENT_HV))
        self.convert_btn.bind("<Leave>", lambda e: e.widget.config(bg=COL_ACCENT))

        self.reset_btn = tk.Button(
            action_frame, text="↺ Zurücksetzen", font=("Segoe UI", 10),
            fg="white", bg=COL_RESET, activebackground=COL_RESET_HV,
            activeforeground="white", bd=0, relief="flat", cursor="hand2",
            padx=14, pady=8, command=self._reset,
        )
        self.reset_btn.pack(side="left", padx=(4, 0))
        self.reset_btn.bind("<Enter>", lambda e: e.widget.config(bg=COL_RESET_HV))
        self.reset_btn.bind("<Leave>", lambda e: e.widget.config(bg=COL_RESET))

        # --- ttk Combobox Styling ---
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox",
                        fieldbackground=COL_INPUT_BG, background=COL_INPUT_BG,
                        foreground=COL_INPUT_FG, arrowcolor=COL_TEXT,
                        borderwidth=0, relief="flat")
        style.map("TCombobox",
                  fieldbackground=[("readonly", COL_INPUT_BG)],
                  foreground=[("readonly", COL_INPUT_FG)],
                  selectbackground=[("readonly", COL_INPUT_BG)],
                  selectforeground=[("readonly", COL_INPUT_FG)])
        root.option_add("*TCombobox*Listbox.background", COL_CARD)
        root.option_add("*TCombobox*Listbox.foreground", COL_TEXT)
        root.option_add("*TCombobox*Listbox.selectBackground", COL_ACCENT)
        root.option_add("*TCombobox*Listbox.selectForeground", "white")

        # --- Standard-Auswahl ---
        self._select_category(list(CATEGORIES.keys())[0])

        # Enter-Taste löst Umrechnung aus
        root.bind("<Return>", lambda _: self._convert())

    # --- Callbacks -----------------------------------------------------------

    def _select_category(self, cat: str) -> None:
        self.cat_var.set(cat)
        # Buttons optisch hervorheben
        for name, btn in self.cat_buttons.items():
            color = CATEGORY_COLORS.get(name, COL_ACCENT)
            if name == cat:
                btn.config(relief="solid", highlightthickness=2,
                           highlightbackground="white", bg=color)
            else:
                btn.config(relief="flat", highlightthickness=0,
                           bg=self._dim_color(color))
        self._on_category_change()

    @staticmethod
    def _dim_color(hex_color: str) -> str:
        """Farbe etwas abdunkeln für inaktive Buttons."""
        r, g, b = int(hex_color[1:3], 16), int(hex_color[3:5], 16), int(hex_color[5:7], 16)
        factor = 0.55
        return f"#{int(r*factor):02x}{int(g*factor):02x}{int(b*factor):02x}"

    def _on_category_change(self, _event: object = None) -> None:
        units = list(CATEGORIES[self.cat_var.get()].keys())
        self.from_combo["values"] = units
        self.to_combo["values"] = units
        self.from_combo.current(0)
        self.to_combo.current(1 if len(units) > 1 else 0)
        self.result_var.set("—")
        self.formula_var.set("")
        self._live_convert()

    def _live_convert(self) -> None:
        """Rechnet live bei jeder Eingabeänderung um."""
        raw = self.input_var.get().strip()
        if not raw:
            self.result_var.set("—")
            self.formula_var.set("")
            return
        try:
            value = float(raw.replace(",", "."))
        except ValueError:
            self.result_var.set("⚠ Ungültige Eingabe")
            self.result_label.config(fg=COL_ERROR)
            self.formula_var.set("")
            return

        self.result_label.config(fg=COL_SUCCESS)
        result = convert(value, self.cat_var.get(), self.from_var.get(), self.to_var.get())
        self.result_var.set(f"{self._fmt(result)}  {self.to_var.get()}")
        self.formula_var.set(
            f"{self._fmt(value)} {self.from_var.get()}  →  {self._fmt(result)} {self.to_var.get()}"
        )

    def _convert(self) -> None:
        self._live_convert()

    @staticmethod
    def _fmt(result: float) -> str:
        if result == 0:
            return "0"
        if abs(result) >= 1e9 or abs(result) < 1e-6:
            return f"{result:.6e}"
        if result == int(result):
            return f"{int(result):,}".replace(",", ".")
        return f"{result:,.10g}".replace(",", "X").replace(".", ",").replace("X", ".")

    def _swap(self) -> None:
        f, t = self.from_combo.current(), self.to_combo.current()
        self.from_combo.current(t)
        self.to_combo.current(f)
        self._live_convert()

    def _reset(self) -> None:
        self.input_var.set("1")
        self._select_category(list(CATEGORIES.keys())[0])


if __name__ == "__main__":
    root = tk.Tk()
    UnitConverterApp(root)
    root.mainloop()
