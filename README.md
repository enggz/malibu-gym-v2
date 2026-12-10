# Malibu Gym V2 (prototype)

Prototype transformasi digital gym: registrasi member, paket & kasir, QR Code akses, Smart Access Gate (simulasi),
alert keamanan, dashboard operasional, jam tersibuk, clustering K-Means, prediksi churn
(Logistic Regression vs Random Forest), dan notifikasi member At-Risk.

**Stack:** Python, Streamlit, SQLite, pandas, scikit-learn, Plotly, qrcode, OpenCV.

## Instalasi

Butuh Python 3.10 atau lebih baru.

```bash
cd malibu-gym-v2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
```

Database `malibu.db`, semua tabel, dan 4 paket default (Harian, Bulanan, Triwulan, Tahunan) dibuat otomatis saat aplikasi dijalankan.

## Konfigurasi (`.env`)

| Variabel | Fungsi | Contoh |
|---|---|---|
| `DB_PATH` | Lokasi database SQLite (relatif ke folder proyek) | `malibu.db` |
| `ADMIN_EMAIL` | Email admin utama | `admin@malibu.local` |
| `ADMIN_PASSWORD` | Password admin utama (min. 8 karakter) | `adminmalibu123` |
| `DEMO_LOGIN_ENABLED` | `true` untuk mengaktifkan tombol login cepat; selain itu nonaktif | `false` |
| `DEMO_LOGIN_NAME` | Nama akun demo | `Pa Andi` |
| `DEMO_LOGIN_EMAIL` | Email akun demo (terisi otomatis di kolom login) | `pa.andi@malibu.local` |
| `DEMO_LOGIN_PASSWORD` | Password akun demo  | `andipa321` |

`.env` sudah masuk `.gitignore`. Jangan menaruh kredensial di source code.

## Menjalankan

```bash
streamlit run app.py
```

Buka http://localhost:8501.

## Login

- **Login biasa:** tab *Masuk* dengan email dan password. Admin utama berasal dari `ADMIN_EMAIL`/`ADMIN_PASSWORD`.
- **Login cepat "Masuk sebagai Pa Andi"** (untuk konsultasi/presentasi): isi `DEMO_LOGIN_*` di `.env`, setel
  `DEMO_LOGIN_ENABLED=true`, restart aplikasi. Tombol akan muncul di halaman login dan langsung masuk sebagai **Admin**.
  - Akun dibuat otomatis **hanya bila belum ada**. Akun yang sudah ada tidak pernah di-reset password atau perannya;
    bila emailnya sudah dipakai akun non-admin, login cepat ditolak dengan pesan penjelasan.
  - Bila konfigurasi tidak lengkap, halaman login menampilkan pesan cara memperbaikinya.
  - Pada deployment publik **biarkan `DEMO_LOGIN_ENABLED=false`** (atau hapus). Email demo tetap terisi otomatis di kolom login
    bila `DEMO_LOGIN_EMAIL` diisi, jadi kosongkan juga variabel itu di deployment publik.
- **Registrasi:** tab *Daftar* selalu membuat akun Member.
- Admin lain dapat dibuat dengan `python -m scripts.create_admin email@contoh.com PasswordBaru123`.

## Fitur

| Halaman | Peran | Isi |
|---|---|---|
| Paket & Pembayaran, QR Saya, Notifikasi | Member, Admin | Pilih paket, buat pesanan, riwayat, QR akses, notifikasi dalam aplikasi |
| Dashboard | Admin | KPI, omzet harian, jam tersibuk, K-Means, prediksi churn, member At-Risk |
| Kasir | Admin | Periksa pesanan pending dan konfirmasi pembayaran (sekali per transaksi) |
| Kelola Member | Admin | Aktifkan paket, reset password, ubah peran |
| Smart Access Gate | Admin | Periksa QR lewat token atau kamera (simulasi) |
| Alert Keamanan | Admin | Riwayat QR tidak valid, kedaluwarsa, dan scan ganda |
| Data & Notifikasi | Admin | Data sintetis dan pencatatan notifikasi At-Risk |

Setiap halaman memiliki tombol **Panduan Penggunaan** (ikon info) berisi fungsi halaman, langkah, dan catatan batasan.
Isi panduan ada di `ui/guide_content.py`.

Hak akses ditegakkan di lapisan service (`PermissionError` bila bukan admin), bukan hanya dengan menyembunyikan menu.

## Struktur folder

```
malibu-gym-v2/
├── app.py                 # titik masuk: session, sidebar/navigasi, pemanggilan halaman
├── views/                 # halaman: login.py, member.py, admin.py
├── ui/                    # theme.py (tema, ikon Lucide, komponen), nav.py (halaman & akses), guide_content.py
├── core/
│   ├── db.py              # skema, koneksi, provisioning admin & akun demo
│   ├── service.py         # logika bisnis, autentikasi, login demo, operasi admin terlindungi
│   ├── analytics.py       # KPI, jam tersibuk, K-Means, churn
│   └── seed.py            # data SINTETIS untuk demo
├── scripts/create_admin.py
├── tests/                 # test_core.py, test_demo_and_ui.py
├── .streamlit/config.toml # tema gelap
├── .env requirements.txt 
```

## Pengujian

```bash
python -m pytest -q
```

Tes memakai database sementara dan tidak menyentuh `malibu.db` maupun `.env` Anda.

## Masalah umum

- **Admin tidak bisa login:** pastikan `.env` ada di folder yang sama dengan `app.py`, restart aplikasi, atau reset dengan
  `python -m scripts.create_admin email password`. Password di `.env` hanya dipakai saat akun dibuat.
- **Tombol Pa Andi tidak muncul:** `DEMO_LOGIN_ENABLED` harus `true` dan aplikasi di-restart setelah mengubah `.env`.
- **Mulai dari nol:** hentikan aplikasi, hapus `malibu.db`, jalankan lagi.

## Keterbatasan

- Gerbang, pembayaran, dan notifikasi adalah **simulasi** (tidak ada perangkat gate, payment gateway, WhatsApp, atau email).
- Data sintetis adalah data simulasi, **bukan data asli Malibu Gym**; metrik modelnya hanya untuk demo.
- Label churn = masa aktif lewat tanpa perpanjangan; skor member aktif bersifat in-sample.
- Hash password memakai PBKDF2-SHA256 dari pustaka standar; belum ada pembatasan percobaan login.
- SQLite bersifat sementara di hosting seperti Streamlit Cloud; untuk produksi gunakan database server.
