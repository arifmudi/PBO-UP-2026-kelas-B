"""Program utama demonstrasi penyewaan alat pertanian."""

from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa
from src.model.petugas import Petugas


def main() -> None:
    """Menampilkan demonstrasi objek penyewaan alat."""
    penyewa_1 = Penyewa("1401010101010001", "Budi", "Bangkinang")
    penyewa_2 = Penyewa(
        "1401010101010002",
        "Siti",
        "Tambang",
        "081234567890",
    )

    traktor = AlatTani("AT001", "Traktor", 150_000)
    pompa = AlatTani("AT002", "Pompa Air", 75_000)

    petugas = Petugas(
        "PT001",
        "Andi",
        "Admin UPJA",
        "UPJA Bangkinang",
        "081298765432",
    )

    print("=== DATA PENYEWA ===")
    print(penyewa_1.identitas())
    print(penyewa_1.kontak())
    print(penyewa_2.identitas())
    print(penyewa_2.kontak())

    print("\n=== DATA ALAT TANI ===")
    print(traktor.keterangan())
    print(f"Biaya sewa 3 hari: Rp{traktor.biaya_sewa(3):,}".replace(",", "."))
    print(pompa.keterangan())
    print(f"Biaya sewa 2 hari: Rp{pompa.biaya_sewa(2):,}".replace(",", "."))

    print("\n=== DATA PETUGAS ===")
    print(petugas.identitas())
    print(petugas.informasi_unit())
    print(petugas.kontak())


if __name__ == "__main__":
    main()
