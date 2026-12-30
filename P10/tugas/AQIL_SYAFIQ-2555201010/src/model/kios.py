"""Model produk UMKM Kios pertanian."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.kios_galat import (
    BarisProdukTidakValid,
    DataKiosTidakValid,
    HargaModalTidakValid,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTidakDitemukan,
    StokTidakMencukupi,
    StokTidakValid,
    TransaksiKiosTerkunci,
)


class Kios:
    """Mengelola produk pertanian yang dijual oleh kios UMKM."""

    HARGA_MINIMUM: Final[int] = 1_000
    HARGA_MAKSIMUM: Final[int] = 100_000_000
    PERSEN_KEUNTUNGAN: Final[int] = 15
    JUMLAH_KOLOM_BARIS: Final[int] = 4

    _jumlah_produk: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        stok: int,
    ) -> None:
        if not isinstance(kode, str) or not kode.strip():
            raise KodeProdukTidakValid("Kode produk tidak boleh kosong.")

        if not isinstance(nama, str) or not nama.strip():
            raise NamaProdukTidakValid("Nama produk tidak boleh kosong.")

        if not self.harga_wajar(harga_modal):
            raise HargaModalTidakValid("Harga modal produk tidak wajar.")

        if isinstance(stok, bool) or not isinstance(stok, int):
            raise TypeError("Stok harus berupa bilangan bulat.")

        if stok < 0:
            raise StokTidakValid("Stok tidak boleh negatif.")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_modal = harga_modal
        self._stok = stok
        self._terkunci = False

        Kios._jumlah_produk += 1

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def stok(self) -> int:
        return self._stok

    @staticmethod
    def harga_wajar(nilai: int) -> bool:
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and Kios.HARGA_MINIMUM <= nilai <= Kios.HARGA_MAKSIMUM
        )

    @classmethod
    def jumlah_produk(cls) -> int:
        return cls._jumlah_produk

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        bagian = baris.strip().split(";")
        if len(bagian) != cls.JUMLAH_KOLOM_BARIS:
            raise BarisProdukTidakValid(
                "Baris harus berisi kode, nama, harga modal, dan stok."
            )

        kode, nama, harga, stok = bagian

        try:
            harga_angka = int(harga.strip())
        except ValueError as penyebab:
            raise HargaModalTidakValid(
                "Harga modal harus berupa bilangan bulat."
            ) from penyebab

        try:
            stok_angka = int(stok.strip())
        except ValueError as penyebab:
            raise BarisProdukTidakValid(
                "Stok harus berupa bilangan bulat."
            ) from penyebab

        return cls(kode, nama, harga_angka, stok_angka)

    def harga_jual(self) -> int:
        keuntungan = self.harga_modal * self.PERSEN_KEUNTUNGAN // 100
        return self.harga_modal + keuntungan

    def tampilkan_info(self) -> str:
        return (
            f"{self.kode:<10} "
            f"{self.nama:<20} "
            f"Rp{self.harga_modal:>12,} "
            f"Rp{self.harga_jual():>12,} "
            f"{self.stok:>5}"
        )

    def kurangi_stok(self, jumlah: int) -> None:
        """Mengurangi stok jika transaksi memenuhi aturan."""
        if self._terkunci:
            raise TransaksiKiosTerkunci("Transaksi produk sedang terkunci.")

        if isinstance(jumlah, bool) or not isinstance(jumlah, int):
            raise TypeError("Jumlah pengurangan harus berupa bilangan bulat.")

        if jumlah <= 0:
            raise StokTidakValid("Jumlah pengurangan harus lebih dari nol.")

        if jumlah > self._stok:
            raise StokTidakMencukupi("Stok produk tidak mencukupi.")

        self._stok -= jumlah

    def tambah_stok(self, jumlah: int) -> None:
        """Menambahkan stok produk."""
        if self._terkunci:
            raise TransaksiKiosTerkunci("Transaksi produk sedang terkunci.")

        if isinstance(jumlah, bool) or not isinstance(jumlah, int):
            raise TypeError("Jumlah penambahan harus berupa bilangan bulat.")

        if jumlah <= 0:
            raise StokTidakValid("Jumlah penambahan harus lebih dari nol.")

        self._stok += jumlah

    def kunci_transaksi(self) -> None:
        """Mengunci perubahan stok produk."""
        self._terkunci = True

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Memulihkan stok jika transaksi mengalami kegagalan."""
        if self._terkunci:
            raise TransaksiKiosTerkunci("Transaksi produk sedang terkunci.")

        stok_semula = self._stok
        try:
            yield self
        except Exception:
            self._stok = stok_semula
            raise


def pesan_untuk_pengguna(galat: Exception) -> str:
    """Menerjemahkan eksepsi menjadi pesan yang mudah dipahami."""
    pesan: dict[type[Exception], str] = {
        KodeProdukTidakValid: "Kode produk harus diisi dengan benar.",
        NamaProdukTidakValid: "Nama produk harus diisi dengan benar.",
        HargaModalTidakValid: "Harga modal produk tidak valid.",
        StokTidakValid: "Jumlah stok tidak valid.",
        BarisProdukTidakValid: "Format baris data produk tidak valid.",
        TransaksiKiosTerkunci: "Transaksi tidak dapat diubah karena sudah dikunci.",
        StokTidakMencukupi: "Stok produk tidak mencukupi.",
        ProdukTidakDitemukan: "Produk tidak ditemukan.",
        DataKiosTidakValid: "Data produk tidak valid.",
    }
    for jenis, keterangan in pesan.items():
        if isinstance(galat, jenis):
            return keterangan
    return "Terjadi kesalahan yang tidak dapat diproses."
