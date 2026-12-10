"""Model domain: petugas yang melayani penyewaan alat UPJA."""


class Petugas:
    """Identitas dan informasi petugas pelayanan UPJA."""

    def __init__(
        self,
        nip: str,
        nama: str,
        jabatan: str,
        unit_kerja: str,
        telepon: str = "-",
    ) -> None:
        self._nip = nip
        self._nama = nama
        self._jabatan = jabatan
        self._unit_kerja = unit_kerja
        self._telepon = telepon

    def identitas(self) -> str:
        """Mengembalikan identitas dan jabatan petugas."""
        return f"{self._nama} ({self._nip}) — {self._jabatan}"

    def informasi_unit(self) -> str:
        """Mengembalikan informasi unit kerja petugas."""
        return f"{self._nama} bertugas di {self._unit_kerja}"

    def kontak(self) -> str:
        """Mengembalikan informasi kontak petugas."""
        if self._telepon == "-":
            return f"{self._nama} belum mencantumkan nomor telepon"
        return f"{self._nama} dapat dihubungi di {self._telepon}"
