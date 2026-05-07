import os
import tkinter as tk
from tkinter import font as tkfont
import subprocess

ROOT_DIR = r"C:\Users\bruce\OneDrive\Desktop"

FILE_COLORS = {
    ".txt":  "#1a3a4a", ".pdf":  "#3a1a1a", ".doc":  "#1a2a3a", ".docx": "#1a2a3a",
    ".xlsx": "#1a3a1a", ".xls":  "#1a3a1a", ".csv":  "#1a3a2a", ".pptx": "#3a2a1a",
    ".ppt":  "#3a2a1a", ".py":   "#1a1a4a", ".js":   "#2a2a1a", ".ts":   "#1a2a4a",
    ".html": "#3a1a2a", ".css":  "#1a3a3a", ".json": "#2a1a3a", ".xml":  "#3a2a2a",
    ".jpg":  "#3a2a0a", ".jpeg": "#3a2a0a", ".png":  "#2a3a0a", ".gif":  "#3a0a2a",
    ".mp3":  "#2a0a3a", ".wav":  "#1a0a3a", ".mp4":  "#3a0a1a", ".mov":  "#2a0a2a",
    ".zip":  "#1a1a2a", ".rar":  "#1a1a2a", ".exe":  "#2a0a0a",
    "folder": "#0a2a3a",
}

ICONS = {
    "folder": "📁", ".txt": "📄", ".pdf": "📕", ".doc": "📘", ".docx": "📘",
    ".xlsx": "📗", ".xls": "📗", ".csv": "📊", ".pptx": "📙", ".ppt": "📙",
    ".py": "🐍", ".js": "📜", ".ts": "📜", ".html": "🌐", ".css": "🎨",
    ".json": "🗂", ".mp3": "🎵", ".wav": "🎵", ".mp4": "🎬", ".mov": "🎬",
    ".jpg": "🖼", ".jpeg": "🖼", ".png": "🖼", ".gif": "🖼",
    ".zip": "📦", ".rar": "📦", ".exe": "⚡",
}

BG = "#0d0d0d"
TILE_W = 110
TILE_H = 100
COLS = 8

class FileBrowser(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("File Browser")
        self.configure(bg=BG)
        self.geometry("1000x680")
        self.minsize(600, 400)
        self.history = []
        self.current = ROOT_DIR

        # Top bar
        bar = tk.Frame(self, bg="#111111", pady=8, padx=16)
        bar.pack(fill="x")

        self.back_btn = tk.Button(
            bar, text="← Back", bg="#1a2a3a", fg="#88aacc",
            relief="flat", padx=10, pady=4, cursor="hand2",
            command=self.go_back, font=("Segoe UI", 9)
        )
        self.back_btn.pack(side="left", padx=(0, 12))

        self.path_var = tk.StringVar()
        tk.Label(bar, textvariable=self.path_var, bg="#111111",
                 fg="#555", font=("Segoe UI", 8)).pack(side="left")

        # Scrollable canvas
        self.canvas = tk.Canvas(self, bg=BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(fill="both", expand=True)

        self.frame = tk.Frame(self.canvas, bg=BG)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.frame, anchor="nw")

        self.frame.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(
            self.canvas_window, width=e.width))
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(
            int(-1 * (e.delta / 120)), "units"))

        self.load(ROOT_DIR)

    def load(self, path):
        self.current = path
        self.path_var.set(path)
        self.back_btn.config(state="normal" if self.history else "disabled")

        for w in self.frame.winfo_children():
            w.destroy()

        try:
            entries = sorted(os.scandir(path), key=lambda e: (not e.is_dir(), e.name.lower()))
        except PermissionError:
            tk.Label(self.frame, text="Permission denied", bg=BG, fg="#555").pack(pady=40)
            return

        row_frame = None
        col = 0
        for entry in entries:
            if col % COLS == 0:
                row_frame = tk.Frame(self.frame, bg=BG)
                row_frame.pack(fill="x", padx=16, pady=4)
            self.make_tile(row_frame, entry)
            col += 1

    def make_tile(self, parent, entry):
        is_dir = entry.is_dir()
        ext = "" if is_dir else os.path.splitext(entry.name)[1].lower()
        color = FILE_COLORS.get("folder" if is_dir else ext, "#1e1e2e")
        icon = ICONS.get("folder" if is_dir else ext, "📄")
        ext_label = "folder" if is_dir else (ext.lstrip(".") or "file")
        name = entry.name
        short = name[:14] + "…" if len(name) > 14 else name

        tile = tk.Frame(parent, bg=color, width=TILE_W, height=TILE_H,
                        cursor="hand2", relief="flat")
        tile.pack(side="left", padx=4)
        tile.pack_propagate(False)

        tk.Label(tile, text=icon, bg=color, font=("Segoe UI Emoji", 22)).pack(pady=(12, 2))
        tk.Label(tile, text=short, bg=color, fg="#bbbbbb",
                 font=("Segoe UI", 7), wraplength=100).pack()
        tk.Label(tile, text=ext_label.upper(), bg=color, fg="#444444",
                 font=("Segoe UI", 6)).pack()

        bright = self.brighten(color)
        all_widgets = [tile] + list(tile.winfo_children())

        def on_enter(e, widgets=all_widgets, c=bright):
            for w in widgets:
                try: w.config(bg=c)
                except: pass

        def on_leave(e, widgets=all_widgets, c=color):
            for w in widgets:
                try: w.config(bg=c)
                except: pass

        def on_click(e, p=entry.path, d=is_dir):
            try:
                if d:
                    self.history.append(self.current)
                    self.load(p)
                else:
                    os.startfile(p)
            except Exception as ex:
                print("Error opening:", ex)

        for widget in all_widgets:
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            widget.bind("<Button-1>", on_click)

    def go_back(self):
        if self.history:
            self.load(self.history.pop())

    def brighten(self, hex_color):
        r = int(hex_color[1:3], 16)
        g = int(hex_color[3:5], 16)
        b = int(hex_color[5:7], 16)
        r = min(255, int(r * 1.6 + 30))
        g = min(255, int(g * 1.6 + 30))
        b = min(255, int(b * 1.6 + 30))
        return f"#{r:02x}{g:02x}{b:02x}"


if __name__ == "__main__":
    app = FileBrowser()
    app.mainloop()
