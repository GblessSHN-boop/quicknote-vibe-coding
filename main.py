import json
import os
from collections import Counter
from datetime import datetime
from pathlib import Path


APP_NAME = "QuickNote Vibe Coding"
DEVELOPER = "Gland Jermano Blessed Siahaan"
DATA_FILE = Path(__file__).with_name("notes.json")


def clear_screen():
    """Membersihkan tampilan terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    """Menahan tampilan sampai pengguna melanjutkan."""
    input("\nTekan Enter untuk kembali ke menu...")


def current_time():
    """Menghasilkan waktu saat ini."""
    return datetime.now().strftime("%d-%m-%Y %H:%M")


def load_notes():
    """Membaca catatan dari file JSON."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_notes(notes):
    """Menyimpan catatan ke file JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4, ensure_ascii=False)


def generate_id(notes):
    """Membuat ID catatan baru."""
    if not notes:
        return 1

    return max(note.get("id", 0) for note in notes) + 1


def shorten(text, limit=42):
    """Memendekkan teks agar tabel tetap rapi."""
    if len(text) <= limit:
        return text

    return text[: limit - 3] + "..."


def show_header(title=None):
    """Menampilkan bagian atas aplikasi."""
    print("=" * 78)
    print(f"{APP_NAME:^78}")
    print(f"{'Python-only terminal note manager':^78}")
    print("=" * 78)

    if title:
        print(f"\n{title}")
        print("-" * 78)


def show_menu():
    """Menampilkan menu utama."""
    show_header()

    print(
        """
