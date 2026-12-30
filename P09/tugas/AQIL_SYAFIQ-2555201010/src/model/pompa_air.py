"""Model pompa air sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Alat pompa air dengan biaya solar berdasarkan debit."""
    JUMLAH_KOLOM_CSV_SUBKELAS = 4
    """Pompa air bermesin dengan konsumsi solar sesuai debit."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(self, kode: str, nama: str, tarif_harian: int, debit: int) -> None:
        super().__init__(kode, nama, tarif_harian)
        if isinstance(debit, bool) or not isinstance(debit, int):
            raise TypeError("Debit harus berupa bilangan bulat.")
        if debit <= 0:
            raise ValueError("Debit harus lebih dari nol.")
        self._debit = debit

    @property
    def debit(self) -> int:
        """Mengembalikan debit pompa dalam liter per menit."""
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung perkiraan konsumsi solar per hari."""
        return (self._debit * self.LITER_PER_SERATUS_DEBIT) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar selama masa penyewaan."""
        return (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan pompa air."""
        return "Pastikan sumber air dan bahan bakar tersedia."

    def keterangan(self) -> str:
        """Menghasilkan keterangan pompa air."""
        return (
            f"{super().keterangan()} · {self._debit} L/mnt"
            f" · ±{self.konsumsi_solar_harian()} L solar/hari"
        )

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        """Membuat pompa dari kode;nama;tarif;debit."""
        bagian = [nilai.strip() for nilai in baris.strip().split(";")]
        if len(bagian) != cls.JUMLAH_KOLOM_CSV_SUBKELAS:
            raise ValueError("Baris pompa air harus berisi empat kolom.")
        kode, nama, tarif, debit = bagian
        if not kode or not nama or not tarif.isdigit() or not debit.isdigit():
            raise ValueError("Data pompa air tidak valid.")
        return cls(kode, nama, int(tarif), int(debit))
