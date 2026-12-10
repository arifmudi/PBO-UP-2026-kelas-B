"""Model produk UMKM Kios pertanian."""

from __future__ import annotations

from typing import Final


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
            raise ValueError("Kode produk tidak boleh kosong.")

        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama produk tidak boleh kosong.")

        if not self.harga_wajar(harga_modal):
            raise ValueError("Harga modal produk tidak wajar.")

        if isinstance(stok, bool) or not isinstance(stok, int):
            raise TypeError("Stok harus berupa bilangan bulat.")

        if stok < 0:
            raise ValueError("Stok tidak boleh negatif.")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_modal = harga_modal
        self._stok = stok

        Kios._jumlah_produk += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode produk."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama produk."""
        return self._nama

    @property
    def harga_modal(self) -> int:
        """Mengembalikan harga modal produk."""
        return self._harga_modal

    @property
    def stok(self) -> int:
        """Mengembalikan jumlah stok produk."""
        return self._stok

    @staticmethod
    def harga_wajar(nilai: int) -> bool:
        """Memeriksa kewajaran harga modal produk."""
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and Kios.HARGA_MINIMUM <= nilai <= Kios.HARGA_MAKSIMUM
        )

    @classmethod
    def jumlah_produk(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil didaftarkan."""
        return cls._jumlah_produk

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari teks dengan format kode;nama;harga;stok."""
        bagian = baris.strip().split(";")

        if len(bagian) != cls.JUMLAH_KOLOM_BARIS:
            raise ValueError(
                "Baris harus berisi kode, nama, harga modal, dan stok."
            )

        kode, nama, harga, stok = bagian

        if not harga.strip().isdigit():
            raise ValueError("Harga modal harus berupa bilangan bulat.")

        if not stok.strip().isdigit():
            raise ValueError("Stok harus berupa bilangan bulat.")

        return cls(
            kode,
            nama,
            int(harga.strip()),
            int(stok.strip()),
        )

    def harga_jual(self) -> int:
        """Menghitung harga jual berdasarkan persentase keuntungan."""
        keuntungan = (
            self.harga_modal * self.PERSEN_KEUNTUNGAN // 100
        )
        return self.harga_modal + keuntungan

    def tampilkan_info(self) -> str:
        """Menghasilkan informasi produk dengan format rata."""
        return (
            f"{self.kode:<10} "
            f"{self.nama:<20} "
            f"Rp{self.harga_modal:>12,} "
            f"Rp{self.harga_jual():>12,} "
            f"{self.stok:>5}"
        )
