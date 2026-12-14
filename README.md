# 📋 TugasKU

**TugasKU** adalah aplikasi pengelolaan daftar tugas (*To-Do List*) berbasis desktop yang dikembangkan menggunakan Python dan CustomTkinter. Aplikasi ini dirancang untuk membantu pengguna mencatat, mengelola, dan memantau penyelesaian tugas sehari-hari melalui antarmuka yang sederhana dan mudah digunakan.

## ✨ Fitur Utama

- **Add Task** – Menambahkan tugas baru ke dalam daftar.
- **Task Management** – Menampilkan dan mengelola daftar tugas.
- **Mark as Completed** – Menandai tugas yang telah selesai.
- **Delete Task** – Menghapus tugas dengan konfirmasi.
- **Task Filter** – Menampilkan tugas berdasarkan status:
  - All: Menampilkan seluruh tugas.
  - Active: Menampilkan tugas yang belum selesai.
  - Completed: Menampilkan tugas yang telah selesai.
- **Task Statistics** – Menampilkan jumlah tugas, tugas tersisa, dan persentase penyelesaian.
- **Progress Bar** – Memvisualisasikan progres penyelesaian tugas.
- **Dark Mode & Light Mode** – Menyediakan dua pilihan tampilan.
- **JSON Storage** – Menyimpan data tugas secara lokal agar dapat digunakan kembali.

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| CustomTkinter | Pembuatan antarmuka grafis |
| JSON | Penyimpanan data tugas |
| PyInstaller | Mengemas aplikasi menjadi executable |
| Tkinter Messagebox | Menampilkan peringatan dan konfirmasi |

## ⚙️ Instalasi dan Persiapan

Pastikan Python telah terinstal pada komputer.

**1. Clone Repository**

```bash
git clone https://github.com/SupRyles/TugasKU.git
```

Ganti `SupRyles/TugasKU` dengan alamat repository yang sebenarnya.

**2. Masuk ke Direktori Proyek**

```bash
cd TugasKU
```

**3. Instal Dependensi**

```bash
python -m pip install -r requirements.txt
```

## ▶️ Menjalankan Aplikasi

Setelah dependensi berhasil diinstal, jalankan perintah berikut:

```bash
python main.py
```

Aplikasi TugasKU akan terbuka dalam bentuk jendela desktop.

## 📦 Membuat File Executable (.exe)

TugasKU menggunakan PyInstaller untuk mengemas aplikasi menjadi file executable.

Jalankan perintah berikut dari direktori proyek:

```bash
python -m PyInstaller --noconfirm TugasKU.spec
```

Setelah proses build selesai, file aplikasi dapat ditemukan pada:

```text
dist/TugasKU.exe
```

Pengguna Windows dapat menjalankan aplikasi melalui file tersebut tanpa harus menjalankan perintah Python secara langsung.

## 💾 Penyimpanan Data

TugasKU menggunakan format JSON untuk menyimpan daftar tugas.

Setiap data tugas memiliki dua atribut utama:

```json
[
    {
        "judul": "Mengerjakan tugas kuliah",
        "selesai": false
    },
    {
        "judul": "Membuat laporan proyek",
        "selesai": true
    }
]
```

Keterangan:
- `judul`: Nama atau deskripsi tugas.
- `selesai`: Status penyelesaian tugas (`true` atau `false`).

Lokasi penyimpanan:
- **Python:** File `tasks.json` berada di direktori proyek.
- **Executable (.exe):** Data disimpan di `%APPDATA%\Taskly\tasks.json`.

Data disimpan secara lokal pada komputer pengguna dan tidak menggunakan database online.

## 🎯 Tujuan Pengembangan

TugasKU dikembangkan sebagai solusi sederhana untuk membantu pengguna mengorganisasi aktivitas dan pekerjaan sehari-hari. Dengan fitur pengelolaan tugas, filter, statistik, dan penyimpanan lokal, pengguna dapat memantau perkembangan pekerjaan dalam satu aplikasi.

## 👥 Pengembang

**TugasKU Development Team**

Dikembangkan sebagai proyek pembelajaran dan pengembangan aplikasi desktop menggunakan Python.

---

*Made with Python 🐍 and CustomTkinter.*
