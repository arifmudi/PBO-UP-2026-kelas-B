"""Pengujian model AlatTani."""

import pytest
from src.model.alat_tani import AlatTani


def buat_alat() -> AlatTani:
    return AlatTani("ALT001", "Traktor", 250_000)


def test_identitas_alat() -> None:
    alat = buat_alat()
    assert alat.kode == "ALT001"
    assert alat.nama == "Traktor"


def test_tarif_dapat_diubah() -> None:
    alat = buat_alat()
    alat.tarif_harian = 300_000
    assert alat.tarif_harian == 300_000


def test_kode_hanya_dapat_dibaca() -> None:
    with pytest.raises(AttributeError):
        buat_alat().kode = "ALT002"  # type: ignore[misc]


def test_nama_hanya_dapat_dibaca() -> None:
    with pytest.raises(AttributeError):
        buat_alat().nama = "Combine"  # type: ignore[misc]


@pytest.mark.parametrize("nilai", [0, -1, 5_000_001])
def test_tarif_menolak_batas_tidak_valid(nilai: int) -> None:
    with pytest.raises(ValueError):
        AlatTani("ALT001", "Traktor", nilai)


@pytest.mark.parametrize("nilai", ["100000", 100.5, True])
def test_tarif_menolak_tipe_tidak_valid(nilai: object) -> None:
    with pytest.raises(TypeError):
        AlatTani("ALT001", "Traktor", nilai)  # type: ignore[arg-type]
