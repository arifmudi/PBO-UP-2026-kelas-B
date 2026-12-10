# Praktikum P03 - Enkapsulasi dan Value Object

**Nama:** M. AQIL SYAFIQ
**NIM:** 2555201010
**Mata Kuliah:** Pemrograman Berorientasi Objek

## Deskripsi

Praktikum P03 membahas penerapan enkapsulasi dan value object pada sistem SIPALA.

## Implementasi

- AlatTani: properti kode, nama, dan validasi tarif harian.
- Penyewa: validasi NIK, telepon, dan penggunaan objek Alamat.
- Petugas: enkapsulasi atribut dan validasi telepon.
- Alamat: value object menggunakan dataclass(frozen=True).

## Struktur Proyek

- src/: kode sumber program.
- src/model/: kelas model SIPALA.
- tests/: pengujian program.
- periksa_pbo.py: pemeriksaan praktikum.
- pyproject.toml: konfigurasi proyek.
- AI_USAGE.md: dokumentasi penggunaan AI.
- REFLEKSI.md: refleksi praktikum.

## Menjalankan Program

python -m src.main

## Menjalankan Pengujian

python -m pytest

## Pemeriksaan Kualitas Kode

python -m mypy src tests
python -m ruff check src tests
python periksa_pbo.py src --profil p03
