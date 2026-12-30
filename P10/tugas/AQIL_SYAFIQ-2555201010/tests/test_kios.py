"""Pengujian model Kios dan hierarki eksepsinya."""

import pytest
from src.kios_galat import (
    AturanKiosDilanggar,
    BarisProdukTidakValid,
    DataKiosTidakValid,
    HargaModalTidakValid,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTidakDitemukan,
    StokTidakMencukupi,
    StokTidakValid,
    TransaksiKiosTerkunci,
)
from src.model.kios import Kios, pesan_untuk_pengguna


def buat_kios() -> Kios:
    return Kios("P001", "Pupuk", 10_000, 20)


def test_kios_dapat_dibuat() -> None:
    kios = buat_kios()
    assert kios.kode == "P001"
    assert kios.nama == "Pupuk"
    assert kios.harga_modal == 10_000
    assert kios.stok == 20


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Pupuk", 10_000, 20)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("P001", "", 10_000, 20)


def test_harga_tidak_wajar_ditolak() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("P001", "Pupuk", 500, 20)


def test_stok_negatif_ditolak() -> None:
    with pytest.raises(StokTidakValid):
        Kios("P001", "Pupuk", 10_000, -1)


def test_stok_tipe_tidak_valid_ditolak() -> None:
    with pytest.raises(TypeError):
        Kios("P001", "Pupuk", 10_000, True)


def test_harga_jual_keuntungan_lima_belas_persen() -> None:
    assert buat_kios().harga_jual() == 11_500


def test_harga_wajar() -> None:
    assert Kios.harga_wajar(10_000) is True
    assert Kios.harga_wajar(500) is False


def test_dari_baris() -> None:
    kios = Kios.dari_baris("P002;Benih;20000;15")
    assert kios.kode == "P002"
    assert kios.harga_modal == 20_000
    assert kios.stok == 15


def test_dari_baris_jumlah_kolom_salah() -> None:
    with pytest.raises(BarisProdukTidakValid):
        Kios.dari_baris("P002;Benih;20000")


def test_dari_baris_harga_menyimpan_penyebab() -> None:
    with pytest.raises(HargaModalTidakValid) as info:
        Kios.dari_baris("P002;Benih;abc;15")

    assert isinstance(info.value.__cause__, ValueError)


def test_dari_baris_stok_menyimpan_penyebab() -> None:
    with pytest.raises(BarisProdukTidakValid) as info:
        Kios.dari_baris("P002;Benih;20000;abc")

    assert isinstance(info.value.__cause__, ValueError)


def test_kurangi_stok() -> None:
    kios = buat_kios()
    kios.kurangi_stok(5)
    assert kios.stok == 15


def test_stok_tidak_mencukupi() -> None:
    with pytest.raises(StokTidakMencukupi):
        buat_kios().kurangi_stok(25)


def test_jumlah_pengurangan_tidak_valid() -> None:
    with pytest.raises(StokTidakValid):
        buat_kios().kurangi_stok(0)


def test_tambah_stok() -> None:
    kios = buat_kios()
    kios.tambah_stok(5)
    assert kios.stok == 25


def test_transaksi_rollback_jika_gagal() -> None:
    kios = buat_kios()

    with pytest.raises(StokTidakMencukupi), kios.transaksi():
        kios.kurangi_stok(5)
        kios.kurangi_stok(100)

    assert kios.stok == 20


def test_transaksi_berhasil_tidak_rollback() -> None:
    kios = buat_kios()

    with kios.transaksi():
        kios.kurangi_stok(5)

    assert kios.stok == 15


def test_transaksi_terkunci() -> None:
    kios = buat_kios()
    kios.kunci_transaksi()

    with pytest.raises(TransaksiKiosTerkunci):
        kios.tambah_stok(5)


def test_pesan_eksepsi_spesifik() -> None:
    pesan = pesan_untuk_pengguna(HargaModalTidakValid("Harga salah"))
    assert pesan == "Harga modal produk tidak valid."


def test_pesan_eksepsi_umum() -> None:
    pesan = pesan_untuk_pengguna(DataKiosTidakValid("Data salah"))
    assert pesan == "Data produk tidak valid."


def test_hierarki_data_mewarisi_value_error() -> None:
    assert issubclass(DataKiosTidakValid, ValueError)


def test_hierarki_aturan_bukan_value_error() -> None:
    assert issubclass(AturanKiosDilanggar, Exception)
    assert not issubclass(AturanKiosDilanggar, ValueError)


def test_pesan_produk_tidak_ditemukan() -> None:
    pesan = pesan_untuk_pengguna(ProdukTidakDitemukan("Tidak ada"))
    assert pesan == "Produk tidak ditemukan."


def test_pesan_stok_tidak_mencukupi() -> None:
    pesan = pesan_untuk_pengguna(StokTidakMencukupi("Stok habis"))
    assert pesan == "Stok produk tidak mencukupi."


def test_pesan_baris_tidak_valid() -> None:
    pesan = pesan_untuk_pengguna(BarisProdukTidakValid("Baris rusak"))
    assert pesan == "Format baris data produk tidak valid."
