"""Demonstrasi fitur kelas dan objek model SIPALA."""

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa
from src.model.petugas import Petugas


def buat_alamat() -> Alamat:
    """Membuat alamat contoh."""
    return Alamat(
        jalan="Jl. Merdeka No. 10",
        desa="Suka Maju",
        kecamatan="Tambang",
        kabupaten="Kampar",
        provinsi="Riau",
        kode_pos="28461",
    )


def tampilkan_alat(alat: AlatTani, alat_csv: AlatTani) -> None:
    """Menampilkan data dan perilaku alat pertanian."""
    print("=== DATA ALAT TANI ===")
    print(f"Kode: {alat.kode}")
    print(f"Nama: {alat.nama}")
    print(f"Tarif harian: {AlatTani.format_rupiah(alat.tarif_harian)}")
    print(f"Biaya sewa 3 hari: {AlatTani.format_rupiah(alat.biaya_sewa(3))}")
    print(
        "Denda terlambat 2 hari: "
        f"{AlatTani.format_rupiah(alat.denda_keterlambatan(2))}"
    )

    print("\n=== DATA ALAT DARI CSV ===")
    print(f"Kode: {alat_csv.kode}")
    print(f"Nama: {alat_csv.nama}")
    print(f"Tarif: {AlatTani.format_rupiah(alat_csv.tarif_harian)}")

    print("\n=== INFORMASI KELAS ===")
    print(f"Jumlah alat terdaftar: {AlatTani.jumlah_terdaftar()}")
    print(f"Tarif wajar Rp250.000: {AlatTani.tarif_wajar(250_000)}")

    calon_tarif = [5_000, 250_000, 6_000_000]
    print("\n=== PEMERIKSAAN TARIF ===")
    for calon in calon_tarif:
        status = "Wajar" if AlatTani.tarif_wajar(calon) else "Tidak wajar"
        print(f"  {AlatTani.format_rupiah(calon):>14}  →  {status}")


def tampilkan_penyewa(penyewa: Penyewa) -> None:
    """Menampilkan data penyewa."""
    print("\n=== DATA PENYEWA ===")
    print(f"NIK: {penyewa.nik}")
    print(f"Nama: {penyewa.nama}")
    print(f"Telepon: {penyewa.telepon}")
    print(f"Alamat: {penyewa.alamat}")


def tampilkan_petugas(petugas: Petugas) -> None:
    """Menampilkan data petugas."""
    print("\n=== DATA PETUGAS ===")
    print(f"NIP: {petugas.nip}")
    print(f"Nama: {petugas.nama}")
    print(f"Jabatan: {petugas.jabatan}")
    print(f"Unit kerja: {petugas.unit_kerja}")
    print(f"Telepon: {petugas.telepon}")


def main() -> None:
    """Menjalankan demonstrasi model SIPALA."""
    alamat = buat_alamat()
    alat = AlatTani("ALT001", "Traktor", 250_000)
    alat_csv = AlatTani.dari_baris_csv("ALT002;Combine;500000")
    penyewa = Penyewa("1234567890123456", "Budi", alamat, "081234567890")
    petugas = Petugas(
        "PTG001",
        "Andi",
        "Operator",
        "UPJA Suka Maju",
        alamat,
        "081298765432",
    )

    tampilkan_alat(alat, alat_csv)
    tampilkan_penyewa(penyewa)
    tampilkan_petugas(petugas)


if __name__ == "__main__":
    main()
