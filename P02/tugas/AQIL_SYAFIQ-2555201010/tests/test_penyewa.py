"""Pengujian untuk kelas Penyewa."""

from src.model.penyewa import Penyewa


def test_identitas_penyewa() -> None:
    """Memastikan identitas penyewa ditampilkan dengan benar."""
    penyewa = Penyewa("12345", "Budi", "Bangkinang")
    assert penyewa.identitas() == "Budi (12345) — Desa Bangkinang"


def test_kontak_tanpa_nomor_telepon() -> None:
    """Memastikan pesan ditampilkan saat nomor telepon kosong."""
    penyewa = Penyewa("12345", "Budi", "Bangkinang")
    assert penyewa.kontak() == "Budi belum mencantumkan nomor telepon"


def test_kontak_dengan_nomor_telepon() -> None:
    """Memastikan nomor telepon penyewa ditampilkan."""
    penyewa = Penyewa("12345", "Siti", "Tambang", "081234567890")
    assert penyewa.kontak() == "Siti dapat dihubungi di 081234567890"
