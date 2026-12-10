"""Pengujian model Petugas."""

import pytest
from src.model.alamat import Alamat
from src.model.petugas import Petugas


def buat_alamat() -> Alamat:
    """Membuat alamat untuk pengujian."""
    return Alamat(
        "Jl. Merdeka",
        "Suka Maju",
        "Tambang",
        "Kampar",
        "Riau",
        "28461",
    )


def buat_petugas() -> Petugas:
    """Membuat objek Petugas untuk pengujian."""
    return Petugas(
        "PTG001",
        "Andi",
        "Operator",
        "UPJA Suka Maju",
        buat_alamat(),
        "081234567890",
    )


def test_identitas_petugas() -> None:
    petugas = buat_petugas()
    assert petugas.nip == "PTG001"
    assert petugas.nama == "Andi"


def test_jabatan_dan_unit_kerja() -> None:
    petugas = buat_petugas()
    assert petugas.jabatan == "Operator"
    assert petugas.unit_kerja == "UPJA Suka Maju"


def test_alamat_petugas() -> None:
    petugas = buat_petugas()
    assert petugas.alamat == buat_alamat()


def test_telepon_dapat_diubah() -> None:
    petugas = buat_petugas()
    petugas.telepon = "081111111111"
    assert petugas.telepon == "081111111111"


def test_nip_hanya_dapat_dibaca() -> None:
    petugas = buat_petugas()
    with pytest.raises(AttributeError):
        petugas.nip = "PTG002"  # type: ignore[misc]


def test_nama_hanya_dapat_dibaca() -> None:
    petugas = buat_petugas()
    with pytest.raises(AttributeError):
        petugas.nama = "Budi"  # type: ignore[misc]


def test_jabatan_hanya_dapat_dibaca() -> None:
    petugas = buat_petugas()
    with pytest.raises(AttributeError):
        petugas.jabatan = "Admin"  # type: ignore[misc]


def test_unit_kerja_hanya_dapat_dibaca() -> None:
    petugas = buat_petugas()
    with pytest.raises(AttributeError):
        petugas.unit_kerja = "UPJA Baru"  # type: ignore[misc]


def test_alamat_hanya_dapat_dibaca() -> None:
    petugas = buat_petugas()
    with pytest.raises(AttributeError):
        petugas.alamat = buat_alamat()  # type: ignore[misc]


def test_telepon_menolak_nilai_kosong() -> None:
    petugas = buat_petugas()
    with pytest.raises(ValueError):
        petugas.telepon = ""


def test_telepon_menolak_nilai_spasi() -> None:
    petugas = buat_petugas()
    with pytest.raises(ValueError):
        petugas.telepon = "   "


def test_telepon_menolak_nilai_none() -> None:
    petugas = buat_petugas()
    with pytest.raises(ValueError):
        petugas.telepon = None  # type: ignore[assignment]
