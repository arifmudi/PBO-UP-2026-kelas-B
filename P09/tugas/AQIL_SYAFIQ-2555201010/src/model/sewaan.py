"""Kontrak struktural untuk objek yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Bentuk minimum objek yang dapat masuk daftar harga."""

    @property
    def kode(self) -> str: ...

    @property
    def nama(self) -> str: ...

    def biaya_sewa(self, jumlah_hari: int) -> int: ...

    def keterangan(self) -> str: ...
