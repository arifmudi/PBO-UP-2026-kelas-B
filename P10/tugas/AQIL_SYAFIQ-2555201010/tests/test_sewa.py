"""Pengujian transaksi penyewaan."""

import pytest
from src.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    TransaksiTerkunci,
)
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.sewa import BATAS_ALAT_PER_SEWA, Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    alamat = Alamat(
        "Jalan Melati",
        "Kuok",
        "Kuok",
        "Kampar",
        "Riau",
        "28464",
    )
    return Penyewa("1406012509900001", "Budi Santoso", alamat)


def buat_alat(nomor: int) -> AlatTani:
    return Traktor(f"AL-{nomor:02}", f"Alat {nomor}", 100_000, 8)


def buat_sewa() -> Sewa:
    return Sewa("SW-2026-001", buat_penyewa())


def test_sewa_menyimpan_nomor() -> None:
    assert buat_sewa().nomor == "SW-2026-001"


def test_sewa_menyimpan_referensi_penyewa() -> None:
    penyewa = buat_penyewa()
    sewa = Sewa("SW-001", penyewa)
    assert sewa.penyewa is penyewa


@pytest.mark.parametrize("nomor", ["", " ", "   "])
def test_sewa_menolak_nomor_kosong(nomor: str) -> None:
    with pytest.raises(ValueError):
        Sewa(nomor, buat_penyewa())


def test_sewa_menolak_objek_penyewa_yang_salah() -> None:
    with pytest.raises(TypeError):
        Sewa("SW-001", "bukan penyewa")  # type: ignore[arg-type]


def test_sewa_dimulai_tanpa_baris() -> None:
    sewa = buat_sewa()
    assert sewa.jumlah_alat() == 0
    assert sewa.baris == ()


def test_tambah_alat_membuat_objek_baris_sewa() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    assert isinstance(sewa.baris[0], BarisSewa)


def test_tambah_alat_menambah_jumlah_baris() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    assert sewa.jumlah_alat() == 1


def test_tambah_alat_menghitung_total() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    sewa.tambah_alat(buat_alat(2), 3)
    assert sewa.total() == 1_000_000


def test_sewa_menolak_alat_duplikat() -> None:
    sewa = buat_sewa()
    alat = buat_alat(1)
    sewa.tambah_alat(alat, 2)
    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(alat, 3)


def test_sewa_menolak_kode_alat_yang_sama() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    alat_duplikat = Traktor("AL-01", "Alat berbeda", 120_000, 8)
    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(alat_duplikat, 1)


def test_sewa_membatasi_maksimal_sepuluh_alat() -> None:
    sewa = buat_sewa()
    for nomor in range(1, BATAS_ALAT_PER_SEWA + 1):
        sewa.tambah_alat(buat_alat(nomor), 1)
    assert sewa.jumlah_alat() == 10


def test_sewa_menolak_alat_ke_sebelas() -> None:
    sewa = buat_sewa()
    for nomor in range(1, BATAS_ALAT_PER_SEWA + 1):
        sewa.tambah_alat(buat_alat(nomor), 1)
    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(buat_alat(11), 1)


def test_baris_sewa_tidak_dapat_diubah_dari_luar() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 1)
    with pytest.raises(AttributeError):
        sewa.baris.append(None)  # type: ignore[attr-defined]


def test_sewa_menghasilkan_snapshot_tarif_dalam_total() -> None:
    sewa = buat_sewa()
    alat = buat_alat(1)
    sewa.tambah_alat(alat, 2)
    alat.tarif_harian = 200_000
    assert sewa.total() == 400_000


def test_penyewa_tetap_ada_setelah_referensi_sewa_dihapus() -> None:
    penyewa = buat_penyewa()
    sewa = Sewa("SW-001", penyewa)
    del sewa
    assert penyewa.nama == "Budi Santoso"


def test_nota_memuat_nomor_sewa() -> None:
    assert "SW-2026-001" in buat_sewa().nota()


def test_nota_memuat_identitas_penyewa() -> None:
    nota = buat_sewa().nota()
    assert "Budi Santoso" in nota
    assert "1406012509900001" in nota


def test_nota_memuat_rincian_dan_total() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    nota = sewa.nota()
    assert "Alat 1" in nota
    assert "Rp400.000" in nota



def test_status_awal_sewa_dipesan() -> None:
    assert buat_sewa().status is StatusSewa.DIPESAN


def test_status_sewa_dapat_diubah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BERJALAN)
    assert sewa.status is StatusSewa.BERJALAN


@pytest.mark.parametrize("status", [StatusSewa.SELESAI, StatusSewa.BATAL])
def test_status_terminal_melarang_tambah_alat(status: StatusSewa) -> None:
    sewa = buat_sewa()
    sewa.ubah_status(status)
    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(buat_alat(1), 1)


def test_status_ditolak_jika_bukan_enum() -> None:
    sewa = buat_sewa()
    with pytest.raises(TypeError):
        sewa.ubah_status("selesai")  # type: ignore[arg-type]


def test_status_dipesan_mengizinkan_tambah_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 1)
    assert sewa.jumlah_alat() == 1



def test_transaksi_mengembalikan_baris_jika_gagal() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(1), 2)
    jumlah_awal = sewa.jumlah_alat()

    with pytest.raises(AlatSudahAdaDalamSewa), sewa.transaksi():
        sewa.tambah_alat(buat_alat(2), 1)
        sewa.tambah_alat(buat_alat(1), 3)

    assert sewa.jumlah_alat() == jumlah_awal
    assert sewa.baris[0].kode_alat == "AL-01"
