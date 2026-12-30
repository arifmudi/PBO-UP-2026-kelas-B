"""Baris transaksi sewa dengan snapshot data alat."""

from src.model.alat_tani import AlatTani


class BarisSewa:
    """Menyimpan alat, durasi, dan data alat saat transaksi dibuat."""

    def __init__(self, alat: AlatTani, jumlah_hari: int) -> None:
        if not isinstance(alat, AlatTani):
            raise TypeError("Alat harus berupa objek AlatTani.")

        if isinstance(jumlah_hari, bool) or not isinstance(jumlah_hari, int):
            raise TypeError("Jumlah hari harus berupa bilangan bulat.")

        if jumlah_hari <= 0:
            raise ValueError("Jumlah hari harus lebih dari nol.")

        self._alat = alat
        self._jumlah_hari = jumlah_hari

        # Snapshot agar nota lama tidak berubah ketika data alat diperbarui.
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._tarif_saat_sewa = alat.tarif_harian
        self._subtotal_saat_sewa = alat.biaya_sewa(jumlah_hari)

    @property
    def alat(self) -> AlatTani:
        """Mengembalikan referensi alat."""
        return self._alat

    @property
    def jumlah_hari(self) -> int:
        """Mengembalikan lama penyewaan."""
        return self._jumlah_hari

    @property
    def kode_alat(self) -> str:
        """Mengembalikan kode alat saat transaksi dibuat."""
        return self._kode_alat

    @property
    def nama_alat(self) -> str:
        """Mengembalikan nama alat saat transaksi dibuat."""
        return self._nama_alat

    @property
    def tarif_saat_sewa(self) -> int:
        """Mengembalikan tarif saat transaksi dibuat."""
        return self._tarif_saat_sewa

    def subtotal(self) -> int:
        """Menghitung subtotal berdasarkan tarif snapshot."""
        return self._subtotal_saat_sewa

    def baris_nota(self) -> str:
        """Membentuk satu baris rincian nota."""
        nama = self._nama_alat
        durasi = f"{self._jumlah_hari} hr"
        tarif = AlatTani.format_rupiah(self._tarif_saat_sewa)
        subtotal = AlatTani.format_rupiah(self.subtotal())

        return f"{nama:<30} {durasi:>5} × {tarif:>12} = {subtotal:>12}"  # noqa: RUF001
