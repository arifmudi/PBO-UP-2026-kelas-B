"""Pengujian baris transaksi sewa."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.traktor import Traktor


def buat_alat() -> AlatTani:
    return Traktor("TR-01", "Traktor", 150_000, 8)


def test_baris_menyimpan_referensi_alat() -> None:
    alat = buat_alat()
    baris = BarisSewa(alat, 3)
    assert baris.alat is alat


def test_baris_menyimpan_jumlah_hari() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.jumlah_hari == 3


def test_baris_menyimpan_snapshot_kode() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.kode_alat == "TR-01"


def test_baris_menyimpan_snapshot_nama() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.nama_alat == "Traktor"


def test_baris_menyimpan_snapshot_tarif() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.tarif_saat_sewa == 150_000


def test_subtotal_menggunakan_tarif_snapshot() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.subtotal() == 750_000


def test_snapshot_tarif_tidak_berubah_setelah_tarif_alat_naik() -> None:
    alat = buat_alat()
    baris = BarisSewa(alat, 3)
    alat.tarif_harian = 175_000
    assert baris.subtotal() == 750_000


def test_tarif_alat_baru_tidak_mengubah_snapshot() -> None:
    alat = buat_alat()
    baris = BarisSewa(alat, 2)
    alat.tarif_harian = 200_000
    assert baris.tarif_saat_sewa == 150_000


def test_baris_menolak_objek_alat_yang_salah() -> None:
    with pytest.raises(TypeError):
        BarisSewa("bukan alat", 2)  # type: ignore[arg-type]


@pytest.mark.parametrize("jumlah_hari", [0, -1, -5])
def test_baris_menolak_jumlah_hari_tidak_valid(
    jumlah_hari: int,
) -> None:
    with pytest.raises(ValueError):
        BarisSewa(buat_alat(), jumlah_hari)


@pytest.mark.parametrize("jumlah_hari", [True, 1.5, "2"])
def test_baris_menolak_tipe_jumlah_hari_yang_salah(
    jumlah_hari: object,
) -> None:
    with pytest.raises(TypeError):
        BarisSewa(buat_alat(), jumlah_hari)  # type: ignore[arg-type]


def test_baris_nota_memuat_nama_dan_durasi() -> None:
    baris = BarisSewa(buat_alat(), 3)
    nota = baris.baris_nota()
    assert "Traktor" in nota
    assert "3 hr" in nota


def test_baris_nota_memuat_tarif_dan_subtotal() -> None:
    baris = BarisSewa(buat_alat(), 3)
    nota = baris.baris_nota()
    assert "Rp150.000" in nota
    assert "Rp750.000" in nota
