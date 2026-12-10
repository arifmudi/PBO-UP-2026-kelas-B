"""Pengujian untuk kelas Petugas."""

from src.model.petugas import Petugas


def test_identitas_petugas() -> None:
    """Memastikan identitas petugas ditampilkan dengan benar."""
    petugas = Petugas("PT001", "Andi", "Admin", "UPJA Bangkinang")
    assert petugas.identitas() == "Andi (PT001) — Admin"


def test_informasi_unit_petugas() -> None:
    """Memastikan informasi unit kerja ditampilkan."""
    petugas = Petugas("PT001", "Andi", "Admin", "UPJA Bangkinang")
    assert petugas.informasi_unit() == "Andi bertugas di UPJA Bangkinang"


def test_kontak_petugas() -> None:
    """Memastikan kontak petugas ditampilkan."""
    petugas = Petugas("PT001", "Andi", "Admin", "UPJA Bangkinang", "081234567890")
    assert petugas.kontak() == "Andi dapat dihubungi di 081234567890"


def test_setiap_petugas_memiliki_data_sendiri() -> None:
    """Memastikan data dua objek petugas tidak saling memengaruhi."""
    petugas_1 = Petugas("PT001", "Andi", "Admin", "UPJA Bangkinang")
    petugas_2 = Petugas("PT002", "Budi", "Operator", "UPJA Tambang")

    assert petugas_1.identitas() == "Andi (PT001) — Admin"
    assert petugas_2.identitas() == "Budi (PT002) — Operator"
