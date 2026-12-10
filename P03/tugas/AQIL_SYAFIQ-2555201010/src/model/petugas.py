"""Model petugas UPJA dengan enkapsulasi."""

from src.model.alamat import Alamat


class Petugas:
    """Identitas dan informasi petugas pelayanan UPJA."""

    def __init__(
        self,
        nip: str,
        nama: str,
        jabatan: str,
        unit_kerja: str,
        alamat: Alamat,
        telepon: str,
    ) -> None:
        self._nip = nip
        self._nama = nama
        self._jabatan = jabatan
        self._unit_kerja = unit_kerja
        self._alamat = alamat
        self._telepon = "-"
        self.telepon = telepon

    # NIP hanya boleh dibaca.
    @property
    def nip(self) -> str:
        return self._nip

    # Nama petugas hanya boleh dibaca.
    @property
    def nama(self) -> str:
        return self._nama

    # Jabatan hanya boleh dibaca.
    @property
    def jabatan(self) -> str:
        return self._jabatan

    # Unit kerja hanya boleh dibaca.
    @property
    def unit_kerja(self) -> str:
        return self._unit_kerja

    # Alamat menggunakan value object immutable.
    @property
    def alamat(self) -> Alamat:
        return self._alamat

    # Telepon dapat diubah setelah validasi.
    @property
    def telepon(self) -> str:
        return self._telepon

    @telepon.setter
    def telepon(self, nilai: str) -> None:
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Telepon tidak boleh kosong.")
        self._telepon = nilai
