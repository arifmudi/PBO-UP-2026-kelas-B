"""Pegawai struktural dengan batas maksimum hari pembayaran."""

from src.model.pegawai import Pegawai


class PegawaiStruktural(Pegawai):
    """Pegawai struktural dengan batas hari pembayaran."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_harian: int,
        maksimum_hari_dibayar: int,
    ) -> None:
        """Inisialisasi pegawai struktural dan batas hari pembayaran."""
        super().__init__(nip, nama, gaji_harian)
        self._validasi_bilangan(
            "Maksimum hari dibayar", maksimum_hari_dibayar, 1
        )
        self._maksimum_hari_dibayar = maksimum_hari_dibayar

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Membatasi jumlah hari sebelum meneruskan perhitungan ke induk."""
        hari_dibayar = min(jumlah_hari, self._maksimum_hari_dibayar)
        return super().hitung_penghasilan(hari_dibayar)