[1] Tambahkan catatan
[2] Tampilkan semua catatan
[3] Cari catatan
[4] Edit catatan
[5] Hapus catatan
[6] Filter berdasarkan tag
[7] Statistik catatan
[0] Keluar
"""
    )

    print("-" * 78)
    print(f"Developer : {DEVELOPER}")
    print("Workflow  : Vibe Coding")
    print("-" * 78)


def display_notes(notes):
    """Menampilkan catatan dalam bentuk tabel."""
    if not notes:
        print("Belum ada catatan yang dapat ditampilkan.")
        return

    print(
        f"{'ID':<5}"
        f"{'TAG':<16}"
        f"{'DIBUAT':<19}"
        f"{'CATATAN'}"
    )
    print("-" * 78)

    for note in sorted(notes, key=lambda item: item.get("id", 0)):
        note_id = note.get("id", "-")
        tag = shorten(note.get("tag", "general"), 13)
        created_at = note.get("created_at", "-")
        text = shorten(note.get("text", ""))

        print(
            f"{note_id:<5}"
            f"{tag:<16}"
            f"{created_at:<19}"
            f"{text}"
        )

    print("-" * 78)
    print(f"Total catatan: {len(notes)}")


def add_note():
    """Menambahkan catatan baru."""
    clear_screen()
    show_header("TAMBAHKAN CATATAN")

    text = input("Isi catatan : ").strip()

    if not text:
        print("\nCatatan tidak boleh kosong.")
        pause()
        return

    tag = input("Tag catatan : ").strip().lower()

    if not tag:
        tag = "general"

    notes = load_notes()
    timestamp = current_time()

    note = {
        "id": generate_id(notes),
        "text": text,
        "tag": tag,
        "created_at": timestamp,
        "updated_at": timestamp,
    }

    notes.append(note)
    save_notes(notes)

    print(f"\nCatatan berhasil ditambahkan dengan ID {note['id']}.")
    pause()


def list_notes():
    """Menampilkan seluruh catatan."""
    clear_screen()
    show_header("SEMUA CATATAN")

    notes = load_notes()
    display_notes(notes)
    pause()


def search_notes():
    """Mencari catatan berdasarkan kata kunci."""
    clear_screen()
    show_header("CARI CATATAN")

    keyword = input("Masukkan kata kunci: ").strip().casefold()

    if not keyword:
        print("\nKata kunci tidak boleh kosong.")
        pause()
        return

    notes = load_notes()

    results = [
        note
        for note in notes
        if keyword in note.get("text", "").casefold()
        or keyword in note.get("tag", "").casefold()
    ]

    print()
    display_notes(results)
    pause()


def find_note_by_id(notes, note_id):
    """Mencari satu catatan berdasarkan ID."""
    for note in notes:
        if note.get("id") == note_id:
            return note

    return None


def edit_note():
    """Mengubah catatan berdasarkan ID."""
    clear_screen()
    show_header("EDIT CATATAN")

    notes = load_notes()
    display_notes(notes)

    if not notes:
        pause()
        return

    try:
        note_id = int(input("\nMasukkan ID catatan: "))
    except ValueError:
        print("\nID harus berupa angka.")
        pause()
        return

    note = find_note_by_id(notes, note_id)

    if not note:
        print(f"\nCatatan dengan ID {note_id} tidak ditemukan.")
        pause()
        return

    print(f"\nCatatan lama : {note['text']}")
    print(f"Tag lama     : {note['tag']}")

    new_text = input("\nCatatan baru : ").strip()
    new_tag = input("Tag baru     : ").strip().lower()

    if new_text:
        note["text"] = new_text

    if new_tag:
        note["tag"] = new_tag

    note["updated_at"] = current_time()
    save_notes(notes)

    print(f"\nCatatan ID {note_id} berhasil diperbarui.")
    pause()


def delete_note():
    """Menghapus catatan berdasarkan ID."""
    clear_screen()
    show_header("HAPUS CATATAN")

    notes = load_notes()
    display_notes(notes)

    if not notes:
        pause()
        return

    try:
        note_id = int(input("\nMasukkan ID catatan: "))
    except ValueError:
        print("\nID harus berupa angka.")
        pause()
        return

    note = find_note_by_id(notes, note_id)

    if not note:
        print(f"\nCatatan dengan ID {note_id} tidak ditemukan.")
        pause()
        return

    print(f"\nCatatan yang akan dihapus: {note['text']}")
    confirmation = input("Yakin ingin menghapus? [y/n]: ").strip().lower()

    if confirmation != "y":
        print("\nPenghapusan dibatalkan.")
        pause()
        return

    notes.remove(note)
    save_notes(notes)

    print(f"\nCatatan ID {note_id} berhasil dihapus.")
    pause()


def filter_by_tag():
    """Menampilkan catatan berdasarkan tag."""
    clear_screen()
    show_header("FILTER BERDASARKAN TAG")

    tag = input("Masukkan nama tag: ").strip().casefold()

    if not tag:
        print("\nTag tidak boleh kosong.")
        pause()
        return

    notes = load_notes()

    results = [
        note
        for note in notes
        if note.get("tag", "").casefold() == tag
    ]

    print()
    display_notes(results)
    pause()


def show_statistics():
    """Menampilkan statistik sederhana."""
    clear_screen()
    show_header("STATISTIK CATATAN")

    notes = load_notes()

    print(f"Total catatan : {len(notes)}")

    if not notes:
        print("Belum ada data yang dapat dianalisis.")
        pause()
        return

    tag_counts = Counter(
        note.get("tag", "general")
        for note in notes
    )

    print(f"Jumlah tag    : {len(tag_counts)}")
    print("\nCatatan berdasarkan tag:")
    print("-" * 40)

    for tag, total in tag_counts.most_common():
        print(f"{tag:<25} {total:>5} catatan")

    pause()


def main():
    """Menjalankan aplikasi."""
    while True:
        clear_screen()
        show_menu()

        choice = input("\nPilih menu: ").strip()

        if choice == "1":
            add_note()
        elif choice == "2":
            list_notes()
        elif choice == "3":
            search_notes()
        elif choice == "4":
            edit_note()
        elif choice == "5":
            delete_note()
        elif choice == "6":
            filter_by_tag()
        elif choice == "7":
            show_statistics()
        elif choice == "0":
            clear_screen()
            show_header("TERIMA KASIH")
            print("\nQuickNote berhasil ditutup.")
            print(f"Developed through vibe coding by {DEVELOPER}.\n")
            break
        else:
            print("\nPilihan tidak tersedia.")
            pause()


if __name__ == "__main__":
    main()