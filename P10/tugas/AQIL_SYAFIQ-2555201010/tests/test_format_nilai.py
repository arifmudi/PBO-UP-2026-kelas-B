"""Pengujian format nilai dengan singledispatch."""

from src.format_nilai import sebagai_teks


def test_format_bilangan_bulat_positif() -> None:
    assert sebagai_teks(150000) == "Rp150.000"


def test_format_bilangan_bulat_nol() -> None:
    assert sebagai_teks(0) == "Rp0"


def test_format_bilangan_bulat_negatif() -> None:
    assert sebagai_teks(-15000) == "Rp-15.000"


def test_format_persentase_positif() -> None:
    assert sebagai_teks(0.825) == "82.5%"


def test_format_persentase_nol() -> None:
    assert sebagai_teks(0.0) == "0.0%"


def test_format_persentase_negatif() -> None:
    assert sebagai_teks(-0.25) == "-25.0%"


def test_format_daftar_bilangan_bulat() -> None:
    assert sebagai_teks([150000, 75000]) == "Rp150.000, Rp75.000"


def test_format_daftar_kosong() -> None:
    assert sebagai_teks([]) == ""


def test_format_daftar_campuran() -> None:
    assert sebagai_teks([150000, 0.825]) == "Rp150.000, 82.5%"


def test_format_daftar_bersarang() -> None:
    assert sebagai_teks([150000, [75000]]) == "Rp150.000, Rp75.000"


def test_format_teks_menggunakan_fallback() -> None:
    assert sebagai_teks("SIPALA") == "SIPALA"


def test_format_tuple_menggunakan_fallback() -> None:
    assert sebagai_teks((1, 2)) == "(1, 2)"


def test_format_none_menggunakan_fallback() -> None:
    assert sebagai_teks(None) == "None"


def test_format_dictionary_menggunakan_fallback() -> None:
    assert sebagai_teks({"alat": "Traktor"}) == "{'alat': 'Traktor'}"


def test_format_objek_baru_menggunakan_fallback() -> None:
    class KodeAlat:
        def __str__(self) -> str:
            return "TR-01"

    assert sebagai_teks(KodeAlat()) == "TR-01"
