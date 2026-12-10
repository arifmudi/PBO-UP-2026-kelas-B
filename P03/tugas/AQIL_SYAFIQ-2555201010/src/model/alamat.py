"""Value object alamat penyewa."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Alamat:
    """Alamat yang tidak dapat diubah setelah dibuat."""

    jalan: str
    desa: str
    kecamatan: str
    kabupaten: str
    provinsi: str
    kode_pos: str

    def __post_init__(self) -> None:
        """Memastikan seluruh komponen alamat terisi."""
        for nama, nilai in (
            ("jalan", self.jalan),
            ("desa", self.desa),
            ("kecamatan", self.kecamatan),
            ("kabupaten", self.kabupaten),
            ("provinsi", self.provinsi),
            ("kode_pos", self.kode_pos),
        ):
            if not isinstance(nilai, str) or not nilai.strip():
                raise ValueError(f"{nama} tidak boleh kosong.")
