"""Model penyewa UPJA dengan enkapsulasi."""

from typing import Final

from src.galat import NikTidakValid, TeleponTidakValid
from src.model.alamat import Alamat

PANJANG_NIK: Final[int] = 16


class Penyewa:
    """Identitas petani penyewa alat UPJA."""

    def __init__(
        self,
        nik: str,
        nama: str,
        alamat: Alamat,
        telepon: str = "-",
    ) -> None:
        if not isinstance(nik, str) or len(nik) != PANJANG_NIK or not nik.isdigit():
            raise NikTidakValid("NIK harus terdiri dari tepat 16 digit.")
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong.")
        if not isinstance(alamat, Alamat):
            raise TypeError("Alamat harus berupa objek Alamat.")

        self._nik = nik
        self._nama = nama
        self._alamat = alamat
        self._telepon = "-"
        self.telepon = telepon

    # NIK hanya boleh dibaca.
    @property
    def nik(self) -> str:
        return self._nik

    # Nama hanya boleh dibaca.
    @property
    def nama(self) -> str:
        return self._nama

    # Alamat menggunakan value object yang immutable.
    @property
    def alamat(self) -> Alamat:
        return self._alamat

    # Nomor telepon dapat diubah setelah validasi.
    @property
    def telepon(self) -> str:
        return self._telepon

    @telepon.setter
    def telepon(self, nilai: str) -> None:
        if not isinstance(nilai, str) or not nilai.strip():
            raise TeleponTidakValid("Telepon tidak boleh kosong.")
        self._telepon = nilai
