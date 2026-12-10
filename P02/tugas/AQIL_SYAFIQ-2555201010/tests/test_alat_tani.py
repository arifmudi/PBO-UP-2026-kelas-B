"""Pengujian untuk kelas AlatTani."""

from src.model.alat_tani import AlatTani


def test_biaya_sewa_satu_hari() -> None:
    """Memastikan biaya sewa satu hari."""
    alat = AlatTani("AT001", "Traktor", 150_000)
    assert alat.biaya_sewa(1) == 150_000


def test_biaya_sewa_beberapa_hari() -> None:
    """Memastikan biaya sewa beberapa hari."""
    alat = AlatTani("AT001", "Traktor", 150_000)
    assert alat.biaya_sewa(3) == 450_000


def test_keterangan_alat() -> None:
    """Memastikan keterangan dan tarif alat."""
    alat = AlatTani("AT001", "Traktor", 150_000)
    assert alat.keterangan() == "[AT001] Traktor — Rp150.000/hari"


def test_setiap_objek_memiliki_tarif_sendiri() -> None:
    """Memastikan perubahan tarif satu objek tidak memengaruhi objek lain."""
    traktor = AlatTani("AT001", "Traktor", 150_000)
    pompa = AlatTani("AT002", "Pompa Air", 75_000)

    traktor._tarif_harian = 200_000

    assert traktor.biaya_sewa(1) == 200_000
    assert pompa.biaya_sewa(1) == 75_000
