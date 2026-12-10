# Praktikum P04 - Pemrograman Berorientasi Objek

## Identitas
- Nama: M. Aqil Syafiq
- NIM: 2555201010
- Mata Kuliah: Pemrograman Berorientasi Objek

## Deskripsi
Praktikum ini membahas konstanta kelas, class method, dan static method.

## Implementasi
1. AlatTani: konstanta kelas, validasi tarif, static method, dan class method.
2. Kios: konstanta harga, validasi produk, dan perhitungan harga jual.

## Struktur Folder
- src/: kode program.
- src/model/: kumpulan class model.
- tests/: pengujian program.
- AI_USAGE.md: dokumentasi penggunaan AI.
- REFLEKSI.md: refleksi praktikum.

## Menjalankan Program
python -m src.main

## Menjalankan Pengujian
python -m pytest tests -v

## Pemeriksaan Kualitas Kode
python -m ruff check src tests
python -m mypy src
python periksa_pbo.py src --profil p04
