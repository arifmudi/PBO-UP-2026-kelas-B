"""Model alat pertanian UPJA dengan enkapsulasi dan anggota kelas."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final

from src.galat import HariTidakValid, TarifTidakValid


class AlatTani(ABC):
    """Menyimpan identitas, tarif, dan perilaku alat pertanian."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_CSV: Final[int] = 3

    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        self._kode = kode
        self._nama = nama
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian
        AlatTani._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode alat."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama alat."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Mengembalikan tarif sewa harian."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        """Mengatur tarif setelah memeriksa kewajarannya."""
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            raise TypeError("Tarif harian harus berupa bilangan bulat.")

        if not AlatTani.tarif_wajar(nilai):
            minimum = AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)
            maksimum = AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)
            raise TarifTidakValid(
                f"Tarif harus antara {minimum} dan {maksimum}."
            )

        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa apakah tarif berada dalam rentang yang diperbolehkan."""
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah bilangan menjadi format mata uang rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah teks rupiah menjadi bilangan bulat."""
        angka = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(angka)
        except ValueError as penyebab:
            raise TarifTidakValid("Format tarif rupiah tidak valid.") from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah seluruh alat yang berhasil dibuat."""
        return cls._jumlah_terdaftar

    def keterangan(self) -> str:
        """Menghasilkan keterangan umum alat untuk dibaca manusia."""
        return (
            f"[{self._kode}] {self._nama} — "
            f"{self.format_rupiah(self._tarif_harian)}/hari"
        )

    def __str__(self) -> str:
        """Menghasilkan tampilan alat yang mudah dibaca manusia."""
        return self.keterangan()

    def __repr__(self) -> str:
        """Menghasilkan representasi teknis objek."""
        return (
            f"{type(self).__name__}(kode={self._kode!r}, "
            f"nama={self._nama!r}, tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, lain: object) -> bool:
        """Dua alat dianggap sama bila kode identitasnya sama."""
        if not isinstance(lain, AlatTani):
            return NotImplemented
        return self._kode == lain._kode

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan kode identitas alat."""
        return hash(self._kode)
    @staticmethod
    def hari_valid(jumlah_hari: int) -> int:
        """Memastikan durasi sewa berupa bilangan bulat positif."""
        if isinstance(jumlah_hari, bool) or not isinstance(jumlah_hari, int):
            raise TypeError("Jumlah hari harus berupa bilangan bulat.")
        if jumlah_hari <= 0:
            raise HariTidakValid("Jumlah hari harus lebih dari nol.")
        return jumlah_hari

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Memvalidasi dan mengembalikan jumlah hari yang ditagihkan."""
        return self.hari_valid(jumlah_hari)

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung tarif dasar dan biaya tambahan secara bersama."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan persentase tarif harian."""
        if (
            isinstance(hari_terlambat, bool)
            or not isinstance(hari_terlambat, int)
        ):
            raise TypeError("Hari terlambat harus berupa bilangan bulat.")

        if hari_terlambat < 0:
            raise HariTidakValid("Hari terlambat tidak boleh negatif.")

        denda_per_hari = (
            self.tarif_harian * self.PERSEN_DENDA_HARIAN // 100
        )
        return denda_per_hari * hari_terlambat
