"""Pegawai penyuluh dengan insentif kelompok binaan."""

from src.model.pegawai import Pegawai


class PegawaiPenyuluh(Pegawai):
    """Pegawai penyuluh yang memperoleh insentif kelompok binaan."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_harian: int,
        jumlah_kelompok_binaan: int,
        insentif_per_kelompok: int,
    ) -> None:
        """Inisialisasi pegawai penyuluh dan atribut kelompok binaan."""
        super().__init__(nip, nama, gaji_harian)
        self._validasi_bilangan(
            "Jumlah kelompok binaan", jumlah_kelompok_binaan, 0
        )
        self._validasi_bilangan(
            "Insentif per kelompok", insentif_per_kelompok, 0
        )
        self._jumlah_kelompok_binaan = jumlah_kelompok_binaan
        self._insentif_per_kelompok = insentif_per_kelompok

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung penghasilan berdasarkan hari dan kelompok binaan."""
        penghasilan_dasar = super().hitung_penghasilan(jumlah_hari)
        insentif = (
            self._jumlah_kelompok_binaan * self._insentif_per_kelompok
        )
        return penghasilan_dasar + insentif
