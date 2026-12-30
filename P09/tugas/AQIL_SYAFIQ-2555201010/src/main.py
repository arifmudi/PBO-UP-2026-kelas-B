"""Demonstrasi asosiasi, agregasi, dan komposisi SIPALA."""

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.traktor import Traktor


def main() -> None:
    """Menjalankan demonstrasi transaksi penyewaan."""
    alamat = Alamat(
        jalan="Jl. Merdeka No. 10",
        desa="Kuok",
        kecamatan="Kuok",
        kabupaten="Kampar",
        provinsi="Riau",
        kode_pos="28464",
    )

    penyewa = Penyewa(
        nik="1406012509900001",
        nama="Budi Santoso",
        alamat=alamat,
        telepon="081234567890",
    )

    traktor = Traktor(
        kode="AT-001",
        nama="Traktor Roda Dua Kubota",
        tarif_harian=150_000,
        tenaga_kuda=8,
    )
    pompa = PompaAir(
        kode="AT-002",
        nama="Pompa Air 3 Inci",
        tarif_harian=75_000,
        debit=600,
    )

    sewa = Sewa("SW-2026-001", penyewa)
    sewa.tambah_alat(traktor, 3)
    sewa.tambah_alat(pompa, 5)

    print(sewa.nota())

    # Tarif alat berubah, tetapi snapshot transaksi tetap.
    traktor.tarif_harian = 200_000

    print("\nSetelah tarif traktor diperbarui:")
    print("Tarif traktor sekarang:", AlatTani.format_rupiah(traktor.tarif_harian))
    print("Total nota lama:", AlatTani.format_rupiah(sewa.total()))

    print("\nJumlah baris transaksi:", sewa.jumlah_alat())
    print("Jumlah alat terdaftar:", AlatTani.jumlah_terdaftar())


if __name__ == "__main__":
    main()
