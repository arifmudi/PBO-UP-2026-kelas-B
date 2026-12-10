"""Pegawai lapangan dengan tambahan tunjangan transportasi."""

from src.model.pegawai import Pegawai


class PegawaiLapangan(Pegawai):
    """Pegawai yang memperoleh tunjangan transport per hari kerja."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_harian: int,
        tunjangan_transport: int,
    ) -> None:
        """Inisialisasi pegawai lapangan dan tunjangan transport."""
        super().__init__(nip, nama, gaji_harian)
        self._validasi_bilangan("Tunjangan transport", tunjangan_transport, 0)
        self._tunjangan_transport = tunjangan_transport

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung gaji dasar ditambah tunjangan transport harian."""
        penghasilan_dasar = super().hitung_penghasilan(jumlah_hari)
        return penghasilan_dasar + (
            self._tunjangan_transport * jumlah_hari
        )
