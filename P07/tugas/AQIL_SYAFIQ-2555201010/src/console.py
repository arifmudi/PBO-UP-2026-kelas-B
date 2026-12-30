"""Penerjemah perintah konsol SIPALA menggunakan pattern matching."""


def terjemahkan_perintah(perintah: str) -> str:
    """Menerjemahkan perintah pengguna menjadi pesan."""
    pesan = {
        "bantuan": "Perintah: bantuan, daftar, sewa, pegawai, keluar.",
        "daftar": "Menampilkan daftar alat pertanian.",
        "sewa": "Membuka layanan penyewaan alat.",
        "pegawai": "Menampilkan daftar pegawai.",
        "keluar": "Terima kasih telah menggunakan SIPALA.",
    }

    bagian = perintah.strip().lower().split()

    match bagian:
        case ["cari", kode] if kode:
            return f"Mencari alat dengan kode {kode.upper()}."

        case ["cari"]:
            return "Masukkan kode alat yang ingin dicari."

        case ["cari", *_]:
            return "Perintah 'cari' menerima satu kode alat saja."

        case [nama_perintah] if nama_perintah in pesan:
            return pesan[nama_perintah]

        case _:
            return "Perintah tidak dikenal. Ketik 'bantuan' untuk melihat bantuan."
