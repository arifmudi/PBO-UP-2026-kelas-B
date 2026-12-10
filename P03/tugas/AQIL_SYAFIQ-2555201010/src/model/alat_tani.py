"""Model alat pertanian UPJA dengan enkapsulasi."""

from typing import Final

BATAS_MAKSIMAL_TARIF_HARIAN: Final[int] = 5_000_000


class AlatTani:
    """Menyimpan identitas dan tarif sewa alat."""

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        self._kode = kode
        self._nama = nama
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian

    # Kode alat hanya boleh dibaca.
    @property
    def kode(self) -> str:
        return self._kode

    # Nama alat hanya boleh dibaca.
    @property
    def nama(self) -> str:
        return self._nama

    # Tarif dapat diubah setelah melewati validasi.
    @property
    def tarif_harian(self) -> int:
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            raise TypeError("Tarif harian harus berupa bilangan bulat.")
        if not 0 < nilai <= BATAS_MAKSIMAL_TARIF_HARIAN:
            raise ValueError(
                "Tarif harus lebih dari 0 dan maksimal Rp5.000.000."
            )
        self._tarif_harian = nilai

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa berdasarkan jumlah hari."""
        if isinstance(jumlah_hari, bool) or not isinstance(jumlah_hari, int):
            raise TypeError("Jumlah hari harus berupa bilangan bulat.")
        if jumlah_hari <= 0:
            raise ValueError("Jumlah hari harus lebih dari nol.")
        return self.tarif_harian * jumlah_hari
