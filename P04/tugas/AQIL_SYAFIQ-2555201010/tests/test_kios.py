"""Pengujian model Kios untuk Tugas 1 P04."""

import pytest
from src.model.kios import Kios


def buat_produk() -> Kios:
    """Membuat produk contoh."""
    return Kios("PRD001", "Beras", 15_000, 20)


def test_identitas_produk() -> None:
    produk = buat_produk()
    assert produk.kode == "PRD001"
    assert produk.nama == "Beras"


def test_harga_modal_produk() -> None:
    assert buat_produk().harga_modal == 15_000


def test_stok_produk() -> None:
    assert buat_produk().stok == 20


def test_konstanta_kios() -> None:
    assert Kios.HARGA_MINIMUM == 1_000
    assert Kios.HARGA_MAKSIMUM == 100_000_000
    assert Kios.PERSEN_KEUNTUNGAN == 15


def test_harga_wajar() -> None:
    assert Kios.harga_wajar(15_000) is True


@pytest.mark.parametrize("nilai", [0, -1, 999, 100_000_001, True])
def test_harga_tidak_wajar(nilai: int) -> None:
    assert Kios.harga_wajar(nilai) is False


def test_harga_modal_menolak_tipe_tidak_valid() -> None:
    with pytest.raises(ValueError):
        Kios("PRD002", "Gula", 15_000.5, 10)  # type: ignore[arg-type]


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("", "Beras", 15_000, 10)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("PRD003", "  ", 15_000, 10)


def test_harga_di_bawah_batas_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("PRD004", "Minyak", 500, 10)


def test_harga_di_atas_batas_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("PRD005", "Pupuk", 100_000_001, 10)


def test_stok_menolak_tipe_tidak_valid() -> None:
    with pytest.raises(TypeError):
        Kios("PRD006", "Gula", 15_000, True)


def test_stok_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("PRD007", "Beras", 15_000, -1)


def test_jumlah_produk_bertambah() -> None:
    sebelum = Kios.jumlah_produk()
    buat_produk()
    assert Kios.jumlah_produk() - sebelum == 1


def test_dari_baris() -> None:
    produk = Kios.dari_baris("PRD008;Gula;18000;30")
    assert produk.kode == "PRD008"
    assert produk.nama == "Gula"
    assert produk.harga_modal == 18_000
    assert produk.stok == 30


@pytest.mark.parametrize(
    "baris",
    [
        "PRD009;Beras;15000",
        "PRD009;Beras;15000;20;ekstra",
        "PRD009;Beras;abc;20",
        "PRD009;Beras;15000;abc",
        "PRD009;Beras;500;20",
    ],
)
def test_dari_baris_menolak_data_tidak_valid(baris: str) -> None:
    with pytest.raises(ValueError):
        Kios.dari_baris(baris)


def test_harga_jual() -> None:
    assert buat_produk().harga_jual() == 17_250


def test_tampilkan_info() -> None:
    informasi = buat_produk().tampilkan_info()
    assert "PRD001" in informasi
    assert "Beras" in informasi
    assert "17,250" in informasi
