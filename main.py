import ctypes
import json
import platform
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from pathlib import Path

APP_NAME = "Gitz Monitor Doctor"

def display_info():
    info = {"OS": platform.platform(), "Python": platform.python_version()}
    if platform.system() == "Windows":
        try:
            from ctypes import wintypes
            class DEVMODE(ctypes.Structure):
                _fields_ = [
                    ("dmDeviceName", wintypes.WCHAR * 32), ("dmSpecVersion", wintypes.WORD),
                    ("dmDriverVersion", wintypes.WORD), ("dmSize", wintypes.WORD),
                    ("dmDriverExtra", wintypes.WORD), ("dmFields", wintypes.DWORD),
                    ("dmPositionX", ctypes.c_long), ("dmPositionY", ctypes.c_long),
                    ("dmDisplayOrientation", wintypes.DWORD), ("dmDisplayFixedOutput", wintypes.DWORD),
                    ("dmColor", wintypes.SHORT), ("dmDuplex", wintypes.SHORT),
                    ("dmYResolution", wintypes.SHORT), ("dmTTOption", wintypes.SHORT),
                    ("dm collate", wintypes.SHORT), ("dmFormName", wintypes.WCHAR * 32),
                    ("dmLogPixels", wintypes.WORD), ("dmBitsPerPel", wintypes.DWORD),
                    ("dmPelsWidth", wintypes.DWORD), ("dmPelsHeight", wintypes.DWORD),
                    ("dmDisplayFlags", wintypes.DWORD), ("dmDisplayFrequency", wintypes.DWORD),
                    ("dmICMMethod", wintypes.DWORD), ("dmIC出Intent", wintypes.DWORD),
                    ("dmMediaType", wintypes.DWORD), ("dmDitherType", wintypes.DWORD),
                    ("dmReserved1", wintypes.DWORD), ("dmReserved2", wintypes.DWORD),
                    ("dmPanningWidth", wintypes.DWORD), ("dmPanningHeight", wintypes.DWORD)]
            mode = DEVMODE()
            mode.dmSize = ctypes.sizeof(DEVMODE)
            if ctypes.windll.user32.EnumDisplaySettingsW(None, -1, ctypes.byref(mode)):
                info["Resolusi"] = f"{mode.dmPelsWidth} × {mode.dmPelsHeight}"
                info["Refresh rate terlapor"] = f"{mode.dmDisplayFrequency} Hz"
                info["Kedalaman warna"] = f"{mode.dmBitsPerPel} bit"
        except Exception as exc:
            info["Info display"] = f"Tidak tersedia: {exc}"
    return info

