"""Hierarki eksepsi domain SIPALA."""


class SipalaError(Exception):
    """Kesalahan umum dalam aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Data masukan tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif alat tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari sewa tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data pendataan tidak valid."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Operasi melanggar aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah tercatat dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi sudah tidak dapat diubah."""
