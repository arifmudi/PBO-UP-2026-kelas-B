"""Pengujian value object Alamat."""

import pytest
from src.model.alamat import Alamat


def buat_alamat() -> Alamat:
    return Alamat("Jl. Merdeka", "Suka Maju", "Tambang", "Kampar", "Riau", "28461")


def test_alamat_valid() -> None:
    assert buat_alamat().desa == "Suka Maju"


def test_alamat_tidak_dapat_diubah() -> None:
    alamat = buat_alamat()
    with pytest.raises(AttributeError):
        alamat.desa = "Desa Baru"  # type: ignore[misc]


@pytest.mark.parametrize("nilai", ["", "   ", None])
def test_alamat_menolak_nilai_kosong(nilai: object) -> None:
    with pytest.raises(ValueError):
        Alamat(nilai, "Desa", "Kecamatan", "Kabupaten", "Provinsi", "12345")  # type: ignore[arg-type]
