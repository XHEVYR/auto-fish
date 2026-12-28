# Roblox Auto Fish Bot 🎣

Bot otomatisasi memancing untuk game Roblox (seperti *Steal an Egg* atau game memancing lainnya dengan mekanisme UI serupa) menggunakan **Computer Vision** (OpenCV) dan simulasi input mouse/keyboard.

---

## 📋 Fitur
- **Deteksi UI & Auto Charge (`x1.5`)**: Mendeteksi saat siap melempar pancingan (`cast_ui.png`), menahan klik kiri hingga bar charge menyentuh zona kuning (`charge_ui.png`), lalu melepas klik secara otomatis.
- **Aman & Efisien**: Tidak melakukan spam klik saat pelampung berada di air agar tidak membatalkan pancingan.
- **Fast Clicking (Spam Klik)**: Mendeteksi UI minigame (`reel_ui.png`) dan melakukan klik cepat otomatis hingga ikan tertangkap.
- **Hotkey Global**: Kontrol mudah menggunakan keyboard (`F6` untuk Start/Pause, `F7` untuk Stop).

---

## 🛠️ Persyaratan Sistem
- Sistem Operasi: Windows 10 / 11
- Python: Versi 3.8 ke atas
- Resolusi layar: Disarankan 1080p (Full HD) atau sesuaikan template screenshot jika resolusi berbeda.

---

## 🚀 Cara Mudah / Plug & Play (Tanpa Install Python) *(Disarankan untuk Pemula)*

Anda tidak perlu menginstall Python atau library apapun. Cukup ikuti 3 langkah berikut:

