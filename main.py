"""
Dell Keyboard FX
A safe, software-only keyboard-backlight visualizer for Dell Latitude laptops.

IMPORTANT:
The Latitude 5400 has a white keyboard backlight with firmware-controlled
brightness levels. This application animates an on-screen preview only. It
does not write to the embedded controller or claim to animate the physical
keyboard.
"""
import math
import tkinter as tk
from tkinter import ttk

BG = "#0b0d10"
PANEL = "#14181e"
PANEL_2 = "#1b2129"
TEXT = "#edf2f7"
MUTED = "#929eaa"
ACCENT = "#d9e2ec"
KEY_OFF = "#252c35"
KEY_ON = "#dce5ee"


class KeyboardFX:
    def __init__(self, root):
        self.root = root
        self.root.title("Dell Keyboard FX")
        self.root.geometry("900x650")
        self.root.minsize(760, 570)
        self.root.configure(bg=BG)

        self.effect = tk.StringVar(value="Wave")
        self.speed = tk.DoubleVar(value=1.0)
        self.level = tk.IntVar(value=2)
        self.running = True
        self.phase = 0.0
        self.keys = []
        self._style()
        self._build()
        self._tick()
        self.root.protocol("WM_DELETE_WINDOW", self._close)

    def _style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=PANEL_2,
                        background=PANEL_2, foreground=TEXT,
                        arrowcolor=TEXT, bordercolor=PANEL_2)
        style.map("TCombobox", fieldbackground=[("readonly", PANEL_2)],
                  foreground=[("readonly", TEXT)])
        style.configure("Horizontal.TScale", background=PANEL,
                        troughcolor=PANEL_2)

    def _build(self):
        outer = tk.Frame(self.root, bg=BG, padx=28, pady=22)
        outer.pack(fill="both", expand=True)

        header = tk.Frame(outer, bg=BG)
        header.pack(fill="x")
        tk.Label(header, text="DELL KEYBOARD FX", bg=BG, fg=TEXT,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w")
        tk.Label(header, text="A minimal backlight visualizer",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(3, 0))

        preview_card = tk.Frame(outer, bg=PANEL, padx=18, pady=16)
        preview_card.pack(fill="both", expand=True, pady=(22, 14))
        top = tk.Frame(preview_card, bg=PANEL)
        top.pack(fill="x", pady=(0, 14))
        tk.Label(top, text="LIVE PREVIEW", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(side="left")
        self.status = tk.Label(top, text="● PREVIEW RUNNING", bg=PANEL,
                               fg="#aebdca", font=("Segoe UI", 9, "bold"))
        self.status.pack(side="right")

        self.canvas = tk.Canvas(preview_card, bg="#090b0e",
                                highlightthickness=0, height=280)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda _e: self._draw_keyboard())

        controls = tk.Frame(outer, bg=PANEL, padx=18, pady=15)
        controls.pack(fill="x")
        left = tk.Frame(controls, bg=PANEL)
        left.pack(side="left", fill="x", expand=True)
        tk.Label(left, text="EFFECT", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        self.effect_box = ttk.Combobox(left, textvariable=self.effect,
                                       values=("Wave", "Breathe", "Pulse", "Static", "Off"),
                                       state="readonly", width=18)
        self.effect_box.pack(anchor="w", pady=(6, 0))
        self.effect_box.bind("<<ComboboxSelected>>", lambda _e: self._update_status())

        mid = tk.Frame(controls, bg=PANEL)
        mid.pack(side="left", fill="x", expand=True, padx=(30, 10))
        tk.Label(mid, text="ANIMATION SPEED", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ttk.Scale(mid, from_=0.2, to=2.5, variable=self.speed,
                  orient="horizontal").pack(fill="x", pady=(10, 0))

        right = tk.Frame(controls, bg=PANEL)
        right.pack(side="right")
        tk.Label(right, text="PREVIEW LEVEL", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        levels = tk.Frame(right, bg=PANEL)
        levels.pack(anchor="w", pady=(8, 0))
        for n, label in enumerate(("Off", "Dim", "Bright")):
            tk.Radiobutton(levels, text=label, variable=self.level,
                           value=n, bg=PANEL, fg=TEXT, selectcolor=PANEL_2,
                           activebackground=PANEL, activeforeground=TEXT,
                           font=("Segoe UI", 8), command=self._draw_keyboard
                           ).pack(side="left", padx=(0, 7))

        note = tk.Frame(outer, bg=BG)
        note.pack(fill="x", pady=(12, 0))
        tk.Label(note, text="HARDWARE NOTE", bg=BG, fg=ACCENT,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(note,
                 text="This is an on-screen animation preview. Your Latitude 5400 uses a white, firmware-controlled backlight; software cannot create a physical wave effect or change its firmware brightness levels.",
                 bg=BG, fg=MUTED, justify="left", wraplength=820,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(4, 0))

    def _draw_keyboard(self):
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 500)
        h = max(c.winfo_height(), 220)
        c.create_text(18, 15, text="LATITUDE 5400  /  KEYBOARD SIMULATION",
                      anchor="nw", fill="#647180", font=("Segoe UI", 8, "bold"))

        rows = [
            list("1234567890") + ["-", "="],
            list("QWERTYUIOP") + ["[", "]"],
            list("ASDFGHJKL") + [";", "'"],
            list("ZXCVBNM") + [",", ".", "/"],
        ]
        key_w, key_h, gap = 38, 32, 6
        row_gap = 10
        total_h = len(rows) * key_h + (len(rows) - 1) * row_gap
        y0 = max(50, (h - total_h) / 2)
        self.keys = []
        for ri, row in enumerate(rows):
            row_width = len(row) * key_w + (len(row) - 1) * gap
            x0 = (w - row_width) / 2
            for ci, char in enumerate(row):
                x = x0 + ci * (key_w + gap)
                y = y0 + ri * (key_h + row_gap)
                item = c.create_rectangle(x, y, x + key_w, y + key_h,
                                          radius=5, fill=KEY_OFF,
                                          outline="#39434e", width=1)
                label = c.create_text(x + key_w / 2, y + key_h / 2,
                                      text=char, fill="#aeb9c5",
                                      font=("Segoe UI", 9, "bold"))
                self.keys.append((item, label, ri, ci, len(row)))
        # Spacebar row
        sw = 260
        sx = (w - sw) / 2
        sy = y0 + 4 * (key_h + row_gap)
        self.keys.append((c.create_rectangle(sx, sy, sx + sw, sy + key_h,
                                              fill=KEY_OFF, outline="#39434e"),
                          c.create_text(w / 2, sy + key_h / 2, text="SPACE",
                                        fill="#aeb9c5", font=("Segoe UI", 8)),
                          4, 0, 1))
        self._animate_colors()

    def _animate_colors(self):
        mode = self.effect.get()
        brightness = (0.0, 0.35, 1.0)[self.level.get()]
        for rect, label, row, col, row_len in self.keys:
            if mode == "Off" or brightness == 0:
                strength = 0
            elif mode == "Static":
                strength = brightness
            elif mode == "Breathe":
                strength = brightness * (0.22 + 0.78 * (0.5 + 0.5 * math.sin(self.phase)))
            elif mode == "Pulse":
                strength = brightness * (1.0 if math.sin(self.phase * 1.7) > 0.25 else 0.12)
            else:
                position = col / max(row_len - 1, 1)
                strength = brightness * (0.12 + 0.88 *
                    (0.5 + 0.5 * math.cos((position * math.tau) - self.phase)))
            shade = int(37 + strength * 185)
            color = f"#{shade:02x}{shade:02x}{min(255, shade + 7):02x}"
            self.canvas.itemconfigure(rect, fill=color)
            self.canvas.itemconfigure(label, fill="#ffffff" if strength > 0.35 else "#aeb9c5")

    def _update_status(self):
        self.status.configure(text="● PREVIEW RUNNING" if self.effect.get() != "Off"
                              else "● PREVIEW OFF")
        self._animate_colors()

    def _tick(self):
        if not self.running:
            return
        self.phase += 0.055 * self.speed.get()
        self._animate_colors()
        self.root.after(35, self._tick)

    def _close(self):
        self.running = False
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = KeyboardFX(root)
    root.mainloop()
