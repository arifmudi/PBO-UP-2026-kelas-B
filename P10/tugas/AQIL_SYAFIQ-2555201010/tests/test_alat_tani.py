"""Pengujian ABC AlatTani dan perilaku kelas konkretnya."""

import pytest
from src.galat import HariTidakValid, TarifTidakValid
from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def buat_alat() -> Traktor:
    return Traktor("ALT001", "Traktor", 150_000, 8)


def test_alat_tani_merupakan_kelas_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("ALT001", "Traktor", 250_000)  # type: ignore[abstract]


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


def test_konstanta_tarif_minimum() -> None:
    assert AlatTani.TARIF_MINIMUM == 10_000


def test_konstanta_tarif_maksimum() -> None:
    assert AlatTani.TARIF_MAKSIMUM == 5_000_000


def test_konstanta_persen_denda() -> None:
    assert AlatTani.PERSEN_DENDA_HARIAN == 10


def test_konstanta_pemisah_baris() -> None:
    assert AlatTani.PEMISAH_BARIS == ";"


@pytest.mark.parametrize("nilai", [10_000, 250_000, 5_000_000])
def test_tarif_wajar(nilai: int) -> None:
    assert AlatTani.tarif_wajar(nilai) is True


@pytest.mark.parametrize("nilai", [9_999, 5_000_001, 0, -1])
def test_tarif_tidak_wajar(nilai: int) -> None:
    assert AlatTani.tarif_wajar(nilai) is False


@pytest.mark.parametrize("nilai", ["100000", 100.5, True])
def test_tarif_menolak_tipe_tidak_valid(nilai: object) -> None:
    with pytest.raises(TypeError):
        Traktor("ALT001", "Traktor", nilai, 8)  # type: ignore[arg-type]


@pytest.mark.parametrize("nilai", [0, -1, 5_000_001, 9_999])
def test_tarif_menolak_batas_tidak_valid(nilai: int) -> None:
    with pytest.raises(ValueError):
        Traktor("ALT001", "Traktor", nilai, 8)


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(250_000) == "Rp250.000"


def test_format_rupiah_jutaan() -> None:
    assert AlatTani.format_rupiah(5_000_000) == "Rp5.000.000"


def test_jumlah_terdaftar_bertambah() -> None:
    sebelum = AlatTani.jumlah_terdaftar()
    buat_alat()
    assert AlatTani.jumlah_terdaftar() - sebelum == 1


def test_jumlah_terdaftar_dari_csv() -> None:
    sebelum = AlatTani.jumlah_terdaftar()
    Traktor.dari_baris_csv("ALT002;Combine;500000;8")
    assert AlatTani.jumlah_terdaftar() - sebelum == 1


def test_dari_baris_csv() -> None:
    alat = Traktor.dari_baris_csv("ALT003;Traktor;350000;8")
    assert alat.kode == "ALT003"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 350_000


@pytest.mark.parametrize(
    "baris",
    [
        "ALT004;Traktor",
        "ALT004;Traktor;350000",
        "ALT004;Traktor;350000;8;ekstra",
        "ALT004;;350000;8",
        ";Traktor;350000;8",
        "ALT004;Traktor;abc;8",
        "ALT004;Traktor;-350000;8",
        "ALT004;Traktor;350000;abc",
    ],
)
def test_dari_baris_csv_menolak_data_tidak_valid(baris: str) -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv(baris)


def test_biaya_sewa() -> None:
    assert buat_alat().biaya_sewa(3) == 750_000


def test_biaya_sewa_menolak_hari_nol() -> None:
    with pytest.raises(ValueError):
        buat_alat().biaya_sewa(0)


def test_biaya_sewa_menolak_tipe_tidak_valid() -> None:
    with pytest.raises(TypeError):
        buat_alat().biaya_sewa(True)


def test_denda_keterlambatan() -> None:
    assert buat_alat().denda_keterlambatan(2) == 30_000


def test_denda_tidak_terlambat() -> None:
    assert buat_alat().denda_keterlambatan(0) == 0


def test_denda_menolak_hari_negatif() -> None:
    with pytest.raises(ValueError):
        buat_alat().denda_keterlambatan(-1)


def test_denda_menolak_tipe_tidak_valid() -> None:
    with pytest.raises(TypeError):
        buat_alat().denda_keterlambatan(True)



def test_baca_rupiah_tanpa_prefix() -> None:
    assert AlatTani.baca_rupiah("150.000") == 150_000


def test_baca_rupiah_dengan_prefix() -> None:
    assert AlatTani.baca_rupiah("Rp1.250.000") == 1_250_000


def test_baca_rupiah_menolak_teks() -> None:
    with pytest.raises(TarifTidakValid):
        AlatTani.baca_rupiah("seratus ribu")


def test_baca_rupiah_menyimpan_penyebab() -> None:
    with pytest.raises(TarifTidakValid) as info:
        AlatTani.baca_rupiah("bukan angka")

    assert isinstance(info.value.__cause__, ValueError)


def test_tarif_tidak_valid_memakai_eksepsi_khusus() -> None:
    with pytest.raises(TarifTidakValid):
        Traktor("ALT001", "Traktor", 9_999, 8)


def test_hari_sewa_tidak_valid_memakai_eksepsi_khusus() -> None:
    with pytest.raises(HariTidakValid):
        buat_alat().biaya_sewa(0)


def test_denda_hari_negatif_memakai_eksepsi_khusus() -> None:
    with pytest.raises(HariTidakValid):
        buat_alat().denda_keterlambatan(-1)
