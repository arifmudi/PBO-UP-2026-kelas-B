"""Model gerobak dorong yang memenuhi kontrak Sewaan secara struktural."""

from src.model.alat_tani import AlatTani


class GerobakDorong:
    """Gerobak sederhana tanpa mewarisi kelas AlatTani."""

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        if not AlatTani.tarif_wajar(tarif_harian):
            raise ValueError("Tarif gerobak tidak wajar.")
        self._kode = kode
        self._nama = nama
        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        """Mengembalikan kode gerobak."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama gerobak."""
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa gerobak."""
        hari = AlatTani.hari_valid(jumlah_hari)
        return self._tarif_harian * hari

    def keterangan(self) -> str:
        """Mengembalikan keterangan gerobak."""
        return (
            f"[{self._kode}] {self._nama} ? "
            f"{AlatTani.format_rupiah(self._tarif_harian)}/hari"
        )
