"""Transaksi penyewaan alat pertanian UPJA."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.galat import AlatSudahAdaDalamSewa, BatasAlatTerlampaui, TransaksiTerkunci
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa

BATAS_ALAT_PER_SEWA: Final[int] = 10


class Sewa:
    """Transaksi sewa yang memiliki baris-baris sewa."""

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not isinstance(nomor, str) or not nomor.strip():
            raise ValueError("Nomor sewa tidak boleh kosong.")

        if not isinstance(penyewa, Penyewa):
            raise TypeError("Penyewa harus berupa objek Penyewa.")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN

    @property
    def nomor(self) -> str:
        """Mengembalikan nomor transaksi."""
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        """Mengembalikan penyewa yang terkait dengan transaksi."""
        return self._penyewa

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan salinan baca-saja dari daftar baris."""
        return tuple(self._baris)

    @property
    def status(self) -> StatusSewa:
        """Mengembalikan status transaksi."""
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status transaksi dengan nilai Enum yang valid."""
        if not isinstance(status, StatusSewa):
            raise TypeError("Status harus berupa StatusSewa.")
        self._status = status

    def jumlah_alat(self) -> int:
        """Mengembalikan jumlah baris alat dalam transaksi."""
        return len(self._baris)

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        """Menambahkan alat setelah memeriksa aturan transaksi."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci("Transaksi yang selesai atau batal tidak dapat diubah.")

        if not isinstance(alat, AlatTani):
            raise TypeError("Alat harus berupa objek AlatTani.")

        if len(self._baris) >= BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                f"Satu transaksi maksimal {BATAS_ALAT_PER_SEWA} alat."
            )

        if any(baris.kode_alat == alat.kode for baris in self._baris):
            raise AlatSudahAdaDalamSewa("Alat yang sama tidak boleh ditambahkan dua kali.")

        self._baris.append(BarisSewa(alat, jumlah_hari))

    @contextmanager
    def transaksi(self) -> Iterator[Sewa]:
        """Menjalankan transaksi dengan pemulihan baris jika terjadi kesalahan."""
        semula = list(self._baris)
        try:
            yield self
        except Exception:
            self._baris = semula
            raise

    def total(self) -> int:
        """Menghitung total seluruh baris transaksi."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Membentuk nota berdasarkan data transaksi."""
        alamat = self._penyewa.alamat
        identitas = (
            f"{self._penyewa.nama} ({self._penyewa.nik}) — "
            f"{alamat.desa}, {alamat.kecamatan}"
        )
        pemisah = "-" * 68
        rincian = "\n".join(baris.baris_nota() for baris in self._baris)
        total = AlatTani.format_rupiah(self.total())

        return (
            f"NOTA SEWA {self._nomor}\n"
            f"{identitas}\n"
            f"{pemisah}\n"
            f"{rincian}\n"
            f"{pemisah}\n"
            f"{'TOTAL':<58}{total:>10}"
        )
