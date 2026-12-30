"""Pengujian model Penyewa."""

import pytest
from src.model.alamat import Alamat
from src.model.penyewa import Penyewa


def buat_alamat() -> Alamat:
    return Alamat("Jl. Merdeka", "Suka Maju", "Tambang", "Kampar", "Riau", "28461")


def buat_penyewa() -> Penyewa:
    return Penyewa("1234567890123456", "Budi", buat_alamat(), "081234567890")


def test_identitas_penyewa() -> None:
    penyewa = buat_penyewa()
    assert penyewa.nik == "1234567890123456"
    assert penyewa.nama == "Budi"


def test_alamat_penyewa() -> None:
    assert buat_penyewa().alamat.desa == "Suka Maju"


def test_telepon_dapat_diubah() -> None:
    penyewa = buat_penyewa()
    penyewa.telepon = "081111111111"
    assert penyewa.telepon == "081111111111"


def test_nik_hanya_dapat_dibaca() -> None:
    with pytest.raises(AttributeError):
        buat_penyewa().nik = "9876543210987654"  # type: ignore[misc]


@pytest.mark.parametrize("nik", ["123", "123456789012345X", "", "12345678901234567"])
def test_nik_menolak_format_tidak_valid(nik: str) -> None:
    with pytest.raises(ValueError):
        Penyewa(nik, "Budi", buat_alamat())


@pytest.mark.parametrize("telepon", ["", "   ", None])
def test_telepon_menolak_nilai_tidak_valid(telepon: object) -> None:
    with pytest.raises(ValueError):
        Penyewa("1234567890123456", "Budi", buat_alamat(), telepon)  # type: ignore[arg-type]


def test_alamat_harus_berupa_objek_alamat() -> None:
    with pytest.raises(TypeError):
        Penyewa("1234567890123456", "Budi", "Jl. Merdeka")  # type: ignore[arg-type]
