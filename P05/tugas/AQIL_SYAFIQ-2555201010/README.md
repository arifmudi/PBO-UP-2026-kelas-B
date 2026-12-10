# P05 - SIPALA

**Nama:** M. Aqil Syafiq
**NIM:** 2555201010

## Deskripsi
Tugas ini menerapkan asosiasi, agregasi, dan komposisi pada sistem penyewaan alat pertanian SIPALA.

## Kelas
- Alamat
- Penyewa
- AlatTani
- BarisSewa
- Sewa

## Hubungan Antarkelas
- Asosiasi: Penyewa dan Sewa.
- Agregasi: BarisSewa dan AlatTani.
- Komposisi: Sewa dan BarisSewa.
- Komposisi: Penyewa dan Alamat.

## Diagram
Lihat diagram/kelas-p05.png.

## Menjalankan Program
``powershell
python -m src.main
``r

## Pengujian
``powershell
python -m pytest tests -v
python -m ruff check src tests
python -m mypy src
python periksa_pbo.py src --profil p05
``