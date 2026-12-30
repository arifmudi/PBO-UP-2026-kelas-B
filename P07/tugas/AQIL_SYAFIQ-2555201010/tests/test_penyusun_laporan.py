"""Pengujian penyusunan laporan penghasilan pegawai."""

import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural
from src.model.penyusun_laporan import PenyusunLaporan


def contoh_pegawai() -> list[Pegawai]:
    """Menyediakan contoh pegawai dari empat jenis yang sudah ada."""
    return [
        Pegawai("001", "Amin", 100_000),
        PegawaiLapangan("002", "Budi", 100_000, 25_000),
        PegawaiPenyuluh("003", "Citra", 100_000, 4, 50_000),
        PegawaiStruktural("004", "Dedi", 100_000, 20),
    ]


def test_laporan_menolak_daftar_kosong() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])


def test_laporan_menyimpan_jumlah_pegawai() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert len(laporan.rekap_penghasilan(5)) == 4


def test_laporan_menyalin_daftar_pegawai() -> None:
    pegawai = contoh_pegawai()
    laporan = PenyusunLaporan(pegawai)
    pegawai.clear()
    assert len(laporan.rekap_penghasilan(5)) == 4


def test_rekap_penghasilan_lima_hari() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.rekap_penghasilan(5) == [
        ("001 - Amin", 500_000),
        ("002 - Budi", 625_000),
        ("003 - Citra", 700_000),
        ("004 - Dedi", 500_000),
    ]


def test_rekap_penghasilan_dua_puluh_lima_hari() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.rekap_penghasilan(25) == [
        ("001 - Amin", 2_500_000),
        ("002 - Budi", 3_125_000),
        ("003 - Citra", 2_700_000),
        ("004 - Dedi", 2_000_000),
    ]


def test_penghasilan_tertinggi() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.tertinggi(5) == ("003 - Citra", 700_000)


def test_penghasilan_terendah() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.terendah(5) == ("001 - Amin", 500_000)


def test_total_penghasilan_lima_hari() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.total_penghasilan(5) == 2_325_000


def test_total_penghasilan_dua_puluh_lima_hari() -> None:
    laporan = PenyusunLaporan(contoh_pegawai())
    assert laporan.total_penghasilan(25) == 10_325_000


def test_laporan_menerima_jenis_pegawai_baru() -> None:
    class PegawaiKontrak(Pegawai):
        """Jenis pegawai baru untuk membuktikan polimorfisme."""

        def hitung_penghasilan(self, jumlah_hari: int) -> int:
            return super().hitung_penghasilan(jumlah_hari) + 75_000

    pegawai = [*contoh_pegawai(), PegawaiKontrak("005", "Eka", 100_000)]
    laporan = PenyusunLaporan(pegawai)

    assert laporan.rekap_penghasilan(1)[-1] == ("005 - Eka", 175_000)
    assert laporan.total_penghasilan(1) == 800_000

