"""Model traktor sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Traktor(AlatTani):
    """Alat traktor dengan biaya operator harian."""
    JUMLAH_KOLOM_CSV_SUBKELAS = 4
    """Traktor roda dua yang wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, tenaga_kuda: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if isinstance(tenaga_kuda, bool) or not isinstance(tenaga_kuda, int):
            raise TypeError("Tenaga kuda harus berupa bilangan bulat.")
        if tenaga_kuda <= 0:
            raise ValueError("Tenaga kuda harus lebih dari nol.")
        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        """Mengembalikan tenaga mesin dalam HP."""
        return self._tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator untuk seluruh hari sewa."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Pengoperasian wajib didampingi operator."

    def keterangan(self) -> str:
        """Menghasilkan keterangan traktor."""
        return (
            f"{super().keterangan()} · {self._tenaga_kuda} HP"
            " · termasuk operator"
        )

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Traktor:
        """Membuat traktor dari kode;nama;tarif;tenaga_kuda."""
        bagian = [nilai.strip() for nilai in baris.strip().split(";")]
        if len(bagian) != cls.JUMLAH_KOLOM_CSV_SUBKELAS:
            raise ValueError("Baris traktor harus berisi empat kolom.")
        kode, nama, tarif, tenaga_kuda = bagian
        if not kode or not nama or not tarif.isdigit() or not tenaga_kuda.isdigit():
            raise ValueError("Data traktor tidak valid.")
        return cls(kode, nama, int(tarif), int(tenaga_kuda))
