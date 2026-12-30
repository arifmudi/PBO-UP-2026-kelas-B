"""Pengujian daftar harga secara polimorfik."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def contoh_alat() -> list[AlatTani]:
    """Menyediakan tiga jenis alat untuk pengujian."""
    return [
        Traktor("TR-01", "Traktor", 150_000, 20),
        PompaAir("PA-01", "Pompa Air", 100_000, 100),
        Perontok("PR-01", "Perontok", 80_000, 50),
    ]


def test_daftar_harga_menyimpan_jumlah_alat() -> None:
    assert DaftarHarga(contoh_alat()).jumlah_alat == 3


def test_daftar_harga_menolak_daftar_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_daftar_harga_menyalin_daftar_asli() -> None:
    alat = contoh_alat()
    daftar = DaftarHarga(alat)

    alat.clear()

    assert daftar.jumlah_alat == 3


def test_biaya_semua_satu_hari() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.biaya_semua(1) == [
        ("Traktor", 250_000),
        ("Pompa Air", 121_000),
        ("Perontok", 160_000),
    ]


def test_biaya_semua_tiga_hari() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.biaya_semua(3) == [
        ("Traktor", 750_000),
        ("Pompa Air", 363_000),
        ("Perontok", 240_000),
    ]


def test_termurah_satu_hari_adalah_pompa_air() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.termurah(1).kode == "PA-01"


def test_termurah_tiga_hari_adalah_perontok() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.termurah(3).kode == "PR-01"


def test_total_bila_semua_disewa_satu_hari() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.total_bila_semua_disewa(1) == 531_000


def test_total_bila_semua_disewa_tiga_hari() -> None:
    daftar = DaftarHarga(contoh_alat())

    assert daftar.total_bila_semua_disewa(3) == 1_353_000


def test_daftar_harga_menerima_turunan_baru_tanpa_diubah() -> None:
    class Penggiling(AlatTani):
        def biaya_sewa(self, jumlah_hari: int) -> int:
            return super().biaya_sewa(jumlah_hari) + 25_000

    daftar = DaftarHarga(
        [
            *contoh_alat(),
            Penggiling("PG-01", "Penggiling", 100_000),
        ]
    )

    assert daftar.jumlah_alat == 4
    assert ("Penggiling", 125_000) in daftar.biaya_semua(1)
