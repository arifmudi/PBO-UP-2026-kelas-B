"""Kelas induk untuk hierarki pegawai."""

class Pegawai:
    """Mewakili pegawai pada sebuah instansi."""

    def __init__(self, nip: str, nama: str, gaji_harian: int) -> None:
        """Inisialisasi identitas dan gaji pokok pegawai."""
        if not isinstance(nip, str) or not nip.strip():
            raise ValueError("NIP tidak boleh kosong.")
        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama tidak boleh kosong.")
        self._validasi_bilangan("Gaji harian", gaji_harian, 1)
        self._nip = nip.strip()
        self._nama = nama.strip()
        self._gaji_harian = gaji_harian

    @staticmethod
    def _validasi_bilangan(nama: str, nilai: int, minimum: int) -> None:
        """Menolak nilai yang bukan bilangan bulat sesuai batas minimum."""
        if (
            not isinstance(nilai, int)
            or isinstance(nilai, bool)
            or nilai < minimum
        ):
            raise ValueError(f"{nama} minimal {minimum} dan harus bilangan bulat.")

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung penghasilan dasar berdasarkan jumlah hari kerja."""
        self._validasi_bilangan("Jumlah hari", jumlah_hari, 1)
        return self._gaji_harian * jumlah_hari

    def __str__(self) -> str:
        """Menghasilkan identitas pegawai dalam bentuk teks."""
        return f"{self._nip} - {self._nama}"

    def __repr__(self) -> str:
        """Menghasilkan representasi teknis objek pegawai."""
        return (
            f"{type(self).__name__}("
            f"nip={self._nip!r}, nama={self._nama!r}, "
            f"gaji_harian={self._gaji_harian!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Membandingkan pegawai berdasarkan NIP sebagai identitas."""
        if not isinstance(other, Pegawai):
            return False
        return self._nip == other._nip

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan NIP."""
        return hash(self._nip)
