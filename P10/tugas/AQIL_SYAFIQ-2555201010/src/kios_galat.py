"""Hierarki eksepsi khusus untuk model Kios."""


class KiosError(Exception):
    """Kesalahan umum pada aplikasi Kios."""


class DataKiosTidakValid(KiosError, ValueError):  # noqa: N818
    """Data masukan Kios tidak valid."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk tidak valid."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk tidak valid."""


class HargaModalTidakValid(DataKiosTidakValid):
    """Harga modal tidak valid."""


class StokTidakValid(DataKiosTidakValid):
    """Stok produk tidak valid."""


class BarisProdukTidakValid(DataKiosTidakValid):
    """Baris data produk tidak valid."""


class AturanKiosDilanggar(KiosError):  # noqa: N818
    """Operasi melanggar aturan usaha Kios."""


class StokTidakMencukupi(AturanKiosDilanggar):
    """Stok tidak mencukupi untuk transaksi."""


class ProdukTidakDitemukan(AturanKiosDilanggar):
    """Produk tidak ditemukan."""


class TransaksiKiosTerkunci(AturanKiosDilanggar):
    """Transaksi Kios tidak dapat diubah."""
