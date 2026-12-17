import time
import threading
import cv2
import mss
import numpy as np
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Listener as KeyboardListener

# ================= KONFIGURASI =================
HOLD_LEMPAR = 0.05        # Durasi tahan klik untuk melempar (detik). Ubah misal ke 0.8 jika ingin mencoba 'Perfect'
JEDA_SETELAH_LEMPAR = 1.5 # Jeda aman agar tidak double-click saat pelampung baru meluncur
INTERVAL_SPAM_KLIK = 0.04 # Kecepatan klik saat minigame (0.04 detik = ~25 klik/detik)
BATAS_TUNGGU_MAX = 35.0   # Timeout (detik) jika pelampung tidak kunjung disambar / gagal lempar
BATAS_CHARGE_MAX = 4.0    # Timeout (detik) maksimal tahan klik saat charge bar x1.5
JEDA_LEPAS_CHARGE = 0.05  # Jeda singkat setelah melepas charge sebelum mulai spam klik
THRESHOLD = 0.75          # Tingkat kemiripan gambar (0.0 - 1.0)
THRESHOLD_CHARGE = 0.85   # Tingkat kemiripan gambar khusus charge_ui.png (0.0 - 1.0)
# ===============================================

mouse = MouseController()
running = False
program_aktif = True

# Muat gambar referensi
template_cast = cv2.imread("cast_ui.png", cv2.IMREAD_COLOR)
template_reel = cv2.imread("reel_ui.png", cv2.IMREAD_COLOR)
template_charge = cv2.imread("charge_ui.png", cv2.IMREAD_COLOR)

if template_cast is None or template_reel is None or template_charge is None:
    raise FileNotFoundError(
        "Pastikan 'cast_ui.png', 'reel_ui.png', dan 'charge_ui.png' ada di folder yang sama dengan skrip ini!"
    )


def klik_kiri(durasi_tahan=0.02):
    """Melakukan klik kiri dengan jeda tahan singkat agar terbaca oleh engine Roblox."""
    mouse.press(Button.left)
    time.sleep(durasi_tahan)
    mouse.release(Button.left)


def deteksi_template(sct, region, template, threshold=THRESHOLD):
    """Menangkap area layar tertentu dan mencocokkannya dengan gambar referensi."""
    screenshot = np.array(sct.grab(region))
    frame_bgr = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2BGR)
    hasil = cv2.matchTemplate(frame_bgr, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv2.minMaxLoc(hasil)
    return max_val >= threshold


def ambil_area_sekitar_mouse(monitor, setengah_lebar=300, setengah_tinggi=400):
    """Menghitung area tangkapan layar di sekitar posisi pointer mouse terakhir."""
    mx, my = mouse.position
    min_x = monitor["left"]
    min_y = monitor["top"]
    max_x = min_x + monitor["width"]
    max_y = min_y + monitor["height"]

    left = max(min_x, min(int(mx) - setengah_lebar, max_x - 10))
    top = max(min_y, min(int(my) - setengah_tinggi, max_y - 10))
    right = min(max_x, int(mx) + setengah_lebar)
    bottom = min(max_y, int(my) + setengah_tinggi)

    return {
        "top": top,
        "left": left,
        "width": max(10, right - left),
        "height": max(10, bottom - top),
    }


def on_press(key):
    """Hotkey F6 untuk Start/Pause, F7 untuk mematikan program."""
    global running, program_aktif
    if key == Key.f6:
        running = not running
        status = "AKTIF" if running else "DIJEDA (PAUSE)"
        print(f"\n[INFO] Status Bot: {status}")
    elif key == Key.f7:
        print("\n[INFO] Menutup program...")
        running = False
        program_aktif = False
        return False


def loop_memancing():
    global running, program_aktif

    with mss.mss() as sct:
        monitor = sct.monitors[1]  # Monitor utama
        lebar = monitor["width"]
        tinggi = monitor["height"]

        # Area pantau tengah layar (untuk UI 'Tahan untuk Melempar')
        area_tengah = {
            "top": int(tinggi * 0.20),
            "left": int(lebar * 0.20),
            "width": int(lebar * 0.60),
            "height": int(tinggi * 0.60),
        }

        # Area pantau bawah layar (untuk tombol merah 'BERHENTI')
        area_bawah = {
            "top": int(tinggi * 0.65),
            "left": int(lebar * 0.10),
            "width": int(lebar * 0.80),
            "height": int(tinggi * 0.35),
        }

        state = "SIAP_LEMPAR"
        waktu_mulai_tunggu = 0.0

        print("=== BOT MEMANCING STEAL AN EGG SIAP ===")
        print("Tekan [F6] untuk Mulai / Pause")
        print("Tekan [F7] untuk Keluar")

        while program_aktif:
            if not running:
                state = "SIAP_LEMPAR"
                time.sleep(0.1)
                continue

            # 1. TAHAP MELEMPAR PANCING (TAHAN KLIK HINGGA charge_ui.png MENYENTUH KUNING)
            if state == "SIAP_LEMPAR":
                if deteksi_template(sct, area_tengah, template_cast):
                    print("[1/3] cast_ui.png terdeteksi -> Tahan klik kiri untuk charge...")
                    mouse.press(Button.left)
                    waktu_mulai_charge = time.time()
                    area_mouse = ambil_area_sekitar_mouse(monitor)
                    time.sleep(0.10)  # Beri jeda singkat agar UI bar charge muncul

                    while running and program_aktif:
                        if deteksi_template(sct, area_mouse, template_charge, THRESHOLD_CHARGE):
                            print("[1/3] charge_ui.png menyentuh kuning -> Lepas klik & lempar!")
                            break
                        if time.time() - waktu_mulai_charge > BATAS_CHARGE_MAX:
                            print("[WARN] Timeout charge bar -> Lepas klik & lempar!")
                            break
                        time.sleep(0.01)

                    mouse.release(Button.left)
                    time.sleep(JEDA_SETELAH_LEMPAR)
                    state = "MENUNGGU_UMPAN"
                    waktu_mulai_tunggu = time.time()
                    print("[2/3] Pelampung di air -> Menunggu sambaran (mouse diam)...")
                else:
                    time.sleep(0.1)

            # 2. TAHAP MENUNGGU UMPAN (DILARANG KLIK)
            elif state == "MENUNGGU_UMPAN":
                if deteksi_template(sct, area_bawah, template_reel):
                    state = "KLIK_CEPAT"
                    print("[3/3] reel_ui.png (BERHENTI) muncul -> Spam klik kiri!")
                elif time.time() - waktu_mulai_tunggu > BATAS_TUNGGU_MAX:
                    print("[WARN] Waktu tunggu habis, mengulang siklus...")
                    state = "SIAP_LEMPAR"
                else:
                    time.sleep(0.05)

            # 3. TAHAP SPAM KLIK CEPAT SAAT UI MUNCUL
            elif state == "KLIK_CEPAT":
                if deteksi_template(sct, area_bawah, template_reel):
                    klik_kiri(0.02)
                    time.sleep(INTERVAL_SPAM_KLIK)
                else:
                    print("[SELESAI] UI Minigame hilang -> Kembali ke siklus awal.\n")
                    time.sleep(1.2)  # Jeda animasi hasil tangkapan sebelum lempar ulang
                    state = "SIAP_LEMPAR"


if __name__ == "__main__":
    listener = KeyboardListener(on_press=on_press)
    listener.start()
    loop_memancing()