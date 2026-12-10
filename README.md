# Gitz Monitor Doctor

Aplikasi Windows ringan untuk membantu pemeriksaan visual monitor dan mencatat kapan flicker mulai muncul.

## Fitur
- Informasi dasar Windows, resolusi, refresh rate, dan kedalaman warna (jika tersedia).
- Pola warna fullscreen: putih, hitam, abu-abu, RGB, cyan, magenta, kuning.
- Sesi pengamatan hingga 60 menit dengan catatan waktu gejala.
- Ekspor laporan JSON.

## Build lokal
```powershell
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed --name GitzMonitorDoctor main.py
```
Hasil: `dist/GitzMonitorDoctor.exe`.

## Batasan penting
Aplikasi ini tidak dapat mengukur flicker fisik secara otomatis, suhu internal, tegangan, kapasitor, atau kondisi backlight pada monitor biasa. Catatan gejala dilakukan oleh pengguna. Untuk membedakan monitor dari sumber sinyal, tampilkan menu OSD monitor ketika flicker terjadi: jika OSD ikut berkedip, kecurigaan mengarah ke monitor; jika OSD stabil, periksa kabel/GPU/sinyal.
