"""Demonstrasi enkapsulasi model SIPALA."""

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa
from src.model.petugas import Petugas


def main() -> None:
    """Menampilkan penggunaan model SIPALA."""
    alamat = Alamat(
        jalan="Jl. Merdeka No. 10",
        desa="Suka Maju",
        kecamatan="Tambang",
        kabupaten="Kampar",
        provinsi="Riau",
        kode_pos="28461",
    )

    alat = AlatTani("ALT001", "Traktor", 250_000)
    penyewa = Penyewa("1234567890123456", "Budi", alamat, "081234567890")
    petugas = Petugas(
        "PTG001",
        "Andi",
        "Operator",
        "UPJA Suka Maju",
        alamat,
        "081298765432",
    )

    print("=== DATA ALAT TANI ===")
    print(f"Kode: {alat.kode}")
    print(f"Nama: {alat.nama}")
    print(f"Tarif harian: Rp{alat.tarif_harian:,}")

    print("\n=== DATA PENYEWA ===")
    print(f"NIK: {penyewa.nik}")
    print(f"Nama: {penyewa.nama}")
    print(f"Telepon: {penyewa.telepon}")
    print(f"Alamat: {penyewa.alamat}")

    print("\n=== DATA PETUGAS ===")
    print(f"NIP: {petugas.nip}")
    print(f"Nama: {petugas.nama}")
    print(f"Jabatan: {petugas.jabatan}")
    print(f"Unit kerja: {petugas.unit_kerja}")
    print(f"Telepon: {petugas.telepon}")


if __name__ == "__main__":
    main()
