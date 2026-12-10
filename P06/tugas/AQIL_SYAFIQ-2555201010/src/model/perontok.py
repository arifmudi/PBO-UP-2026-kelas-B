"""Model mesin perontok sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mesin perontok padi dengan minimum sewa dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, kapasitas: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if isinstance(kapasitas, bool) or not isinstance(kapasitas, int):
            raise TypeError("Kapasitas harus berupa bilangan bulat.")
        if kapasitas <= 0:
            raise ValueError("Kapasitas harus lebih dari nol.")
        self._kapasitas = kapasitas

    @property
    def kapasitas(self) -> int:
        """Mengembalikan kapasitas perontok dalam kg per jam."""
        return self._kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Mengembalikan jumlah hari dengan memperhitungkan minimum sewa."""
        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menagih sekurang-kurangnya dua hari melalui method induk."""
        return super().biaya_sewa(self.hari_ditagih(jumlah_hari))

    def keterangan(self) -> str:
        """Menghasilkan keterangan mesin perontok."""
        return (
            f"{super().keterangan()} · {self._kapasitas} kg/jam"
            f" · minimum {self.MINIMUM_HARI_SEWA} hari"
        )

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        """Membuat perontok dari kode;nama;tarif;kapasitas."""
        bagian = [nilai.strip() for nilai in baris.strip().split(";")]
        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("Baris perontok harus berisi empat kolom.")
        kode, nama, tarif, kapasitas = bagian
        if not kode or not nama or not tarif.isdigit() or not kapasitas.isdigit():
            raise ValueError("Data perontok tidak valid.")
        return cls(kode, nama, int(tarif), int(kapasitas))
