import json
import os
import sys
from pathlib import Path

# Lokasi penyimpanan data
if getattr(sys, "frozen", False):
    # Jika aplikasi sudah menjadi .exe
    APP_DATA = Path(os.getenv("APPDATA", str(Path.home())))
    TASKS_DIR = APP_DATA / "Taskly"
    TASKS_DIR.mkdir(parents=True, exist_ok=True)

    TASKS_FILE = TASKS_DIR / "tasks.json"

else:
    # Jika aplikasi dijalankan melalui Python
    TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"

def muat_tugas():
    """Membaca daftar tugas dari file JSON."""
    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Isi file harus berupa daftar (list).")

        # Memeriksa format setiap tugas.
        for nomor, tugas in enumerate(data, start=1):
            if not isinstance(tugas, dict):
                raise ValueError(f"Data tugas ke-{nomor} bukan dictionary.")
            if not isinstance(tugas.get("judul"), str) or not tugas["judul"].strip():
                raise ValueError(f"Judul tugas ke-{nomor} tidak valid.")
            if not isinstance(tugas.get("selesai"), bool):
                raise ValueError(f"Status tugas ke-{nomor} harus True atau False.")

        return data, True

    except FileNotFoundError:
        return [], True
    except (json.JSONDecodeError, OSError, UnicodeError, ValueError) as error:
        print(f"Peringatan: data tugas gagal dibaca: {error}")
        print("Penyimpanan dinonaktifkan agar file yang bermasalah tidak tertimpa.")
        return [], False


def simpan_tugas(tasks, penyimpanan_aktif):
    """Menyimpan daftar tugas ke file JSON."""
    if not penyimpanan_aktif:
        print("Perubahan hanya berlaku selama program berjalan; file JSON belum dapat disimpan.")
        return False

    try:
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
        return True
    except (OSError, TypeError) as error:
        print(f"Gagal menyimpan data: {error}")
        return False


def tampilkan_tugas(tasks):
    """Menampilkan seluruh tugas beserta statusnya."""
    print("\n--- TO-DO LIST ---")

    if not tasks:
        print("Belum ada tugas.")
        return

    for nomor, tugas in enumerate(tasks, start=1):
        tanda = "x" if tugas["selesai"] else " "
        print(f"{nomor}. [{tanda}] {tugas['judul']}")


def minta_nomor_tugas(pesan, tasks):
    """Meminta nomor tugas dan memeriksa validitasnya."""
    if not tasks:
        print("Belum ada tugas untuk diproses.")
        return None

    try:
        nomor = int(input(pesan).strip())
    except ValueError:
        print("Input tidak valid. Masukkan nomor dalam bentuk angka.")
        return None

    indeks = nomor - 1

    if indeks < 0 or indeks >= len(tasks):
        print("Nomor tugas tidak ditemukan.")
        return None

    return indeks


def tambah_tugas(tasks, penyimpanan_aktif):
    judul = input("Nama tugas: ").strip()

    if not judul:
        print("Nama tugas tidak boleh kosong.")
        return

    tasks.append({"judul": judul, "selesai": False})

    if simpan_tugas(tasks, penyimpanan_aktif):
        print("Tugas berhasil ditambahkan dan disimpan.")
    else:
        print("Tugas ditambahkan, tetapi belum tersimpan secara permanen.")


def tandai_selesai(tasks, penyimpanan_aktif):
    indeks = minta_nomor_tugas("Nomor tugas yang selesai: ", tasks)

    if indeks is None:
        return

    if tasks[indeks]["selesai"]:
        print("Tugas tersebut sudah ditandai selesai.")
        return

    tasks[indeks]["selesai"] = True

    if simpan_tugas(tasks, penyimpanan_aktif):
        print("Tugas berhasil ditandai selesai dan disimpan.")
    else:
        print("Status tugas berubah, tetapi belum tersimpan secara permanen.")


def hapus_tugas(tasks, penyimpanan_aktif):
    indeks = minta_nomor_tugas("Nomor tugas yang dihapus: ", tasks)

    if indeks is None:
        return

    tugas_dihapus = tasks.pop(indeks)

    if simpan_tugas(tasks, penyimpanan_aktif):
        print(f"Tugas '{tugas_dihapus['judul']}' berhasil dihapus dan disimpan.")
    else:
        print("Tugas dihapus dari daftar sementara, tetapi perubahan belum tersimpan.")


def main():
    tasks, penyimpanan_aktif = muat_tugas()

    while True:
        tampilkan_tugas(tasks)

        print("\n1. Tambah")
        print("2. Selesai")
        print("3. Hapus")
        print("4. Keluar")

        pilih = input("Pilih (1-4): ").strip()

        if pilih == "1":
            tambah_tugas(tasks, penyimpanan_aktif)

        elif pilih == "2":
            tandai_selesai(tasks, penyimpanan_aktif)

        elif pilih == "3":
            hapus_tugas(tasks, penyimpanan_aktif)

        elif pilih == "4":
            print("Selamat tinggal!")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih menu 1 sampai 4.")


if __name__ == "__main__":
    main()
