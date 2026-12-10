"""Pengujian hierarki kelas Pegawai."""

import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural

GAJI = 100_000
HARI = 5
PENGHASILAN_DASAR = 500_000
TRANSPORT = 25_000
PENGHASILAN_LAPANGAN = 625_000
JUMLAH_KELOMPOK = 4
INSENTIF = 50_000
PENGHASILAN_PENYULUH = 700_000
BATAS_HARI = 20
PENGHASILAN_STRUKTURAL = 2_000_000


def test_penghasilan_dasar_pegawai() -> None:
    pegawai = Pegawai("001", "Amin", GAJI)
    assert pegawai.hitung_penghasilan(HARI) == PENGHASILAN_DASAR


def test_nip_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("", "Amin", GAJI)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("001", " ", GAJI)


def test_gaji_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("001", "Amin", 0)


def test_gaji_boolean_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("001", "Amin", True)


def test_jumlah_hari_nol_ditolak() -> None:
    pegawai = Pegawai("001", "Amin", GAJI)
    with pytest.raises(ValueError):
        pegawai.hitung_penghasilan(0)


def test_jumlah_hari_negatif_ditolak() -> None:
    pegawai = Pegawai("001", "Amin", GAJI)
    with pytest.raises(ValueError):
        pegawai.hitung_penghasilan(-1)


def test_pegawai_sama_berdasarkan_nip() -> None:
    pertama = Pegawai("001", "Amin", GAJI)
    kedua = Pegawai("001", "Budi", GAJI + 1)
    assert pertama == kedua


def test_pegawai_berbeda_nip() -> None:
    pertama = Pegawai("001", "Amin", GAJI)
    kedua = Pegawai("002", "Amin", GAJI)
    assert pertama != kedua


def test_pegawai_dapat_menjadi_kunci_dict() -> None:
    pegawai = Pegawai("001", "Amin", GAJI)
    data = {pegawai: "Aktif"}
    assert data[pegawai] == "Aktif"


def test_str_dan_repr_pegawai() -> None:
    pegawai = Pegawai("001", "Amin", GAJI)
    assert str(pegawai) == "001 - Amin"
    assert "Pegawai(" in repr(pegawai)


def test_penghasilan_pegawai_lapangan() -> None:
    pegawai = PegawaiLapangan("002", "Budi", GAJI, TRANSPORT)
    assert pegawai.hitung_penghasilan(HARI) == PENGHASILAN_LAPANGAN


def test_tunjangan_transport_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiLapangan("002", "Budi", GAJI, -1)


def test_penghasilan_pegawai_penyuluh() -> None:
    pegawai = PegawaiPenyuluh(
        "003", "Citra", GAJI, JUMLAH_KELOMPOK, INSENTIF
    )
    assert pegawai.hitung_penghasilan(HARI) == PENGHASILAN_PENYULUH


def test_jumlah_kelompok_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiPenyuluh("003", "Citra", GAJI, -1, INSENTIF)


def test_insentif_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiPenyuluh("003", "Citra", GAJI, JUMLAH_KELOMPOK, -1)


def test_penghasilan_pegawai_struktural_dibatasi() -> None:
    pegawai = PegawaiStruktural("004", "Dedi", GAJI, BATAS_HARI)
    assert pegawai.hitung_penghasilan(25) == PENGHASILAN_STRUKTURAL


def test_maksimum_hari_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiStruktural("004", "Dedi", GAJI, 0)
