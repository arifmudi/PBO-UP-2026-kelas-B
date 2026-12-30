"""Pengujian penerjemah perintah konsol."""

import pytest
from src.console import terjemahkan_perintah


@pytest.mark.parametrize(
    ("perintah", "hasil"),
    [
        ("bantuan", "Perintah: bantuan, daftar, sewa, pegawai, keluar."),
        ("daftar", "Menampilkan daftar alat pertanian."),
        ("sewa", "Membuka layanan penyewaan alat."),
        ("pegawai", "Menampilkan daftar pegawai."),
        ("keluar", "Terima kasih telah menggunakan SIPALA."),
        ("cari TR-01", "Mencari alat dengan kode TR-01."),
        ("cari", "Masukkan kode alat yang ingin dicari."),
    ],
)
def test_perintah_dikenali(perintah: str, hasil: str) -> None:
    assert terjemahkan_perintah(perintah) == hasil


def test_perintah_tidak_dikenal() -> None:
    assert "tidak dikenal" in terjemahkan_perintah("hapus semua")


def test_perintah_menerima_huruf_besar() -> None:
    assert terjemahkan_perintah("DAFTAR") == (
        "Menampilkan daftar alat pertanian."
    )


def test_perintah_menerima_spasi() -> None:
    assert terjemahkan_perintah("  daftar  ") == (
        "Menampilkan daftar alat pertanian."
    )

def test_perintah_asing_satu_kata() -> None:
    assert "tidak dikenal" in terjemahkan_perintah("terbang")


def test_perintah_asing_dengan_argumen() -> None:
    assert "tidak dikenal" in terjemahkan_perintah("hapus data")


def test_perintah_asing_dengan_banyak_argumen() -> None:
    assert "tidak dikenal" in terjemahkan_perintah("daftar semua alat sekarang")


def test_perintah_asing_kata_acak() -> None:
    assert "tidak dikenal" in terjemahkan_perintah("xyz123")


@pytest.mark.parametrize(
    "perintah",
    [
        "cari TR-01 tambahan",
        "cari TR-01 TR-02",
    ],
)
def test_cari_dengan_argumen_berlebih(perintah: str) -> None:
    assert "satu kode alat saja" in terjemahkan_perintah(perintah)