class Doctor:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("900x650")
        self.root.minsize(760, 560)
        self.root.configure(bg="#101827")
        self.events = []
        self.test_window = None
        self.started = None
        self.elapsed_job = None
        self.colors = ["#FFFFFF", "#000000", "#808080", "#FF0000", "#00FF00", "#0000FF",
                       "#00FFFF", "#FF00FF", "#FFFF00"]
        self.color_index = 0
        self.build()

    def log(self, message):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.events.append({"waktu": stamp, "catatan": message})
        self.status.set(f"{stamp} — {message}")
        self.logbox.insert("end", f"[{stamp}] {message}\n")
        self.logbox.see("end")

    def build(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 10), padding=8)
        header = tk.Frame(self.root, bg="#17263c", padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="GITZ MONITOR DOCTOR", bg="#17263c", fg="white",
                 font=("Segoe UI", 22, "bold")).pack(anchor="w")
        tk.Label(header, text="Pemeriksaan layar • Flicker • Warna • Sesi panas",
                 bg="#17263c", fg="#9fb5d1", font=("Segoe UI", 10)).pack(anchor="w", pady=(4, 0))
        body = tk.Frame(self.root, bg="#101827", padx=22, pady=18)
        body.pack(fill="both", expand=True)
        self.status = tk.StringVar(value="Siap melakukan pemeriksaan.")
        info = display_info()
        info_text = "   |   ".join(f"{k}: {v}" for k, v in info.items())
        tk.Label(body, text=info_text, bg="#1b2b42", fg="#dbeafe", wraplength=820,
                 justify="left", padx=12, pady=12).pack(fill="x", pady=(0, 14))
        tk.Label(body, text="TES VISUAL", bg="#101827", fg="#7dd3fc",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        buttons = tk.Frame(body, bg="#101827")
        buttons.pack(fill="x", pady=8)
        ttk.Button(buttons, text="Mulai tes warna layar", command=self.start_color_test).pack(side="left", padx=(0, 8))
        ttk.Button(buttons, text="Pola abu-abu", command=lambda: self.pattern("#808080", "Abu-abu")).pack(side="left", padx=4)
        ttk.Button(buttons, text="Pola hitam", command=lambda: self.pattern("#000000", "Hitam")).pack(side="left", padx=4)
        ttk.Button(buttons, text="Pola putih", command=lambda: self.pattern("#FFFFFF", "Putih")).pack(side="left", padx=4)
        tk.Label(body, text="SESI PENGAMATAN FLICKER", bg="#101827", fg="#7dd3fc",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(18, 0))
        row = tk.Frame(body, bg="#101827")
        row.pack(fill="x", pady=8)
        ttk.Button(row, text="Mulai sesi 60 menit", command=self.start_session).pack(side="left", padx=(0, 8))
        ttk.Button(row, text="Catat: mulai berkedip", command=lambda: self.log("Pengguna melihat flicker mulai muncul")).pack(side="left", padx=4)
        ttk.Button(row, text="Catat: warna berubah", command=lambda: self.log("Pengguna melihat perubahan warna/kecerahan")).pack(side="left", padx=4)
        ttk.Button(row, text="Catat: tidak ada gejala", command=lambda: self.log("Tidak terlihat gejala pada saat ini")).pack(side="left", padx=4)
        self.timer = tk.StringVar(value="Durasi sesi: belum dimulai")
        tk.Label(body, textvariable=self.timer, bg="#101827", fg="#fbbf24",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=5)
        tk.Label(body, text="CATATAN PEMERIKSAAN", bg="#101827", fg="#7dd3fc",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(15, 5))
        self.logbox = tk.Text(body, height=8, bg="#0b1220", fg="#dbeafe",
                              insertbackground="white", relief="flat", font=("Consolas", 9))
        self.logbox.pack(fill="both", expand=True)
        footer = tk.Frame(body, bg="#101827")
        footer.pack(fill="x", pady=(10, 0))
        ttk.Button(footer, text="Simpan laporan", command=self.save_report).pack(side="left")
        ttk.Button(footer, text="Tutup tes layar (Esc)", command=self.close_test).pack(side="left", padx=8)
        tk.Label(body, textvariable=self.status, bg="#101827", fg="#9fb5d1",
                 anchor="w", wraplength=820).pack(fill="x", pady=(10, 0))
        self.log("Aplikasi siap. Catat gejala secara manual saat terlihat.")

    def start_color_test(self):
        self.color_index = 0
        self.pattern(self.colors[0], "Putih — 1/9")
        self.log("Tes warna dimulai. Tekan Space untuk warna berikutnya; Esc untuk keluar.")

    def pattern(self, color, label):
        if self.test_window is None or not self.test_window.winfo_exists():
            self.test_window = tk.Toplevel(self.root)
            self.test_window.attributes("-fullscreen", True)
            self.test_window.bind("<Escape>", lambda e: self.close_test())
            self.test_window.bind("<space>", lambda e: self.next_color())
            self.test_window.bind("<Right>", lambda e: self.next_color())
            self.test_window.bind("<Left>", lambda e: self.previous_color())
            self.test_window.bind("<Button-1>", lambda e: self.next_color())
            self.test_window.focus_force()
        self.test_window.configure(bg=color)
        for child in self.test_window.winfo_children():
            child.destroy()
        fg = "#777777" if color in ("#FFFFFF", "#FFFF00", "#00FFFF") else "#FFFFFF"
        tk.Label(self.test_window, text=f"{label}\nSpace / klik: berikutnya    Esc: keluar",
                 bg=color, fg=fg, font=("Segoe UI", 13), justify="center").pack(side="bottom", pady=28)
        self.log(f"Pola layar ditampilkan: {label}")

    def next_color(self):
        self.color_index = (self.color_index + 1) % len(self.colors)
        names = ["Putih", "Hitam", "Abu-abu", "Merah", "Hijau", "Biru", "Cyan", "Magenta", "Kuning"]
        self.pattern(self.colors[self.color_index], f"{names[self.color_index]} — {self.color_index+1}/9")

    def previous_color(self):
        self.color_index = (self.color_index - 1) % len(self.colors)
        names = ["Putih", "Hitam", "Abu-abu", "Merah", "Hijau", "Biru", "Cyan", "Magenta", "Kuning"]
        self.pattern(self.colors[self.color_index], f"{names[self.color_index]} — {self.color_index+1}/9")

    def close_test(self):
        if self.test_window is not None and self.test_window.winfo_exists():
            self.test_window.destroy()
        self.test_window = None

    def start_session(self):
        if self.started is None:
            self.started = datetime.now()
            self.log("Sesi pengamatan 60 menit dimulai.")
            self.tick()
        else:
            self.log("Sesi pengamatan sudah berjalan.")

    def tick(self):
        if self.started is None:
            return
        seconds = int((datetime.now() - self.started).total_seconds())
        mins, secs = divmod(seconds, 60)
        self.timer.set(f"Durasi sesi: {mins:02d}:{secs:02d} / 60:00")
        if seconds >= 3600:
            self.log("Sesi 60 menit selesai.")
            self.started = None
            return
        self.elapsed_job = self.root.after(1000, self.tick)

    def save_report(self):
        report = {"aplikasi": APP_NAME, "dibuat": datetime.now().isoformat(timespec="seconds"),
                  "informasi_sistem": display_info(), "catatan": self.events,
                  "batasan": "Flicker dan perubahan warna dicatat berdasarkan pengamatan pengguna. Aplikasi tidak mengukur backlight, tegangan, suhu internal, atau kondisi kapasitor monitor."}
        path = filedialog.asksaveasfilename(defaultextension=".json",
                 filetypes=[("Laporan JSON", "*.json"), ("Teks", "*.txt")],
                 initialfile="gitz-monitor-report.json")
        if not path:
            return
        Path(path).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        messagebox.showinfo(APP_NAME, f"Laporan disimpan:\n{path}")
        self.log("Laporan berhasil disimpan.")

if __name__ == "__main__":
    root = tk.Tk()
    Doctor(root)
    root.mainloop()
