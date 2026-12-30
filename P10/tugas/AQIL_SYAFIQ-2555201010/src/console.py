"""Penerjemah perintah konsol SIPALA menggunakan pattern matching."""


def terjemahkan_perintah(perintah: str) -> str:
    """Menerjemahkan perintah pengguna menjadi pesan."""
    hasil = ""

    match perintah.strip().lower().split():
        case ["bantuan"]:
            hasil = "Perintah: bantuan, daftar, sewa, pegawai, keluar."

        case ["daftar"]:
            hasil = "Menampilkan daftar alat pertanian."

        case ["sewa"]:
            hasil = "Membuka layanan penyewaan alat."

        case ["pegawai"]:
            hasil = "Menampilkan daftar pegawai."

        case ["keluar"]:
            hasil = "Terima kasih telah menggunakan SIPALA."

        case ["cari", kode] if kode:
            hasil = f"Mencari alat dengan kode {kode.upper()}."

        case ["cari"]:
            hasil = "Masukkan kode alat yang ingin dicari."

        case _:
            hasil = "Perintah tidak dikenal. Ketik 'bantuan' untuk melihat bantuan."

    return hasil