1. Buka halaman **[GitHub Releases](https://github.com/XHEVYR/auto-fish/releases/latest)** dan download file **`AutoFish-Roblox.zip`**.
2. **Extract / Ekstrak** seluruh isi file `.zip` ke dalam satu folder (pastikan `auto_fish.exe`, `config.ini`, `cast_ui.png`, `charge_ui.png`, dan `reel_ui.png` berada di folder yang sama).
3. Klik 2x **`auto_fish.exe`** untuk menjalankan bot!
   - *(Tips: Jika input klik tidak terbaca di Roblox, klik kanan `auto_fish.exe` → **Run as administrator**).*
   - *(Catatan Antivirus: Jika Windows SmartScreen muncul, klik **More info** → **Run anyway**. Jika Windows Defender memblokir karena file `.exe` hasil compile Python, pilih **Allow on device**).*

---

## 🐍 Panduan Menjalankan dari Source Code (Menggunakan Python)

Jika Anda ingin menjalankan langsung dari file `auto_fish.py` (belum punya Python/Git), ikuti langkah-langkah berikut:

### Langkah 1: Install Python
1. Buka situs resmi Python: [python.org/downloads](https://www.python.org/downloads/)
2. Klik tombol kuning **Download Python 3.x.x**.
3. Jalankan file installer yang sudah diunduh.
4. **PENTING:** Di layar pertama installer, **WAJIB centang** kotak **"Add python.exe to PATH"** di bagian bawah sebelum menekan tombol **Install Now**.
   *(Jika lupa mencentang ini, perintah `python` dan `pip` tidak akan dikenali oleh Windows).*
5. Tunggu hingga selesai, lalu klik **Close**.

### Langkah 2: Download Script Ini
Anda tidak perlu menginstall Git. Cukup unduh langsung dari GitHub:
1. Di halaman GitHub ini, klik tombol hijau **`<> Code`** di bagian kanan atas.
2. Pilih **Download ZIP**.
3. Buka file `.zip` yang baru diunduh, lalu **Extract / Ekstrak** foldernya ke tempat yang mudah ditemukan (misalnya di `Desktop` atau `Documents`).

### Langkah 3: Buka Terminal (CMD) di Dalam Folder
1. Buka folder hasil ekstrak tadi (yang di dalamnya ada file `auto_fish.py`).
2. Klik pada **bilah alamat (Address Bar)** di bagian atas jendela File Explorer (tempat tulisan lokasi folder, misal `C:\Users\...\auto-fish-main`).
3. Ketik **`cmd`** lalu tekan **Enter**. Jendela hitam Command Prompt akan terbuka langsung di folder tersebut.

*(Tips: Jika nantinya bot tidak merespons saat jendela Roblox aktif, buka **Command Prompt** lewat Start Menu dengan klik kanan -> **Run as administrator**, lalu masuk ke folder menggunakan perintah `cd C:\lokasi\folder\anda`).*

### Langkah 4: Install Library yang Dibutuhkan
Di dalam jendela CMD tadi, ketik perintah berikut lalu tekan **Enter**:
```bash
pip install -r requirements.txt
```
Tunggu beberapa saat sampai proses download & instalasi selesai. Langkah ini cukup dilakukan **1 kali saja**.

### Langkah 5: Jalankan Bot
Untuk menjalankan script, ketik perintah berikut di CMD lalu tekan **Enter**:
```bash
python auto_fish.py
```
Jika muncul tulisan `=== BOT MEMANCING STEAL AN EGG SIAP ===`, berarti bot sudah siap digunakan!

---

## 💻 Panduan Cepat (Untuk yang Sudah Punya Python & Git)

```bash
# 1. Clone repositori
git clone https://github.com/XHEVYR/auto-fish.git
cd auto-fish

# 2. (Opsional) Buat dan aktifkan Virtual Environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan script
python auto_fish.py
```

---

## 🎮 Cara Menggunakan di Game
1. Buka game Roblox dan posisikan karakter di dekat air / spot memancing.
2. Siapkan alat pancing (pegang pancingan).
3. Jalankan script `python auto_fish.py`.
4. Beralih ke jendela Roblox.
5. Tekan **`[F6]`** untuk mengaktifkan bot. Bot akan mulai mencari UI dan memancing otomatis.
6. Tekan **`[F6]`** lagi untuk menjeda (Pause).
7. Tekan **`[F7]`** untuk mematikan program sepenuhnya.

---

## ⚙️ Konfigurasi (`config.ini`)

Anda dapat menyesuaikan pengaturan bot tanpa perlu mengedit kode Python—cukup buka file **`config.ini`** menggunakan **Notepad**:

```ini
[KONFIGURASI]
hold_lempar = 0.05
jeda_setelah_lempar = 1.5
interval_spam_klik = 0.04
batas_tunggu_max = 35.0
batas_charge_max = 4.0
jeda_lepas_charge = 0.05
threshold = 0.75
threshold_charge = 0.85
```
*(Tips: Jika saat charge bar dilepas terlalu cepat atau terlalu lambat mengenai kuning, sesuaikan nilai `threshold_charge`, misalnya di kisaran `0.78` – `0.88`.)*

---

## 🖼️ Menyesuaikan Gambar Referensi (UI Template)
Jika UI game Roblox Anda berbeda atau bot gagal mendeteksi gambar:
1. Ambil screenshot area UI lempar (*Tahan untuk Melempar*) dan simpan sebagai `cast_ui.png`.
2. Ambil screenshot bar charge saat hijau tepat menyentuh zona kuning (`x1.5`) dan simpan sebagai `charge_ui.png`.
3. Ambil screenshot tombol/ikon saat ikan menyambar (*BERHENTI*) dan simpan sebagai `reel_ui.png`.
4. Pastikan semua file berformat `.png` dan diletakkan di satu folder yang sama dengan `auto_fish.py`.

---

## ⚠️ Disclaimer
Penggunaan script otomasi/bot di Roblox memiliki risiko terhadap akun Anda sesuai dengan *Terms of Service* (ToS) platform yang bersangkutan. Script ini dibuat untuk tujuan edukasi dan pembelajaran Computer Vision. Gunakan dengan bijak dan risiko ditanggung sendiri.

